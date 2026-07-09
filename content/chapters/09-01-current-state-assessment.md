---
title: "Running an AI Governance Current-State Assessment"
slug: "09-01-current-state-assessment"
part: 9
summary: "A repeatable method for the engagement that starts every AI governance programme: discover the real AI estate (including shadow AI), assess maturity against a capability model, and produce a prioritised, costed roadmap."
reading_minutes: 14
updated: "2026-07-08"
status: published
volatility: low
quiz: "09-01"
objectives:
  - "Run a structured discovery that surfaces shadow AI"
  - "Assess maturity across governance capability dimensions"
  - "Turn findings into a prioritised, costed roadmap"
---

## Learning objectives

- Run a discovery that surfaces the real AI estate, including [[shadow-ai|shadow AI]].
- Assess maturity across the capability dimensions of an AI governance programme.
- Convert findings into a prioritised, costed roadmap an executive will fund.

## Executive summary

Every AI governance programme begins with the same engagement: find out what is actually there and how far it is from where it needs to be. Done well, the current-state assessment is diagnostic and mobilising; done badly, it is a survey that no one acts on. The discipline is threefold — **discover** the estate (you cannot govern what you have not inventoried), **assess** maturity against a capability model, and **prioritise** the gaps into a roadmap tied to risk and regulatory deadlines.

The hardest part is discovery, because the most consequential AI is often ungoverned and unrecorded: teams using foundation-model APIs, embedded vendor AI, spreadsheet models. A good assessment triangulates — interviews, procurement and cloud-spend analysis, and a use-case survey — to expose the shadow estate, then tiers each use case so effort follows risk.

The output is not a maturity score for its own sake. It is a costed, sequenced roadmap: quick wins that reduce the sharpest risks now, foundational investments (the [[ai-inventory|inventory]], the registry, the [[ai-governance|governance]] body), and a path to the target operating model.

## Business perspective

The assessment is what converts "we should govern AI" into a funded programme. Its job is to make risk visible and specific — this many high-risk systems, this far from conformity, this exposed under these deadlines — and to attach a credible cost and sequence to closing the gap. Executives fund roadmaps, not maturity scores; the assessment's deliverable must be the former. {OPN}

## Technical perspective

```mermaid
flowchart LR
  D[Discover<br/>interviews, spend analysis,<br/>use-case survey] --> I[Inventory & tier<br/>every AI use case]
  I --> A[Assess maturity<br/>capability model]
  A --> G[Gap analysis<br/>vs. target + regulation]
  G --> R[Prioritised, costed roadmap]
```

A workable capability model assesses maturity (e.g. 1–5) across dimensions: strategy & accountability; use-case inventory & tiering; data governance; model development & validation; runtime controls & monitoring; policy & standards; skills & culture; and third-party/AI supply chain. Each dimension gets a current and target level; the delta drives the roadmap.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Who owns AI risk? Is there an inventory, and how was it built? How do teams access models and infrastructure (the shadow-AI tell)? What is validated, monitored, documented? Which systems touch regulated decisions or personal data?

    **Workshop.** Score the capability model with stakeholders; force target levels tied to the risk appetite; surface the three gaps that matter most.

    **Deliverables.** An AI use-case inventory with tiers; a maturity assessment across dimensions; a gap analysis vs. target and regulation; a prioritised, costed roadmap; an executive summary of exposure.

    **PowerPoint outline.** The real estate (incl. shadow AI) → maturity heatmap → top exposures → roadmap with quick wins → investment ask.

### RACI

| Activity | Engagement Lead | AI Gov Sponsor | Business Units | Data/Platform | Risk & Legal |
|----------|:---:|:---:|:---:|:---:|:---:|
| Discovery & inventory | **A** | C | R | R | C |
| Maturity assessment | **A** | C | C | C | C |
| Gap & exposure analysis | **A** | C | I | C | R |
| Roadmap & costing | R | **A** | C | C | C |

### Current → future → roadmap

=== "Current state"
    No inventory; shadow AI unknown; maturity unassessed; no roadmap; funding stalled on vagueness.
=== "Future state"
    Complete tiered inventory; scored maturity; quantified exposure; a funded, sequenced roadmap owned by a sponsor.
=== "Roadmap"
    **Weeks 1-3:** discovery + inventory. **Weeks 3-6:** maturity + gap analysis. **Weeks 6-8:** roadmap, costing, executive readout.

**KPIs.** Use cases discovered (esp. previously-unknown); % estate tiered; dimensions assessed; roadmap items funded.

## Real enterprise & industry examples

!!! example "The shadow estate"
    Spend analysis revealed 40+ teams calling foundation-model APIs directly, none registered. The inventory tripled overnight; the roadmap's first item became the registry front door.

!!! example "Exposure that unlocked funding"
    Quantifying that nine high-risk systems were far from EU AI Act conformity — with the deadline attached — turned a stalled proposal into a funded programme in one board meeting.

## Best practices

- Triangulate discovery (interviews + spend + survey); do not trust a single source.
- Tier as you inventory so effort follows risk from day one.
- Tie every gap to a risk and, where relevant, a regulatory deadline.
- Deliver a costed roadmap, not a maturity score. {OPN}

## Anti-patterns

!!! antipattern "Survey-and-shelf"
    A maturity assessment with no roadmap and no owner. It produces a number and no change.

!!! antipattern "Inventory by self-report only"
    Relying solely on teams to declare their AI. The riskiest systems are precisely the ones no one volunteers.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Shadow AI missed | High | High | Spend/cloud analysis + procurement review |
| Assessment not actioned | High | Med | Roadmap with owner, cost, and sequence |
| Effort misallocated | Med | Med | Risk tiering drives prioritisation |

## Implementation steps & checklist

1. Triangulate discovery across interviews, spend, and a survey.
2. Build the inventory and tier every use case.
3. Score maturity across the capability dimensions.
4. Run gap analysis vs. target and regulatory deadlines.
5. Produce a prioritised, costed roadmap with an accountable sponsor.

## Exercises

1. List the discovery sources you would use to surface shadow AI in your organisation.
2. Score two capability dimensions at current and target level and justify the delta.

## Interview questions

- Why is discovery the hardest part of a current-state assessment? {OPN}
- How do you make an assessment mobilising rather than shelf-ware?
- How does risk tiering shape the roadmap?

## Executive talking points

- We cannot govern what we have not inventoried; discovery (incl. shadow AI) comes first.
- The deliverable is a costed roadmap tied to risk and deadlines — not a maturity score.
- Quick wins reduce the sharpest risks now while foundations are built.

## Official references

See the [References](../references.html): the NIST AI RMF (Map/Measure inform the capability model) and ISO/IEC 42001 (target-state management system).

## Cross-links

- [[chap:12-01-use-case-intake-template|The use-case intake & triage template]] — the instrument discovery feeds.
- [[chap:08-01-governance-reference-architecture|Governance reference architecture]] — the common target state.
- [[chap:03-01-operating-models|Operating models]] — where the roadmap's ownership lands.

## Key takeaways

!!! takeaway "What to remember"
    - The assessment is **discover → assess → prioritise**; discovery (surfacing shadow AI) is the hard part.
    - **Tier as you inventory** so effort follows risk.
    - Deliver a **costed, sequenced roadmap** with an owner — not a maturity score.
