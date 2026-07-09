---
title: "Template: The AI Model Card"
slug: "12-03-model-card-template"
part: 12
summary: "A reusable model-card template that doubles as governance evidence — the sections that document what a model is, what it may and may not be used for, how it performs across subgroups, and its limitations — mapped to EU AI Act technical documentation."
reading_minutes: 12
updated: "2026-07-08"
status: published
volatility: low
quiz: "12-03"
objectives:
  - "Complete a model card covering intended use, data, performance, and limitations"
  - "Use the card as reusable evidence for EU AI Act technical documentation"
  - "Record subgroup performance and out-of-scope uses, not just headline accuracy"
---

## Learning objectives

- Complete a [[model-card|model card]] that documents intended use, data, performance, and limitations.
- Use the card as reusable evidence toward EU AI Act technical documentation and other frameworks.
- Record subgroup performance and explicit out-of-scope uses — not just a headline accuracy number.

## Executive summary

A [[model-card|model card]] is a short, structured document that travels with a model and answers the questions anyone governing, deploying, or auditing it will ask: what is this, what is it *for*, what is it *not* for, how well does it work and for whom, and what are its limits. The idea originates in the Model Cards work of Mitchell et al. (2019); its governance value is that one honest card serves many masters at once — it is the natural home for much of what the EU AI Act's technical-documentation duty (Article 11 / Annex IV), the [[nist-ai-rmf|NIST RMF]]'s Map and Measure functions, and an [[iso-42001|ISO 42001]] audit all ask for. {STD}

The card's discipline is in two often-skipped sections. **Out-of-scope uses** states plainly what the model must not be used for — the single most effective guard against a model being repurposed into a use case it was never validated for. And **subgroup performance** records how the model behaves across relevant groups, not just in aggregate, which is where unfair behaviour hides and what a [[ai-fairness-assessment|fairness assessment]] needs. A card without these two is a spec sheet, not a governance artifact.

This chapter provides the template as fillable sections with a worked example. Kept current as a versioned artifact and emitted automatically by the pipeline (see the MLOps chapter), the model card stops being paperwork and becomes evidence produced as a by-product of building the model.

## Business perspective

