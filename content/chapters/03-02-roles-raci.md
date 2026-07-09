---
title: "Roles, Accountability and the AI Governance RACI"
slug: "03-02-roles-raci"
part: 3
summary: "The named roles an AI governance function needs, what each is accountable for, and a master RACI spanning the AI lifecycle that downstream chapters specialise."
reading_minutes: 11
updated: "2026-07-08"
status: published
volatility: low
quiz: "03-02"
objectives:
  - "Name the core AI governance roles and their accountabilities"
  - "Read and adapt a lifecycle-spanning RACI"
  - "Diagnose the accountability gaps that cause governance to fail"
---

## Learning objectives

- Name the core roles — model owner, AI governance office, validator, DPO, CAIO, audit — and what each owns.
- Read and adapt the master [[ai-governance|AI governance]] RACI.
- Diagnose the two accountability gaps that most often sink a programme.

## Executive summary

Operating models fail at the seam between roles. Two gaps recur: no single **accountable** owner per AI system, and an approval step with a **responsible** party but no **accountable** one. {OPN} This chapter names the roles a function needs and gives a master RACI across the lifecycle that later chapters specialise for the EU AI Act, DPDP, and credit-scoring.

The organising rule is one accountable party per activity — never zero, never two. {PRAC} Where regulation names a role (the [[provider]]/[[deployer]] under the EU AI Act, the [[data-fiduciary]] and DPO under DPDP), the internal role must map cleanly onto it so external accountability has an internal home. {REG}

## Business perspective

Boards increasingly ask "who is accountable if this AI system causes harm?" A governance function that cannot answer with a name per system is not yet a function. The RACI is the artifact that produces that name — and makes clear the accountable owner is a business role, not the governance office, which is accountable for the *standard*, not the *system*. {OPN}

## Technical perspective — the roles

| Role | Accountable for |
|------|-----------------|
| Model / product owner | The specific AI system: its risk, controls, evidence (first line) |
| AI governance office | Standards, the intake gate, portfolio oversight (second line) |
| Independent validator | Challenge and validation of high-risk models ([[model-risk-management\|MRM]]) |
| Data Protection Officer | DPDP/GDPR duties; DPIA sign-off (regulatory role) {REG} |
| CAIO / CDO | The function's mandate, budget, and escalation endpoint |
| Internal audit | Independent assurance (third line) |

```mermaid
flowchart LR
  BO[Business / model owner<br/>1st line] --> GO[AI Governance Office<br/>2nd line]
  GO --> IA[Internal Audit<br/>3rd line]
  DPO[DPO / Legal] -.consulted.-> GO
  CAIO[CAIO / CDO] -.escalation.-> GO
```

## Master RACI (specialised by later chapters)

| Activity | Model owner | AI Gov Office | Validator | DPO | Audit | Sponsor |
|----------|:---:|:---:|:---:|:---:|:---:|:---:|
| Use-case intake & tiering | R | **A** | I | C | I | I |
| Provider/deployer determination | R | C | I | C | I | I |
| Data governance & DPIA | R | C | I | **A** | I | I |
| Validation | R | C | **A** | I | I | I |
| Deployment go/no-go | R | **A** | C | C | I | C |
| Monitoring | **R/A** | C | I | I | I | I |
| Independent assurance | I | I | I | I | **A** | I |

*(A = Accountable — exactly one per row; R = Responsible; C = Consulted; I = Informed.)*

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery.** For your top systems, can you name one accountable owner? Which approval steps have no accountable party?
    **Workshop.** Walk the master RACI against real systems; find rows with zero or two A's.
    **Deliverables.** A tailored RACI; an ownership register; a gap list.
    **PPT outline.** Roles → master RACI → accountability gaps found → remediation.

### Current → future → roadmap

=== "Current"
    Shared or missing ownership; approval steps with no accountable party.
=== "Future"
    One accountable owner per system and per activity; roles mapped to regulation.
=== "Roadmap"
    0–3 mo: build the ownership register. 3–12 mo: adopt the RACI; close double/zero-A rows. 12+ mo: integrate into workflow tooling.

**KPIs.** % of systems with a named accountable owner; number of activities with zero or multiple accountable parties (target zero). {PRAC}

## Real enterprise & industry examples

!!! example "The orphaned model"
    An incident review finds a live model no one owns — the data scientist left, the business assumed IT owned it, IT assumed the business did. The RACI would have forced a name at intake.

## Best practices

- Exactly one accountable party per activity. {PRAC}
- Map internal roles onto the regulatory roles they answer for. {REG}
- Keep the governance office accountable for standards, not for owning systems. {OPN}

## Anti-patterns

!!! antipattern "Everyone is responsible"
    A RACI with several A's per row, or none. Shared accountability is no accountability.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Orphaned production model | Med | High | Accountable owner recorded at intake |
| Regulatory role with no internal home | Med | High | Role-to-regulation mapping |

## Implementation steps & checklist

1. Adopt the master RACI.
2. Assign one accountable owner per system.
3. Map each internal role to its regulatory counterpart.

## Exercises

1. Audit your own approval flow for rows with zero or multiple accountable parties.

## Interview questions

- Why must exactly one party be accountable per activity? {OPN}
- How do you map the EU AI Act provider role onto an internal owner?

## Executive talking points

- Every AI system needs one named accountable owner — a business role.
- The governance office owns the standard, not the systems.

## Official references

See the References page; the RACI convention and three-lines model are standard risk-governance practice.

## Cross-links

- Previous: [[chap:03-01-operating-models|Operating models]]
- Next: [[chap:04-02-nist-ai-rmf|NIST AI RMF]]
- Specialised in [[chap:04-01-eu-ai-act-risk-classification|the EU AI Act chapter]] and [[chap:13-01-credit-scoring-case|the credit-scoring case]].

## Key takeaways

!!! takeaway "What to remember"
    - Governance fails at role seams; name one accountable owner per activity.
    - Map internal roles onto regulatory roles.
    - The master RACI is specialised, not replaced, by later chapters.
