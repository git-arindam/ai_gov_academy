---
title: "Evaluating and Selecting AI Governance Tooling"
slug: "10-02-tooling-evaluation"
part: 10
summary: "A disciplined selection method for AI governance tools — proof-of-integration over demos, a weighted scorecard that privileges enforcement and evidence, and exit criteria — so the choice survives the market's churn and the tool actually governs."
reading_minutes: 12
updated: "2026-07-08"
status: published
volatility: medium
quiz: "10-02"
objectives:
  - "Run a selection that privileges integration and enforcement over features"
  - "Score candidates with a weighted rubric tied to the reference architecture"
  - "Set proof-of-integration and exit criteria before buying"
---

## Learning objectives

- Run a tool selection that privileges integration and enforcement over feature demos.
- Score candidates with a weighted rubric tied to the [[chap:08-01-governance-reference-architecture|reference architecture]] capabilities.
- Set proof-of-integration and exit criteria *before* committing, so the choice survives market churn.

## Learning objectives recap

This chapter is the how-to companion to the [[chap:10-01-tooling-landscape|tooling-landscape]] chapter: that one said reason by capability, extend before buy; this one gives the selection method for the "buy" cases.

## Executive summary

The [[chap:10-01-tooling-landscape|landscape chapter]] established the strategy: reason by capability category, extend what you own, and buy only the commoditised, fast-moving pieces. This chapter is the disciplined *how* of buying. The central failure mode in AI governance tooling procurement is choosing on the demo — a polished UI and a compelling feature list — and discovering post-purchase that the tool does not integrate into the pipeline and therefore enforces nothing. {OPN}

The antidote is a selection method built on three commitments. First, **proof-of-integration over proof-of-concept**: the deciding test is whether the tool actually plugs into your registry, pipeline, and evidence store — not whether it demos well in the vendor's sandbox. Second, a **weighted scorecard** that privileges enforcement, evidence generation, and interoperability over feature breadth. Third, **exit criteria defined before you buy**: how you would leave, and what you would keep, so a fast-moving market does not trap you.

The output is not just a vendor choice; it is a defensible, documented decision that a governance body and, later, an auditor can understand — including why alternatives were rejected.

## Business perspective

Executives should insist that AI governance tools are bought the way critical infrastructure is bought, not the way apps are bought. The cost that matters is total cost of ownership dominated by integration and adoption, not licence fees, and the risk that matters is buying a tool that becomes shelfware. A short, disciplined selection that ends in a proof-of-integration on the organisation's own pipeline is cheap insurance against an expensive, unused purchase. {OPN}

## Technical perspective

```mermaid
flowchart TD
  A[Capability gap<br/>from current-state] --> B[Shortlist by capability fit<br/>2-4 candidates]
  B --> C[Weighted scorecard<br/>enforcement > evidence > interop > UX > cost]
  C --> D[Proof-of-integration<br/>on our own pipeline]
  D --> E{Enforces a real gate?<br/>Emits usable evidence?}
  E -- no --> F[Reject / re-shortlist]
  E -- yes --> G[Decision record<br/>+ exit criteria]
  G --> H[Onboard with a named operator]
```

A weighted scorecard that resists demo-dazzle (illustrative weights):

| Criterion | Weight | What "good" looks like |
|-----------|:---:|------------------------|
| Enforcement | 30% | Can block/condition an action in the pipeline, not just report |
| Evidence generation | 25% | Emits structured, exportable evidence into our store |
| Interoperability | 20% | Open APIs; fits registry/MLOps/GRC we already run |
| Operability | 15% | A named team can run it; sane failure modes |
| Total cost of ownership | 10% | Integration + adoption cost, not just licence |

Note what is *not* weighted heavily: feature count and UI polish. Both dazzle in demos and predict little about whether the tool governs. {OPN}

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** What capability gap (from the assessment) does this buy fill? What must it integrate with? Will the vendor run a proof-of-integration on *your* pipeline, not their sandbox? What does exit look like? Who will operate it?

    **Workshop.** Agree the scorecard weights with stakeholders before seeing any demo, so criteria are not reverse-engineered to the favourite vendor.

    **Deliverables.** A weighted scorecard; a proof-of-integration test plan; a decision record with rejected alternatives; exit criteria and a TCO estimate.

    **PowerPoint outline.** Buy like infrastructure → the scorecard (weights agreed first) → proof-of-integration → decision record → exit criteria.

