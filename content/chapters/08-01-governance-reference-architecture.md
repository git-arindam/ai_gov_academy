---
title: "An AI Governance Reference Architecture"
slug: "08-01-governance-reference-architecture"
part: 8
summary: "A layered reference architecture that embeds governance controls into the AI delivery pipeline — from a use-case registry and policy engine to guardrails, evaluation, monitoring, and an evidence store — so governance is enforced by the platform, not by goodwill."
reading_minutes: 15
updated: "2026-07-08"
status: published
volatility: low
quiz: "08-01"
objectives:
  - "Describe the layers of an AI governance reference architecture"
  - "Explain where each control is enforced in the delivery pipeline"
  - "Show how the architecture generates evidence for multiple frameworks"
---

## Learning objectives

- Describe the layers of an AI governance reference architecture and what each does.
- Explain where controls are *enforced* — in the platform and pipeline, not in policy documents.
- Show how the architecture produces the evidence the EU AI Act, NIST RMF, ISO 42001, and DPDP all demand, once.

## Executive summary

Policies do not stop unsafe AI; systems do. A governance reference architecture is the set of platform components that make governance the path of least resistance — where the [[ai-inventory|use-case registry]] is the front door, controls are enforced in the pipeline, and evidence is captured automatically as a by-product of doing the work. The goal is that a team cannot ship a high-risk model *without* having passed the gates, because the platform requires it.

The architecture has six layers: a governance-and-policy layer (registry, tiering, policy engine); a data layer (lineage, quality, consent); a development layer (model registry, [[model-card|model cards]], validation); a runtime layer ([[guardrails]], [[human-in-the-loop|human-in-the-loop]] gates, [[autonomy-gating|autonomy gating]]); an observability layer (monitoring, drift, incident, audit log); and an evidence layer that assembles conformity documentation on demand.

Its payoff is leverage: build the evidence layer once and it serves every framework, because the underlying obligations converge. This is the architectural expression of the principle *AI proposes, deterministic code verifies, human executes*.

## Business perspective

Executives fund this architecture for the same reason they fund CI/CD: it turns a manual, error-prone, people-dependent process into an enforced, observable, auditable one. The alternative — governance by committee and goodwill — does not scale past a handful of systems and collapses under audit. The architecture also lowers the marginal cost of each new regulation: once the evidence layer exists, a new framework is a new report over the same data, not a new programme. {OPN}

## Technical perspective

```mermaid
flowchart TD
  subgraph GOV[Governance & policy]
    REG[Use-case registry + risk tiering]
    POL[Policy engine / gates]
  end
  subgraph DATA[Data layer]
    LIN[Lineage & quality]
    CON[Consent & purpose]
  end
  subgraph DEV[Development layer]
    MR[Model registry + model cards]
    VAL[Independent validation]
  end
  subgraph RUN[Runtime layer]
    GR[Guardrails]
    HITL[Human-in-the-loop / autonomy gates]
  end
  subgraph OBS[Observability layer]
    MON[Monitoring & drift]
    LOG[Audit log & incident]
  end
  EVID[Evidence store<br/>conformity docs on demand]
  REG --> POL --> MR --> VAL --> GR --> MON
  DATA --> MR
  RUN --> OBS
  GOV --> EVID
  DEV --> EVID
  OBS --> EVID
```

The enforcement points matter more than the boxes. Tiering at the registry decides how heavy the downstream gates are. The policy engine blocks promotion of a high-risk model without a completed validation and model card. Runtime guardrails and autonomy gates enforce the [[ai-lifecycle|lifecycle]]'s deployment and monitoring stages. The evidence store subscribes to all of them, so documentation is a query, not a scramble.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Is there a single front door for AI use cases? Are gates enforced by tooling or by meetings? Is model-card and validation evidence captured automatically? Do monitors emit to an audit log? Can you produce conformity evidence for one system on demand today?

    **Workshop.** Trace one system through the six layers; mark which controls are enforced by the platform vs. by people; identify the highest-leverage automation.

    **Deliverables.** A target reference architecture; a build-vs-buy component map (see the tooling chapter); an evidence-model design; a phased platform roadmap.

    **PowerPoint outline.** Governance by system, not goodwill → the six layers → enforcement points → the evidence-once payoff → platform roadmap.

