# Style Contract — Enterprise AI Governance Academy

This is the binding authoring standard. The chapter-authoring Skill enforces it;
the Editor pass checks against it; the Integrator owns the canonical files it
references. If a rule here conflicts with a draft, this document wins.

## Audience & register

Written for CDOs, Chief AI Officers, risk/compliance leaders, enterprise
architects, and the Big-4 advisors who serve them. Register is **consulting-grade**:
precise, confident, and useful to a practitioner — never breezy, never academic for
its own sake. Prefer plain sentences over jargon; when a term of art is unavoidable,
it must be a registered glossary term.

## Voice

- Second person for instruction ("classify at intake"), third person for description.
- Short paragraphs. One idea each.
- Claims are load-bearing: if a sentence asserts a fact, it is either sourced or tagged as judgement.
- No hedging filler ("it is important to note that"). State the thing.

## Jurisdiction lens

Every chapter defaults to the **EU + India dual spine**. Where a point is
jurisdiction-specific, say which. Where the two regimes converge, engineer to the
stricter axis and say so. US/UK/global frameworks appear as supporting context, not
the primary frame, unless a chapter is explicitly about them.

## Provenance (non-negotiable)

Every substantive claim carries one of: `{REG}` `{STD}` `{PRAC}` `{OPN}` `{ACAD}`.
A `{REG}` claim must trace to a primary source (regulator/statute/standards body)
and must have been verified — not recalled — because regulatory facts move. Opinion
is never dressed as requirement.

## Terminology (no drift)

- One term, one definition, defined once in `content/_canon/term-registry.yaml`.
- Reference registered terms with `[[wiki-links]]`; never silently redefine them.
- New term needed? Add it to the registry first (Integrator action), then use it.

## Section anatomy

The fixed 18-section structure in the chapter-authoring Skill is the definition of
done. Omissions require a stated reason. The consulting section always includes the
"What a Big 4 team does" callout, a RACI, a current→future→roadmap, and KPIs.

## Immutability

Published chapters are immutable except via a versioned revision recorded in
`chapter-ledger.yaml` (bump `version`, update `last_reviewed`/`review_due`). Never
silently rewrite published content; never renumber or re-slug a published chapter.

## Review cadence by volatility

- `high` (live regulation): re-verify facts every 90 days.
- `medium`: every 180 days.
- `low` (stable concepts): every 365 days.

## Formatting

- Diagrams are Mermaid. Tables are Markdown. Callouts use the admonition types in
  the Skill. No inline HTML styling; all presentation lives in the design system.
- Keep quotes from sources short and sparse; paraphrase and cite by registry ID.
- Do not start a body line with `---`.
