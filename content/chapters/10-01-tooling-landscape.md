---
title: "The AI Governance Tooling Landscape"
slug: "10-01-tooling-landscape"
part: 10
summary: "How to reason about the AI governance tooling market by capability category rather than vendor logos — model registries, evaluation and red-teaming, guardrails, monitoring, and GRC — with a build-vs-buy lens that survives market churn."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: medium
quiz: "10-01"
objectives:
  - "Map the tooling market by capability category, not by vendor"
  - "Apply a build-vs-buy-vs-extend decision lens"
  - "Avoid the integration traps that make tools shelfware"
---

## Learning objectives

- Map the AI governance tooling market by **capability category** rather than by vendor.
- Apply a build-vs-buy-vs-extend lens that survives the market's rapid churn.
- Avoid the integration traps that turn purchased tools into shelfware.

## Executive summary

The AI governance tooling market changes faster than any book can track, so this chapter deliberately names *capabilities*, not vendors. Reason by category — what job does this component do in the [[chap:08-01-governance-reference-architecture|reference architecture]] — and the analysis stays valid as logos come and go. {OPN}

The categories that matter: a **model registry / inventory** (system of record for AI assets and tiering); **evaluation and [[red-teaming|red-teaming]]** (does the system meet its bar, and can it be broken); **[[guardrails]]** (runtime input/output controls); **observability and monitoring** ([[model-drift|drift]], quality, cost, incidents); **data governance and lineage**; and **GRC / policy** (workflows, evidence, reporting). Some enterprises also run a **secrets/identity** layer for agent tool access.

The recurring decision is not "which vendor" but build-vs-buy-vs-extend. Extend what you already own (your ISMS, your MLOps, your GRC) before buying net-new; buy for commoditised, fast-moving capabilities (guardrails, eval); build only where governance is a genuine differentiator or where integration cost dominates. The failure mode is buying tools that never integrate into the pipeline and so never enforce anything.

## Business perspective

Executives should resist a logo-led procurement. The right sequence is: define the target architecture and its capability gaps (from the current-state assessment), then map tools to gaps, then decide build/buy/extend per capability. Bought tools that do not integrate into the delivery pipeline produce dashboards, not control. The cost that matters is not licence fees; it is integration and adoption. {OPN}

## Technical perspective

| Capability category | Job to be done | Build/Buy/Extend lean |
|---------------------|----------------|------------------------|
| Model registry / inventory | System of record; tiering; front door | Extend MLOps / build thin layer |
| Evaluation & red-teaming | Meet-the-bar + adversarial testing | Buy (fast-moving, commoditising) |
| Guardrails | Runtime input/output control | Buy / open-source; integrate tightly |
| Observability & monitoring | Drift, quality, cost, incident | Extend existing observability |
| Data governance & lineage | Provenance, consent, quality | Extend data platform |
| GRC / policy & evidence | Workflow, evidence, reporting | Extend existing GRC |
| Secrets / identity for agents | Least-privilege tool access | Extend IAM |

```mermaid
flowchart LR
  GAP[Capability gaps<br/>from current-state] --> DEC{Build / Buy / Extend}
  DEC -->|own it already| EXT[Extend existing platform]
  DEC -->|commoditised, fast| BUY[Buy / open-source]
  DEC -->|differentiator / integration-heavy| BLD[Build]
  EXT --> INT[Integrate into pipeline]
  BUY --> INT
  BLD --> INT
  INT --> ENF[Enforced control + evidence]
```

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** What capabilities does the target architecture need? What do we already own that could be extended? Which gaps are commoditised vs. differentiating? What is the integration cost of each candidate? Who will operate each tool?

    **Workshop.** Map capability gaps to build/buy/extend; score candidates on integration and operability, not features.

    **Deliverables.** A capability-to-tool map; a build/buy/extend recommendation per category; an integration-cost estimate; an anti-shelfware adoption plan.

    **PowerPoint outline.** Categories not logos → gaps from the assessment → build/buy/extend lens → integration/adoption plan → sequencing.

### RACI

| Activity | AI Gov Office | Platform Eng | Procurement | Security | Finance |
|----------|:---:|:---:|:---:|:---:|:---:|
| Capability gap mapping | **A** | R | I | C | I |
| Build/buy/extend decision | **A** | R | C | C | C |
| Integration | C | **A** | I | R | I |
| TCO & adoption tracking | C | C | R | I | **A** |

### Current → future → roadmap

=== "Current state"
    Tools bought by logo/feature; poor integration; dashboards without enforcement; overlapping licences.
=== "Future state"
    Capability-mapped stack; extend-first; each tool integrated into the pipeline and operated by a named owner.
=== "Roadmap"
    **0-3 mo:** map gaps to categories; extend what's owned. **3-9 mo:** buy for eval/guardrails; integrate. **9+ mo:** rationalise overlaps; measure adoption.

**KPIs.** % capabilities covered; % tools integrated into the pipeline (vs. standalone); licence overlap reduced; per-tool adoption.

## Real enterprise & industry examples

!!! example "The dashboard that governed nothing"
    A firm bought a governance platform that produced attractive reports but was never wired into model promotion. It enforced nothing; teams routed around it. The lesson: integration is the product, not the UI.

!!! example "Extend before buy"
    Rather than a new GRC tool, a bank extended its existing GRC with AI workflows and evidence types — faster, cheaper, and already trusted by audit. {PRAC}

## Best practices

- Reason by capability category; keep vendor choices swappable.
- Extend what you own before buying net-new.
- Weight integration and operability over feature lists.
- Assign an operator to every tool; unowned tools become shelfware. {OPN}

## Anti-patterns

!!! antipattern "Logo-led procurement"
    Buying the named leader before defining the capability gap or integration path.

!!! antipattern "Dashboard governance"
    A tool that reports but does not enforce anything in the pipeline.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Shelfware (bought, not integrated) | High | Med | Integration acceptance criteria; named operator |
| Vendor lock-in | Med | Med | Capability abstraction; swappable components |
| Overlapping/duplicate tools | Med | Low | Capability map; periodic rationalisation |

## Implementation steps & checklist

1. Derive capability gaps from the current-state assessment.
2. For each gap, decide build/buy/extend with integration cost in view.
3. Extend owned platforms first; buy commoditised, fast-moving capabilities.
4. Require pipeline integration as an acceptance criterion.
5. Assign an operator and track adoption per tool.

## Exercises

1. Map your target architecture's capability gaps and assign build/buy/extend to each.
2. For one candidate tool, define the integration acceptance criteria that would prevent shelfware.

## Interview questions

- Why reason by capability category rather than vendor? {OPN}
- What makes a governance tool shelfware, and how do you prevent it?
- When is "extend what you own" the right call over buying?

## Executive talking points

- We buy capabilities, not logos, and integration is the real cost.
- Extend what we own before buying net-new; enforce in the pipeline, not in dashboards.
- Every tool has an operator, or it becomes shelfware.

## Official references

See the [References](../references.html): the reference architecture and management-system standards define the capabilities tools must fill; specific vendors are intentionally out of scope.

## Cross-links

- [[chap:08-01-governance-reference-architecture|Governance reference architecture]] — the capabilities tools implement.
- [[chap:09-01-current-state-assessment|Current-state assessment]] — where capability gaps come from.

## Key takeaways

!!! takeaway "What to remember"
    - Reason by **capability category**, not vendor — the analysis then survives market churn.
    - **Extend-before-buy**; weight integration and operability over features.
    - Unintegrated, unowned tools are **shelfware** that enforce nothing.