### RACI

| Activity | AI Gov Office | Platform Eng | Data Office | Security | Risk |
|----------|:---:|:---:|:---:|:---:|:---:|
| Registry & policy engine | **A** | R | C | C | C |
| Data lineage & consent | C | R | **A** | C | I |
| Model registry & validation | C | R | C | C | **A** |
| Runtime guardrails & gates | C | **A** | I | R | C |
| Observability & evidence | **A** | R | C | C | C |

### Current → future → roadmap

=== "Current state"
    Governance in slide decks and spreadsheets; no enforced gates; evidence assembled by hand before audits.
=== "Future state"
    Registry front door; policy-engine gates; automatic evidence capture; runtime guardrails and monitoring feeding an audit log and evidence store.
=== "Roadmap"
    **0-6 mo:** stand up the registry + tiering + evidence store. **6-12 mo:** policy-engine gates and model-card automation. **12+ mo:** runtime guardrails, autonomy gates, drift monitoring wired to evidence.

**KPIs.** % use cases entering via the registry; % gates enforced by tooling; time to produce conformity evidence for one system; % high-risk systems with live monitoring.

## Real enterprise & industry examples

!!! example "The registry as the front door"
    A bank made its use-case registry the only way to obtain model-serving infrastructure. Overnight, [[shadow-ai|shadow AI]] dropped, because access required registration and tiering — governance enforced by the platform, not the policy.

!!! example "Evidence on demand"
    Asked by a regulator for conformity documentation on a credit model, a firm produced it in a day from its evidence store rather than reconstructing it over weeks — because the store had subscribed to validation, monitoring, and change events all along.

## Best practices

- Make the registry the mandatory front door tied to infrastructure access.
- Enforce gates in the policy engine, not in meetings.
- Capture evidence as a by-product of the pipeline, not as an audit-time task.
- Design the evidence model to serve all frameworks once. {OPN}

## Anti-patterns

!!! antipattern "PowerPoint governance"
    A reference architecture that lives only in a deck. If gates are not enforced by tooling, they are suggestions.

!!! antipattern "Per-framework rebuilds"
    Building separate evidence pipelines for the EU Act, ISO 42001, and DPDP. The obligations converge; the evidence layer should be shared.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Shadow AI bypassing governance | High | High | Registry as mandatory front door to infra |
| Unenforced gates | High | High | Policy engine blocks non-conformant promotion |
| Audit-time evidence scramble | High | Med | Automatic evidence capture into a store |
| Framework-specific silos | Med | Med | Shared evidence model, per-framework reports |

## Implementation steps & checklist

1. Stand up the use-case registry and tie it to infrastructure access.
2. Implement risk tiering at registration.
3. Add a policy engine that gates promotion on validation + model card.
4. Wire runtime guardrails and human/autonomy gates.
5. Emit monitoring and change events to an audit log and evidence store.
6. Build per-framework reports over the shared evidence model.

## Exercises

1. Draw your six-layer architecture and mark which controls are tool-enforced today.
2. Design the evidence record for one high-risk system: what is captured, from where, when.

## Interview questions

- Why is "governance by tooling" more reliable than "governance by committee"? {OPN}
- Where in the architecture is the EU AI Act's conformity evidence produced?
- How does the registry reduce shadow AI?

## Executive talking points

- Governance must be enforced by the platform; policies alone don't stop unsafe AI.
- Capture evidence once as a pipeline by-product; every framework is then a report.
- The registry front door is the single highest-leverage control.

## Official references

See the [References](../references.html): ISO/IEC 42001 (the management system the architecture implements) and the NIST AI RMF (the functions it operationalises).

## Cross-links

- [[chap:09-01-current-state-assessment|Current-state assessment]] — how to find the gaps this architecture fills.
- [[chap:10-01-tooling-landscape|The tooling landscape]] — build-vs-buy for each component.
- [[chap:04-04-iso-42001|ISO/IEC 42001]] — the management system this realises.

## Key takeaways

!!! takeaway "What to remember"
    - Governance is enforced by **systems**: registry, policy engine, guardrails, observability, evidence store.
    - The **registry front door** tied to infrastructure access is the highest-leverage control against shadow AI.
    - Build the **evidence layer once**; every framework becomes a report over shared data.