### RACI

| Activity | AI Gov Office | Platform Eng | Procurement | Security | Finance |
|----------|:---:|:---:|:---:|:---:|:---:|
| Define scorecard weights | **A** | R | C | C | C |
| Run proof-of-integration | C | **A** | I | R | I |
| Decision record | **A** | R | C | C | C |
| Exit criteria & TCO | C | C | **A** | I | R |

### Current → future → roadmap

=== "Current state"
    Tools chosen on demo and analyst ranking; no proof-of-integration; no exit plan; overlapping purchases.
=== "Future state"
    Selection driven by a weight-first scorecard and a proof-of-integration on the real pipeline; documented decisions; defined exit criteria; a named operator per tool.
=== "Roadmap"
    **0-1 mo:** agree scorecard weights and shortlist. **1-3 mo:** run proofs-of-integration; decide with a record. **Ongoing:** review against exit criteria at renewal.

**KPIs.** % buys with a proof-of-integration; % with a documented decision record and exit criteria; tools with a named operator; post-purchase adoption.

## Real enterprise & industry examples

!!! example "The demo winner that didn't integrate"
    The tool that demoed best could not emit evidence into the firm's store or gate its pipeline. A proof-of-integration — required before purchase — surfaced this and the shortlist was revisited, avoiding a six-figure shelfware buy.

!!! example "Weights first, favourites second"
    A team agreed scorecard weights before any vendor meeting. When the flashy incumbent scored poorly on enforcement and evidence, the weight-first discipline made the uncomfortable-but-correct choice defensible to leadership.

## Best practices

- Agree scorecard weights before seeing demos.
- Require a proof-of-integration on your own pipeline, not the vendor sandbox.
- Weight enforcement and evidence above features and UI.
- Define exit criteria and TCO before committing; assign an operator on day one.

## Anti-patterns

!!! antipattern "Demo-driven selection"
    Choosing on UI and feature breadth, then discovering the tool cannot enforce or emit evidence in your environment.

!!! antipattern "Reverse-engineered criteria"
    Writing the scorecard after falling for a vendor, so the weights rationalise a decision already made.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Buying shelfware | High | Med | Proof-of-integration gate before purchase |
| Criteria bias to a favourite | Med | Med | Weights agreed before demos |
| Lock-in with no exit | Med | Med | Exit criteria + capability abstraction |
| No one operates the tool | Med | Med | Named operator assigned at selection |

## Implementation steps & checklist

1. Derive the capability gap from the current-state assessment.
2. Agree scorecard weights before any demo.
3. Shortlist 2–4 candidates by capability fit.
4. Run a proof-of-integration on your own pipeline.
5. Record the decision (with rejected alternatives) and exit criteria; assign an operator.

## Exercises

1. Draft the scorecard weights you would defend for a guardrails tool.
2. Write the proof-of-integration test that would prove a tool actually enforces a gate.

## Interview questions

- Why is proof-of-integration a better test than proof-of-concept? {OPN}
- Why agree scorecard weights before seeing demos?
- What belongs in a tool-selection decision record, and why include rejected alternatives?

## Executive talking points

- We buy governance tools like infrastructure: proof-of-integration, not demo appeal.
- The scorecard privileges enforcement and evidence over features and UI.
- Every buy has exit criteria and a named operator before we commit.

## Official references

See the [References](../references.html) page: the reference architecture and management-system standards define the capabilities against which tools are scored; specific vendors remain out of scope.

## Cross-links

- Companion to: [[chap:10-01-tooling-landscape|The AI governance tooling landscape]].
- Scores against: [[chap:08-01-governance-reference-architecture|the reference architecture]] capabilities.
- Sourced from: [[chap:09-01-current-state-assessment|the current-state assessment]] gaps.

## Key takeaways

!!! takeaway "What to remember"
    - Decide on **proof-of-integration on your own pipeline**, not the demo.
    - Use a **weight-first scorecard** privileging enforcement and evidence over features.
    - Define **exit criteria and an operator before buying** — the market churns; your decision shouldn't trap you.
