#!/usr/bin/env python3
"""
build.py — Enterprise AI Governance Academy static-site builder.

Reads the canonical sources in content/_canon/ plus chapter markdown in
content/chapters/, and emits a plain HTML/CSS/JS site into site/.

Design intent (why a build step exists at all):
  Navigation, glossary, cross-references, prev/next, search index and the
  progress tracker are all DERIVED from single-source-of-truth files. They are
  never hand-maintained in HTML, so they cannot drift as the handbook grows to
  hundreds of chapters. The shipped site remains framework-free static files.

Usage:
  python build.py            # build into ./site
  python build.py --serve    # build, then serve ./site at http://localhost:8000
"""
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
CANON = ROOT / "content" / "_canon"
CHAPTERS_MD = ROOT / "content" / "chapters"
QUIZZES = ROOT / "content" / "quizzes"
TPL = ROOT / "templates"
ASSETS = ROOT / "assets"
OUT = ROOT / "site"

WARNINGS = []
def warn(msg): WARNINGS.append(msg); print("  [warn]", msg)

# ---------------------------------------------------------------------------
# Canon loaders
# ---------------------------------------------------------------------------
def load_yaml(p):
    with open(p, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def load_canon():
    nav = load_yaml(CANON / "nav.yaml")
    terms = load_yaml(CANON / "term-registry.yaml")["terms"]
    refs = load_yaml(CANON / "references.yaml")["references"]
    ledger = load_yaml(CANON / "chapter-ledger.yaml")["chapters"]
    return nav, terms, refs, ledger

# ---------------------------------------------------------------------------
# Inline transforms (run on raw markdown, before conversion)
# ---------------------------------------------------------------------------
PROV = {
    "REG":  ("prov-reg",  "Reg",  "Regulatory requirement"),
    "STD":  ("prov-std",  "Std",  "Official standard"),
    "PRAC": ("prov-prac", "Prac", "Industry practice"),
    "IND":  ("prov-prac", "Prac", "Industry practice"),
    "OPN":  ("prov-opn",  "Opn",  "Author opinion / judgement"),
    "ACAD": ("prov-acad", "Acad", "Academic research"),
}
PROV_RE = re.compile(r"\{(REG|STD|PRAC|IND|OPN|ACAD)\}")
WIKI_RE = re.compile(r"\[\[([^\]]+)\]\]")

def build_term_lookup(terms):
    by_name, by_slug = {}, {}
    for t in terms:
        by_slug[t["slug"]] = t
        by_name[t["term"].lower()] = t
    return by_name, by_slug

def preprocess(text, root, term_by_name, term_by_slug, chapter_lookup, ctx):
    def prov_sub(m):
        cls, label, title = PROV[m.group(1)]
        return f'<span class="prov {cls}" title="{title}">{label}</span>'
    text = PROV_RE.sub(prov_sub, text)

    def wiki_sub(m):
        # In Markdown table cells authors escape the pipe as '\|'; normalise it
        # back to a plain separator before splitting target|display.
        raw = m.group(1).replace("\\|", "|")
        target, _, disp = raw.partition("|")
        target, disp = target.strip().rstrip("\\"), disp.strip()
        if target.startswith("chap:"):
            slug = target[5:].strip()
            ch = chapter_lookup.get(slug)
            if not ch:
                warn(f"{ctx}: cross-link to unknown chapter '{slug}'")
                return disp or slug
            label = disp or ch["title"]
            if ch.get("status") == "published":
                return f'<a class="term-link" href="{root}chapters/{slug}.html">{label}</a>'
            return f'{label} <em>(forthcoming)</em>'
        # glossary term
        t = term_by_slug.get(target) or term_by_name.get(target.lower())
        if not t:
            warn(f"{ctx}: [[wiki-link]] to undefined term '{target}'")
            return disp or target
        label = disp or t["term"]
        tip = html.escape(" ".join(t["definition"].split())[:140])
        return f'<a class="term-link" href="{root}glossary.html#{t["slug"]}" title="{tip}">{label}</a>'
    return WIKI_RE.sub(wiki_sub, text)

# ---------------------------------------------------------------------------
# Markdown engine
# ---------------------------------------------------------------------------
def mermaid_fence(source, language, css_class, options, md, **kwargs):
    return '<pre class="mermaid">%s</pre>' % html.escape(source)

def make_md():
    return markdown.Markdown(
        extensions=[
            "tables", "attr_list", "def_list", "footnotes", "md_in_html",
            "sane_lists", "toc", "admonition", "abbr",
            "pymdownx.superfences", "pymdownx.tabbed",
            "pymdownx.highlight", "pymdownx.betterem", "pymdownx.saneheaders",
        ],
        extension_configs={
            "toc": {"permalink": False, "toc_depth": "2-3"},
            "pymdownx.tabbed": {"alternate_style": True},
            "pymdownx.highlight": {"use_pygments": True, "guess_lang": False},
            "pymdownx.superfences": {
                "custom_fences": [
                    {"name": "mermaid", "class": "mermaid", "format": mermaid_fence}
                ]
            },
        },
        output_format="html5",
    )

def split_front_matter(raw, ctx):
    if not raw.startswith("---"):
        warn(f"{ctx}: missing front matter")
        return {}, raw
    end = raw.find("\n---", 3)
    fm = yaml.safe_load(raw[3:end])
    body = raw[end + 4:].lstrip("\n")
    return fm or {}, body

def render_toc(md):
    """Convert python-markdown's toc_tokens into a nested <ul> with depth classes."""
    tokens = getattr(md, "toc_tokens", [])
    out = ['<ul>']
    for t in tokens:                       # h2 level
        out.append(f'<li class="toc-h2"><a href="#{t["id"]}">{t["name"]}</a>')
        if t.get("children"):
            out.append('<ul>')
            for c in t["children"]:        # h3 level
                out.append(f'<li class="toc-h3"><a href="#{c["id"]}">{c["name"]}</a></li>')
            out.append('</ul>')
        out.append('</li>')
    out.append('</ul>')
    return "\n".join(out)

TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")
def plain_text(html_str):
    return WS_RE.sub(" ", TAG_RE.sub(" ", html_str)).strip()

# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def main():
    print("Building Enterprise AI Governance Academy…")
    nav, terms, refs, ledger = load_canon()
    term_by_name, term_by_slug = build_term_lookup(terms)

    # chapter_lookup: slug -> nav chapter dict (with status)
    chapter_lookup = {}
    for part in nav["parts"]:
        for ch in part.get("chapters") or []:
            ch["part_id"] = part["id"]
            ch["part_roman"] = part["roman"]
            ch["part_title"] = part["title"]
            chapter_lookup[ch["slug"]] = ch

    # flattened published order (for prev/next, progress, search)
    published = [ch for part in nav["parts"] for ch in (part.get("chapters") or [])
                 if ch["status"] == "published"]

    # drift check vs ledger
    ledger_slugs = {c["slug"] for c in ledger}
    for ch in published:
        if not (CHAPTERS_MD / f"{ch['slug']}.md").exists():
            warn(f"nav marks '{ch['slug']}' published but no markdown file exists")
        if ch["slug"] not in ledger_slugs:
            warn(f"published chapter '{ch['slug']}' is not in chapter-ledger.yaml")

    env = Environment(loader=FileSystemLoader(str(TPL)),
                      autoescape=select_autoescape(["html"]))

    # fresh output
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "chapters").mkdir(parents=True)
    (OUT / "quizzes").mkdir(parents=True)
    shutil.copytree(ASSETS, OUT / "assets")

    chapters_json = json.dumps([{"slug": c["slug"], "title": c["title"]} for c in published])
    build_date = date.today().isoformat()
    common = dict(site=nav["site"], nav=nav["parts"], build_date=build_date,
                  chapters_json=chapters_json)

    search_index = []

    # ---- chapters ----
    md = make_md()
    for i, ch in enumerate(published):
        slug = ch["slug"]
        src = CHAPTERS_MD / f"{slug}.md"
        if not src.exists():
            continue
        raw = src.read_text(encoding="utf-8")
        fm, body = split_front_matter(raw, slug)
        body = preprocess(body, "../", term_by_name, term_by_slug, chapter_lookup, slug)
        md.reset()
        content_html = md.convert(body)
        toc_html = render_toc(md)

        meta = {
            "slug": slug, "num": ch["num"], "title": fm.get("title", ch["title"]),
            "part_roman": ch["part_roman"], "part_title": ch["part_title"],
            "summary": fm.get("summary", ""), "reading_minutes": fm.get("reading_minutes", 12),
            "updated": fm.get("updated", build_date), "status": fm.get("status", "published"),
            "volatility": fm.get("volatility"), "quiz": fm.get("quiz"),
        }
        prev = published[i - 1] if i > 0 else None
        nxt = published[i + 1] if i < len(published) - 1 else None

        page = env.get_template("chapter.html").render(
            root="../", current_slug=slug, current_part=ch["part_id"],
            content=content_html, toc=toc_html, meta=meta, prev=prev, next=nxt, **common)
        (OUT / "chapters" / f"{slug}.html").write_text(page, encoding="utf-8")

        search_index.append({"title": meta["title"], "part": f"Part {ch['part_roman']} · {ch['part_title']}",
                              "url": f"chapters/{slug}.html", "text": plain_text(content_html)[:600]})
        print(f"  chapter  {slug}")

    # ---- home ----
    env.get_template("index.html")  # ensure exists
    home = env.get_template("index.html").render(
        root="", current_slug=None, current_part=None,
        learning_paths=nav.get("learning_paths", []), chapter_lookup=chapter_lookup, **common)
    (OUT / "index.html").write_text(home, encoding="utf-8")

    # ---- glossary ----
    term_names = {t["slug"]: t["term"] for t in terms}
    gloss = env.get_template("glossary.html").render(
        root="", current_slug=None, current_part=15,
        terms=sorted(terms, key=lambda t: t["term"].lower()), term_names=term_names, **common)
    (OUT / "glossary.html").write_text(gloss, encoding="utf-8")
    search_index.append({"title": "Glossary", "part": "Knowledge base",
                         "url": "glossary.html", "text": " ".join(t["term"] for t in terms)})

    # ---- references ----
    reff = env.get_template("references.html").render(
        root="", current_slug=None, current_part=None, references=refs, **common)
    (OUT / "references.html").write_text(reff, encoding="utf-8")

    # ---- quizzes (yaml -> json) ----
    for qf in QUIZZES.glob("*.yaml"):
        data = load_yaml(qf)
        (OUT / "quizzes" / f"{qf.stem}.json").write_text(json.dumps(data), encoding="utf-8")

    # ---- search index ----
    (OUT / "search-index.json").write_text(json.dumps(search_index), encoding="utf-8")

    print(f"\nDone. {len(published)} chapter(s), {len(terms)} terms, {len(refs)} references.")
    print(f"Output: {OUT}")
    if WARNINGS:
        print(f"\n{len(WARNINGS)} warning(s) — review before publishing.")
    else:
        print("No drift detected between canon, ledger and content.")

    if "--serve" in sys.argv:
        import http.server, os, socketserver
        os.chdir(OUT)
        with socketserver.TCPServer(("", 8000), http.server.SimpleHTTPRequestHandler) as httpd:
            print("Serving at http://localhost:8000  (Ctrl-C to stop)")
            httpd.serve_forever()

if __name__ == "__main__":
    main()
