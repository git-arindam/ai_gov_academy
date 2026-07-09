---
title: "AI Governance Operating Models"
slug: "03-01-operating-models"
part: 3
summary: "How to structure an enterprise AI governance function — centralised, federated, or hub-and-spoke — and how to choose based on regulatory exposure, AI maturity, and organisational shape."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: low
quiz: "03-01"
objectives:
  - "Compare centralised, federated, and hub-and-spoke AI governance models"
  - "Choose an operating model from exposure, maturity, and org shape"
  - "Place AI governance against the three lines of defence"
---

## Learning objectives

- Compare the three canonical [[ai-governance|AI governance]] operating models and their trade-offs.
- Choose a model from regulatory exposure, AI maturity, and organisational structure.
- Position AI governance within the [[three-lines-of-defence|three lines of defence]].

## Executive summary

An AI governance operating model answers three questions: who decides whether an AI use case proceeds, who holds the standards, and where the work is done. {PRAC} Three shapes recur. **Centralised** concentrates decisions in one body — strong control, a bottleneck at scale. **Federated** pushes decisions to business units under common standards — scales well, drifts easily. **Hub-and-spoke** keeps standards and hard decisions central while embedding governance partners in the business — the pragmatic default for large regulated enterprises. {OPN}

The choice is not fashion; it follows exposure and maturity. High regulatory exposure (an [[chap:04-01-eu-ai-act-risk-classification|EU AI Act]] high-risk portfolio, [[significant-data-fiduciary|SDF]] status in India) pulls toward central control; high AI maturity and volume pull toward federation. Most enterprises land on hub-and-spoke and tune the dial. This chapter also fixes where AI governance sits relative to model owners, oversight functions, and audit — the source of the RACI used across the handbook.

## Business perspective

The operating model is where "we need AI governance" becomes an org chart and a budget line. The costly failure mode is a governance body with responsibility but no decision right — it reviews, advises, and gets overruled by delivery pressure. The board's job is to grant the function a real gate: the authority to say no, exercised through a defined path, with escalation. {OPN}

## Technical perspective

```mermaid
flowchart TD
  subgraph Centralised
    C1[Central AI Governance Board decides all] --> C2[Business units execute]
  end
  subgraph Federated
    F1[Common standards] --> F2[BU governance decides locally]
  end
  subgraph HubSpoke[Hub-and-spoke]
    H1[Central hub: standards + high-risk decisions] --> H2[Embedded partners in BUs]
    H2 --> H1
  end
```

| Model | Control | Scalability | Best when |
|-------|:---:|:---:|-----------|
| Centralised | High | Low | Small AI portfolio; very high exposure |
| Federated | Low | High | High maturity; many autonomous BUs |
| Hub-and-spoke | Med–High | Med–High | Large regulated enterprise (default) |

### AI governance against the three lines of defence

| Line | Role in AI governance |
|------|-----------------------|
| First | Model owners: own the risk, run controls, produce evidence |
| Second | AI governance office + risk/compliance: set standards, run the gate, oversee |
| Third | Internal audit: independent assurance the above works |

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery.** Where do AI go/no-go decisions happen today? Who can say no, and does it stick? How many BUs, how much autonomy?
    **Workshop.** Score exposure and maturity; place the client on the model spectrum; design the gate and escalation.
    **Deliverables.** Operating-model recommendation; governance-body charter; RACI; escalation path.
    **PPT outline.** Three models → exposure/maturity read → recommended model → charter + RACI → roadmap.

### RACI (use-case approval)

| Activity | AI Gov Board (hub) | Embedded partner | Model owner | Audit |
|----------|:---:|:---:|:---:|:---:|
| Set standards | **A** | C | I | I |
| Tier & triage use case | C | **A** | R | I |
| High-risk go/no-go | **A** | R | C | I |
| Independent assurance | I | I | I | **A** |

### Current → future → roadmap

=== "Current"
    Ad hoc decisions; advisory body with no gate; drift across BUs.
=== "Future"
    Hub-and-spoke with a real gate; embedded partners; audit assurance.
=== "Roadmap"
    0–3 mo: charter the body and the gate. 3–12 mo: embed partners; stand up escalation. 12+ mo: audit review; tune central/federated dial.

**KPIs.** % of high-risk use cases passing through the gate; number of overrides of a "no"; time-to-decision. {PRAC}

## Real enterprise & industry examples

!!! example "The advisory board that could not say no"
    A firm's AI council reviewed use cases but had no authority; business sponsors shipped regardless. Renaming it a "board" changed nothing until it was granted a decision right and an escalation path.

## Best practices

- Give the function a real gate and a clean escalation path. {OPN}
- Default to hub-and-spoke; tune toward central under high exposure. {OPN}
- Anchor roles in the three lines of defence so accountability is unambiguous. {PRAC}

## Anti-patterns

!!! antipattern "Responsibility without authority"
    A governance body accountable for AI risk but unable to stop a deployment. It absorbs blame without reducing risk.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Governance overruled by delivery | High | High | Formal gate + escalation to a named executive |
| Standards drift across BUs | Med | Med | Central standards + embedded partners |

## Implementation steps & checklist

1. Score regulatory exposure and AI maturity.
2. Choose a model; default to hub-and-spoke.
3. Charter the body with a decision right and escalation.
4. Map roles to the three lines of defence.

## Exercises

1. Place your organisation on the exposure × maturity plane and justify a model.

## Interview questions

- Why does hub-and-spoke dominate in large regulated enterprises? {OPN}
- What distinguishes a governance gate from a governance review?

## Executive talking points

- The operating model must grant a real decision right, not just advisory standing.
- Exposure and maturity — not fashion — select the model.

## Official references

See the References page; the three-lines model is drawn from established risk-governance practice.

## Cross-links

- Previous: [[chap:02-01-responsible-ai-principles|Responsible AI principles]]
- Next: [[chap:03-02-roles-raci|Roles, accountability and the AI governance RACI]]
- [[chap:09-01-current-state-assessment|Current-state assessment]] tells you where you are today.

## Key takeaways

!!! takeaway "What to remember"
    - Three models: centralised, federated, hub-and-spoke; the last is the default.
    - Exposure and maturity choose the model.
    - Governance without a decision right is theatre.