For executives the model card is the cheapest form of governance leverage after the use-case registry: a lightweight, standardised document that makes every model legible to risk, audit, procurement, and downstream deployers. It reduces key-person risk (the knowledge is not only in the builder's head), speeds audits (the evidence is pre-assembled), and de-risks reuse (out-of-scope uses are stated, not assumed). For models bought rather than built, requiring a card from the vendor is a fast due-diligence filter. {OPN}

## Technical perspective

```mermaid
flowchart LR
  M[Model card] --> A[Identity & version]
  M --> B[Intended use]
  M --> C[Out-of-scope uses]
  M --> D[Training & evaluation data]
  M --> E[Performance incl. subgroups]
  M --> F[Limitations & ethical considerations]
  M --> G[Governance: owner, tier, lifecycle]
  E -.serves.-> EV[EU AI Act tech doc /<br/>NIST Measure / fairness assessment]
  D -.serves.-> EV
  C -.serves.-> EV
```

### The model-card template

| Section | What to record |
|---------|----------------|
| **Identity & version** | Name, version, date, model type/architecture at a high level, [[provider|provider]]/owner, and the [[risk-tiering|risk tier]]. |
| **Intended use** | The specific tasks and contexts the model is validated and approved for; intended users. |
| **Out-of-scope uses** | Uses the model must **not** be put to, and known misuse to avoid. |
| **Training data** | Sources, time range, rights/consent basis, known gaps or representativeness limits, and lineage. |
| **Evaluation data & method** | What it was tested on and how; whether evaluation data is representative of deployment. |
| **Performance — overall and by subgroup** | Headline metrics **and** performance across relevant subgroups; false-positive/negative balance where decisions affect people. |
| **Limitations** | Where it is unreliable; [[model-drift|drift]] expectations; conditions under which it should not be trusted. |
| **Ethical considerations & risks** | Fairness, safety, privacy, and [[explainability|explainability]] considerations; residual risks accepted. |
| **Human oversight** | How [[human-oversight|human oversight]] is exercised for this model in use. |
| **Governance & lifecycle** | Accountable owner, approval status, monitoring in place, review date, and links to the FRIA/DPIA where relevant. |

### Worked example (abbreviated) — a loan-default risk model

=== "Intended use"
    Estimate probability of default to support (not replace) a credit officer's decision on unsecured personal loans, EU + India retail.
=== "Out-of-scope uses"
    Not for pricing insurance, not for employment or tenancy screening, not for automatic decline without human review.
=== "Performance by subgroup"
    AUC 0.88 overall; false-positive rate reported by age band and gender proxy, with a documented parity threshold and remediation trigger.
=== "Limitations"
    Trained pre-2025 macro conditions; revalidate on material rate-environment change; unreliable for thin-file applicants.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Do models have cards? Do the cards state out-of-scope uses and subgroup performance, or stop at accuracy? Are cards versioned with the model? For bought models, do vendors supply a card?

    **Workshop.** Fill a card for one live model; expose the missing sections (usually out-of-scope uses and subgroup performance); agree the template as the standard.

    **Deliverables.** The organisation's model-card template; a crosswalk from card sections to EU AI Act Annex IV, NIST, and ISO 42001; a backlog of cards to complete, high-risk first.

    **PowerPoint outline.** What a card is → the two sections everyone skips → one card, many frameworks → versioned + pipeline-emitted → rollout.

### RACI

| Activity | AI Gov Office | Model Owner | Validation/Risk | Data Office | Procurement (bought models) |
|----------|:---:|:---:|:---:|:---:|:---:|
| Define the card template | **A** | C | C | C | I |
| Complete the card | C | **A** | R | C | I |
| Verify subgroup performance | C | R | **A** | C | I |
| Require vendor cards | C | I | C | I | **A** |

### Current → future → roadmap

=== "Current state"
    Cards absent or ad hoc; where present, accuracy only; not versioned; vendors supply none.
=== "Future state"
    Every model has a versioned card covering intended/out-of-scope use, subgroup performance, and limitations; cards emitted by the pipeline; vendor cards required.
=== "Roadmap"
    **0-3 mo:** adopt the template; complete cards for high-risk models. **3-9 mo:** require vendor cards; crosswalk to Annex IV. **9+ mo:** auto-emit cards from the pipeline (see MLOps chapter).

**KPIs.** % models with a current card; % cards with out-of-scope uses and subgroup performance filled; vendor cards obtained; card-version coverage.

## Real enterprise & industry examples

!!! example "The card that prevented a repurpose"
    A team wanted to reuse a marketing propensity model for creditworthiness. Its card's out-of-scope-uses section explicitly barred credit decisions; the reuse was stopped before it became a high-risk system with none of the required controls.

!!! example "Subgroup section catches drift"
    A model card refreshed on schedule showed the subgroup false-positive gap widening — an early fairness-drift signal that headline accuracy had hidden.

## Best practices

- Always fill **out-of-scope uses** and **subgroup performance** — the two sections that do the governance work.
- Version the card with the model; a card that lags the model is misleading.
- Map card sections to Annex IV so one card serves the EU AI Act documentation duty. {STD}
- Require a card from vendors as a due-diligence gate.

## Anti-patterns

!!! antipattern "Spec-sheet card"
    A card that lists architecture and accuracy but omits out-of-scope uses, subgroup performance, and limitations — the parts that govern.

!!! antipattern "Stale card"
    A card frozen at v1 while the model has been retrained, so it documents a model that no longer exists.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Model repurposed beyond validation | Med | High | Explicit out-of-scope-uses section |
| Unfair subgroup behaviour hidden | Med | High | Mandatory subgroup-performance section |
| Card drifts from the model | Med | Med | Version the card with the model; pipeline emission |
| Bought model undocumented | Med | Med | Require a vendor card at procurement |

## Implementation steps & checklist

1. Adopt the card template as the standard for every model.
2. Complete high-risk models' cards first; fill out-of-scope uses and subgroup performance.
3. Version each card with its model.
4. Crosswalk sections to EU AI Act Annex IV, NIST, and ISO 42001.
5. Require vendor cards; move toward pipeline-emitted cards.

## Exercises

1. Complete a model card for a model you know; be strict about out-of-scope uses.
2. Fill the subgroup-performance section: which groups, which metric, what threshold triggers action?

## Interview questions

- Which two model-card sections do the real governance work, and why? {OPN}
- How does one model card serve the EU AI Act, NIST, and ISO 42001 at once?
- Why must a model card be versioned with the model?

## Executive talking points

- A model card makes every model legible to risk, audit, and procurement — cheap, high-leverage governance.
- The sections that matter are out-of-scope uses and subgroup performance, not the accuracy headline.
- One card serves many frameworks; require them from vendors and emit them from the pipeline.

## Official references

See the [References](../references.html) page: the original Model Cards work (`model-cards-2019`), the EU AI Act technical-documentation duty (`eu-ai-act-2024`, Article 11 / Annex IV), and the NIST AI RMF (`nist-ai-rmf-2023`).

## Cross-links

- Companion templates: [[chap:12-01-use-case-intake-template|intake and triage]] and [[chap:12-02-fria-template|the FRIA template]].
- Emitted by: [[chap:08-02-governance-in-mlops|governance in MLOps]] (cards as pipeline artifacts).
- Used throughout: [[chap:04-01-eu-ai-act-risk-classification|the EU AI Act]] technical documentation.

## Key takeaways

!!! takeaway "What to remember"
    - A model card documents **intended use, out-of-scope uses, data, subgroup performance, and limitations**.
    - The two sections that do the governance work are **out-of-scope uses** and **subgroup performance**.
    - **Version it with the model** and map it to Annex IV so **one card serves many frameworks**. {STD}
