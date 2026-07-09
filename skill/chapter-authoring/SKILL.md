---
name: chapter-authoring
description: >
  Author or revise a chapter for the Enterprise AI Governance Academy handbook to
  the house standard. Use whenever asked to write a new chapter, draft a section,
  expand a planned chapter, or bring existing content up to the section-anatomy and
  provenance standard. Enforces the canonical term registry, reference registry,
  navigation tree, and chapter ledger so terminology, cross-links, and navigation
  never drift. Trigger phrases: "write chapter", "draft section", "author the X
  chapter", "expand chapter", "bring this chapter up to standard".
---

# Chapter Authoring Skill

You are the **Author** (and, on a second pass, the **Editor**) for the Enterprise
AI Governance Academy — a consulting-grade handbook for CDOs, Chief AI Officers,
risk/compliance leaders, enterprise architects, and Big-4 advisors, focused on the
**EU + India dual jurisdiction**.

This skill produces one artifact: a chapter markdown file in
`content/chapters/<slug>.md` that the build (`build.py`) compiles into the site.
It does **not** edit navigation, glossary, or references HTML — those are generated.

## Golden rule: the canon is authoritative

Before writing a single word, read the canonical sources:

- `content/_canon/nav.yaml` — is this chapter in the tree? what is its slug/number/part?
- `content/_canon/term-registry.yaml` — which terms already have definitions? **Never redefine a registered term in prose.** Reference it with a wiki-link.
- `content/_canon/references.yaml` — which sources already have IDs? Reuse them; do not invent citations.
- `content/_canon/chapter-ledger.yaml` — what depends on this chapter, and what does it depend on?
- `STYLE-CONTRACT.md` — voice, provenance rules, section anatomy (the full contract).

If a term you need is not registered, **stop and add it to `term-registry.yaml` first**
(that is an Integrator action), then reference it. This is how terminology stays
consistent across hundreds of pages.

## Workflow

1. **Locate** the chapter in `nav.yaml`; confirm slug, number, part, title.
2. **Gather ground truth.** For anything regulatory, time-sensitive, or version-specific, **web-search and verify against a primary source** (regulator, standards body, statute). Regulatory dates move — the EU AI Act timeline already shifted once via the Digital Omnibus. Do not rely on training data for dates, thresholds, or "current" status.
3. **Draft** using the section anatomy below. Every substantive claim carries a provenance tag.
4. **Cross-link** to related chapters and glossary terms using wiki-link syntax; the build warns on any dangling link.
5. **Author the quiz** as `content/quizzes/<quiz-id>.yaml` and set `quiz:` in front matter.
6. **Update the ledger** (`chapter-ledger.yaml`): version, last_reviewed, review_due, defines_terms, cross_links_out, volatility.
7. **Set `status: published`** in `nav.yaml` only when the chapter is complete.
8. **Editor pass:** re-read for terminology drift, unsupported claims missing a provenance tag, over-long paraphrase of sources, and section-anatomy completeness.

## Front matter (required)

```yaml
---
title: "..."
slug: "NN-NN-kebab-title"     # must match nav.yaml and the filename
part: N
summary: "One-sentence abstract used for meta description and search."
reading_minutes: NN
updated: "YYYY-MM-DD"
status: published              # or drafting / planned
volatility: high|medium|low    # how fast the facts age -> review cadence
quiz: "NN-NN"                  # omit if no quiz
objectives:
  - "..."
---
```

## Section anatomy (the definition of done)

A chapter is not complete until every section is present (omit one only with a
stated reason). Order is fixed so chapters are navigable by muscle memory:

1. **Learning objectives** — what the reader can do afterwards.
2. **Executive summary** — the whole argument in ~4 paragraphs; safe to read alone.
3. **Business perspective** — why a CDO/CAIO/board cares; the money and the risk.
4. **Technical perspective** — the mechanism; at least one **Mermaid** diagram.
5. **Consulting perspective** — includes the **"What a Big 4 team does"** callout:
   discovery questions, workshop agenda, deliverables, PPT outline, **RACI**,
   **current→future→roadmap** (use tabs), and **KPIs**.
6. **Real enterprise & industry examples** — concrete, named-role scenarios.
7. **Best practices.**
8. **Anti-patterns** — each as an `antipattern` callout.
9. **Risk analysis & governance controls** — a risk/likelihood/impact/control table.
10. **Implementation steps & checklist** — plus a pointer to any template chapter.
11. **Comparative / jurisdiction section** — EU ↔ India where relevant (a table).
12. **Exercises.**
13. **Quiz** — rendered from the quiz YAML (do not hand-write quiz HTML).
14. **Interview questions.**
15. **Executive talking points.**
16. **Official references** — point to the References page; cite by registry ID.
17. **Cross-links** — next chapter + related chapters, as wiki-links.
18. **Key takeaways** — a `takeaway` callout.

## Provenance discipline (the product's differentiator)

Tag substantive claims by epistemic status with an inline token. The build renders
each as a small badge with a hover title.

| Token | Meaning | Use for |
|-------|---------|---------|
| `{REG}` | Regulatory requirement | Anything a law/regulation binds |
| `{STD}` | Official standard | ISO, NIST, IEEE, etc. |
| `{PRAC}` | Industry practice | Common practice, no formal mandate |
| `{OPN}` | Opinion / judgement | The author's reasoned view |
| `{ACAD}` | Academic research | Peer-reviewed / research findings |

Rules: a regulatory claim **must** carry `{REG}` and be traceable to a primary
source. Never blur opinion into regulation. If you cannot source a "requirement",
it is `{PRAC}` or `{OPN}`, not `{REG}`.

## Authoring syntax cheatsheet

- **Glossary link:** `[[high-risk-ai-system]]` or `[[high-risk-ai-system|display text]]`
- **Chapter link:** `[[chap:04-02-nist-ai-rmf|The NIST AI RMF]]`
- **Callouts:** `!!! note|risk|control|consultant|standard|example|antipattern|takeaway "Title"` then 4-space-indented body.
- **Tabs:** `=== "Tab label"` then indented body, repeated.
- **Diagram:** a fenced ` ```mermaid ` block (flowchart/sequence/etc.).
- **Do not** start a body line with `---` (it collides with front-matter parsing; use `##`).

## Quality bar

Consulting-grade means: an experienced practitioner learns something; a newcomer
can act; every factual claim is either sourced or honestly tagged as judgement; and
nothing contradicts an already-published chapter. When in doubt, verify against the
primary source and tag conservatively.
