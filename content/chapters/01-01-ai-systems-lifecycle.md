---
title: "The Enterprise AI System Lifecycle"
slug: "01-01-ai-systems-lifecycle"
part: 1
summary: "The stages every enterprise AI system passes through, and why governance controls must attach to specific lifecycle stages rather than being bolted on at the end."
reading_minutes: 12
updated: "2026-07-08"
status: published
volatility: low
quiz: "01-01"
objectives:
  - "Name the stages of the AI system lifecycle and the decisions made at each"
  - "Locate where each major governance control attaches to the lifecycle"
  - "Explain why late-stage governance is remediation, not control"
---

## Learning objectives

- Name the stages of the [[ai-lifecycle|AI system lifecycle]] and the decisions taken at each.
- Locate where the major governance controls attach — and why attaching them anywhere else fails.
- Explain to a delivery team why governance is a lifecycle property, not a launch gate.

## Executive summary

An AI system is not a document you approve once; it is a thing that lives, drifts, and can fail long after launch. Governing it means attaching controls to the **stages** it passes through — framing, data, build, validation, deployment, monitoring, retirement — so that each stage produces the evidence the next one, and the regulator, will demand. {PRAC}

The single most expensive mistake in enterprise AI is treating governance as a launch gate. By the time a model reaches a launch review, the data decisions that determine its bias, the design decisions that determine its explainability, and the sourcing decisions that determine its [[gpai|provider/deployer]] status are already made. {OPN} A lifecycle view moves those decisions to the stage where they are cheap to change.

This chapter establishes the lifecycle vocabulary the rest of the handbook uses. Every later control — the EU AI Act's eight obligation families, [[chap:04-04-iso-42001|ISO 42001]]'s management system, [[model-risk-management|model risk management]] validation — maps onto one or more of these stages.

## Business perspective

For a CDO or CAIO, the lifecycle is a budgeting and accountability tool. Each stage has an owner, a cost, and a failure mode; naming them turns "we do AI responsibly" into a set of fundable, auditable activities. The board-level message is simple: the cost of a control rises by roughly an order of magnitude at each stage it is deferred, and the cost of an uncontrolled failure — a biased credit model, a leaking chatbot — lands entirely in production. {OPN}

## Technical perspective

The lifecycle is best read as a loop, not a line: monitoring feeds back into reframing and retraining.

```mermaid
flowchart LR
  A[1. Problem framing] --> B[2. Data sourcing & governance]
  B --> C[3. Development & training]
  C --> D[4. Validation & testing]
  D --> E[5. Deployment & release]
  E --> F[6. Monitoring & operation]
  F -->|drift, incidents, new data| A
  F --> G[7. Change or retirement]
```

| Stage | Key decision | Primary control | Evidence produced |
|-------|--------------|-----------------|-------------------|
| Problem framing | Should we use AI at all? Risk tier? | Use-case intake + [[risk-tiering|risk tiering]] | Intake record, tier, role |
| Data sourcing | What data, from where, with what rights? | Data governance; lawful basis | Data lineage, DPIA |
| Development | Which model, built or bought? | Design review; [[foundation-model]] due diligence | Design doc, [[model-card]] |
| Validation | Is it accurate, robust, fair? | Independent validation; bias testing | Validation report |
| Deployment | Go / no-go under whose authority? | Governance gate; [[human-oversight]] design | Approval record |
| Monitoring | Is it still performing? | Drift & performance monitoring | Monitoring logs, incidents |
| Change/retirement | Modify (and re-govern) or retire? | Change control; immutability of record | Version history |

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Can you produce a list of AI systems and their lifecycle stage? Who owns each stage? Where does evidence live? What happens when a model drifts?
    **Workshop.** Map 3–5 real systems onto the lifecycle; find the stages with no owner and no evidence.
    **Deliverables.** A lifecycle-control matrix (stage × control × owner × evidence), and a gap list.
    **PPT outline.** Lifecycle model → control matrix → gaps → target operating model.

### RACI (lifecycle control ownership)

| Stage | AI Gov Office | Model Owner | Risk/Validation | Business |
|-------|:---:|:---:|:---:|:---:|
| Framing & tiering | **A** | R | C | I |
| Data governance | C | R | C | **A** |
| Validation | C | R | **A** | I |
| Deployment gate | **A** | R | C | C |
| Monitoring | **A** | R | C | I |

### Current → future → roadmap

=== "Current"
    Lifecycle implicit; controls applied at launch if at all; no owner for monitoring.
=== "Future"
    Explicit stage gates; evidence generated in-pipeline; monitoring owned and funded.
=== "Roadmap"
    0–3 mo: define the lifecycle and owners. 3–12 mo: instrument gates in MLOps. 12+ mo: automate evidence capture.

**KPIs.** % of systems with a known lifecycle stage; % with a named monitoring owner; mean time to detect drift. {PRAC}

## Real enterprise & industry examples

!!! example "Drift in a demand-forecasting model"
    A retailer's forecasting model quietly degrades after a market shift. With no monitoring owner, the failure surfaces as lost margin, not as an alert. The control that was missing sits at stage 6, not at launch.

## Best practices

- Make problem framing a governed stage with a recorded risk tier. {PRAC}
- Generate evidence as a by-product of each stage, not as pre-audit paperwork. {OPN}
- Treat "buy vs build" as a lifecycle decision that changes your regulatory role. {REG}

## Anti-patterns

!!! antipattern "The launch-gate fallacy"
    Concentrating all governance at a single pre-launch review. The decisions that matter were made stages earlier; the gate can only document risk, not reduce it.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Unmonitored drift | High | High | Owned monitoring at stage 6 |
| Undocumented data provenance | High | Med | Data governance at stage 2 |
| Silent scope creep after launch | Med | Med | Change control + re-tiering |

## Implementation steps & checklist

1. Adopt the seven-stage lifecycle as common vocabulary.
2. Assign an owner to every stage — especially monitoring.
3. Attach each existing control to its stage; find the orphans.
4. Instrument gates where delivery already has tooling (CI/CD, MLOps).

## Exercises

1. Map one of your systems onto the seven stages and mark which stages have no evidence.

## Interview questions

- Why is late-stage governance described as remediation rather than control? {OPN}
- Which lifecycle stage most often lacks an owner, and why does it matter?

## Executive talking points

- Governance is a lifecycle property; deferring a control multiplies its cost.
- Monitoring is the most under-owned stage and the one where failures actually land.

## Official references

See the References page: NIST AI RMF and ISO/IEC 42001 both organise their controls around lifecycle stages.

## Cross-links

- Next: [[chap:01-02-taxonomy-of-ai|A working taxonomy of AI for governance]]
- [[chap:03-01-operating-models|Operating models]] place owners against these stages.
- [[chap:04-01-eu-ai-act-risk-classification|The EU AI Act]] obligations map onto stages 2–6.

## Key takeaways

!!! takeaway "What to remember"
    - The lifecycle has seven stages and is a loop: monitoring feeds reframing.
    - Controls attach to stages; the launch gate is the weakest place to govern.
    - Every later framework in this handbook maps onto these stages.
