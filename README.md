# Enterprise AI Governance Academy

A consulting-grade, EU + India dual-jurisdiction handbook on governing AI in the
enterprise. Authored in Markdown against a canonical single source of truth, built
into a **framework-free static site** (plain HTML/CSS/JS) for deployment on Render.

## Why a build step

The handbook must (a) ship as vanilla static files and (b) keep navigation,
glossary, cross-links, search, and progress tracking perfectly consistent across
hundreds of chapters. Hand-maintaining shared navigation across that many HTML files
guarantees drift. So chapters are authored in Markdown; `build.py` **generates** the
static site — nav, glossary, references, search index, and prev/next are all derived
from canonical files and cannot drift. The output in `site/` is exactly the plain
HTML/CSS/JS the brief calls for.

## Layout

```
content/_canon/        Single source of truth (Integrator owns these)
  nav.yaml             Part/chapter tree -> nav, breadcrumbs, prev/next, home index
  term-registry.yaml   One definition per term -> glossary + [[wiki-links]]
  references.yaml      Deduplicated citations -> References page
  chapter-ledger.yaml  What exists, versions, dependencies, review cadence
content/chapters/      Chapter markdown (_template.md is the authoring skeleton)
content/quizzes/       Quiz YAML (built to JSON)
templates/             Jinja2 templates (build-time only)
assets/                css / js / data  (copied verbatim to the site)
skill/chapter-authoring/SKILL.md   Reusable chapter-generation procedure
build.py               The build step
STYLE-CONTRACT.md      The binding authoring standard
site/                  BUILD OUTPUT (git-ignored)
```

## Build & preview

```bash
pip install -r requirements.txt
python build.py            # -> ./site
python build.py --serve    # build + serve at http://localhost:8000
```

The build prints a **drift report**: any chapter marked published in `nav.yaml`
without a markdown file, any dangling `[[wiki-link]]`, and any published chapter
missing from the ledger.

## Deploy (Render)

`render.yaml` configures a static site: build command
`pip install -r requirements.txt && python build.py`, publish path `./site`.

## The operating model

Five roles produce the handbook. Three are best run in a Claude Project (shared
context); two need a file+git environment (Claude Code).

| Role | Owns | Runs in |
|------|------|---------|
| Author | Chapter prose to the section anatomy | Claude Project |
| Editor | Terminology, dedup, cross-links, readability | Claude Project |
| Curriculum | Learning paths, quizzes, objectives | Claude Project |
| Web/UX | Design system, templates, build script | Claude Code |
| Integrator | The canonical files + immutability | Claude Code |

Adding a chapter: set it `published` in `nav.yaml` → write `content/chapters/<slug>.md`
per the Skill → add its quiz → update `chapter-ledger.yaml` → `python build.py` →
resolve any warnings. Everything else regenerates.

## Status

Phase 0 (Foundation): repo, design system, build engine, canon, the reusable Skill,
and one flagship golden-reference chapter — **4.1 The EU AI Act Risk-Classification
Framework**. All other chapters are scaffolded as `planned` in the nav and appear
greyed with a "soon" marker until authored.

> Content is professional education, not legal advice. Regulatory facts — especially
> EU AI Act timelines post-Digital-Omnibus and India DPDP phase-in dates — are
> volatile; verify against primary sources each review cycle.
