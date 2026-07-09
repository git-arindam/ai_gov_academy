---
title: "Template: Fundamental Rights Impact Assessment (FRIA)"
slug: "12-02-fria-template"
part: 12
summary: "A ready-to-use Fundamental Rights Impact Assessment template that satisfies Article 27 of the EU AI Act — the six mandatory content elements, the notification step, and how to reuse a GDPR DPIA — with a worked example."
reading_minutes: 14
updated: "2026-07-08"
status: published
volatility: medium
quiz: "12-02"
objectives:
  - "State who must complete a FRIA and when, under Article 27"
  - "Complete each of the six mandatory FRIA content elements"
  - "Reuse a GDPR DPIA and notify the market surveillance authority correctly"
---

## Learning objectives

- State precisely who must complete a [[fria|Fundamental Rights Impact Assessment]] and at what point, under Article 27 of the EU AI Act.
- Complete each of the six mandatory content elements the Article requires.
- Reuse an existing GDPR [[dpia|DPIA]] where it overlaps, and notify the market surveillance authority correctly.

## Executive summary

The [[fria|Fundamental Rights Impact Assessment]] is the deployer-side companion to the provider-side conformity work: before certain [[high-risk-ai-system|high-risk systems]] are put into use, the organisation deploying them must assess the impact their use may have on people's fundamental rights. {REG} It is a distinct obligation from the [[dpia|DPIA]] — a DPIA is about *data*; a FRIA is about *people and rights* — though the two can be run together where they overlap.

Article 27 is specific about **who** must do it: deployers that are bodies governed by public law, deployers that are private entities providing public services, and **all** deployers of two named [[annex-iii|Annex III]] categories — credit scoring (point 5(b)) and life/health insurance risk assessment and pricing (point 5(c)). {REG} High-risk systems used in Annex III's critical-infrastructure category (point 2) are excluded. The assessment is tied to the **first use** of the system, must be updated if things change, and its results are notified to the market surveillance authority using a template the AI Office provides. {REG}

This chapter turns Article 27 into a fillable instrument: the six mandatory content elements as numbered sections, plus the procedural steps (reuse of a DPIA, notification, update triggers). Complete the six sections honestly and you have both a compliance artifact and — more valuably — a real check on whether the system should be deployed as designed.

## Business perspective

For a deploying organisation the FRIA is the moment the abstract question "is this system fair and safe for the people it affects?" becomes a documented, signed answer that a regulator can demand. Skipping it on a covered system is a direct breach; doing it as a box-tick misses its real value, which is surfacing a rights harm while the deployment can still be changed. For public bodies especially, the FRIA is also a public-trust instrument: it is the evidence that an automated decision affecting citizens was examined for discrimination and given a human-oversight and redress path before going live. {OPN}

## Technical perspective

```mermaid
flowchart TD
  A[Deployer plans to use a high-risk system] --> B{Covered by Art 27?}
  B -- "Public body / public-service provider,<br/>or Annex III 5b credit / 5c insurance" --> C[FRIA required before first use]
  B -- "Other deployer / Annex III pt 2 infra" --> Z[FRIA not required under Art 27<br/>other duties may still apply]
  C --> D{GDPR DPIA already done?}
  D -- yes --> E[Reuse & complement it;<br/>add the rights-specific elements]
  D -- no --> F[Complete all six elements fresh]
  E --> G[Six mandatory elements]
  F --> G
  G --> H[Notify market surveillance authority<br/>AI Office template]
  H --> I[Update when use, persons, or risks change]
```

### The FRIA template — six mandatory elements (Article 27)

Complete every section. Sections 1–6 are the content the Article requires; the procedural block that follows is how it is filed and maintained.

| # | Element | What to record |
|---|---------|----------------|
| 1 | **Processes of use** | A description of the deployer's processes in which the high-risk system will be used, consistent with its intended purpose. |
| 2 | **Period and frequency** | The period of time over which, and the frequency with which, the system is intended to be used. |
| 3 | **Persons affected** | The categories of natural persons and groups likely to be affected in the specific context of use. |
| 4 | **Specific risks of harm** | The specific risks of harm likely to impact those categories — informed by the information the [[provider|provider]] supplies under the instructions for use. |
| 5 | **Human-oversight measures** | The [[human-oversight|human-oversight]] measures to be implemented, per the instructions for use — who can review, intervene, and override. |
| 6 | **Measures if risks materialise** | The measures to be taken if the identified risks materialise, including internal governance arrangements and complaint / redress mechanisms. |

!!! note "Procedural block — filing and upkeep"
    - **Timing.** The assessment applies to the **first use** of the high-risk system. {REG}
    - **Reuse.** In similar cases the deployer may rely on a previously conducted FRIA, or on a FRIA carried out by the provider. {REG}
    - **DPIA overlap.** Where an element is already met by a GDPR DPIA (Article 35 GDPR), the FRIA **complements** that DPIA rather than duplicating it. {REG}
    - **Notification.** Notify the market surveillance authority of the results, submitting the filled-out AI Office template. {REG}
    - **Update.** If any element changes or is no longer up to date during use, update the FRIA. {REG}

### Worked example (abbreviated) — a public-body benefits-eligibility system

=== "1. Processes of use"
    Used within the benefits agency's eligibility workflow to score applications for fast-track vs. manual review; output is advisory to a caseworker, not an automatic decision.
=== "3. Persons affected"
    Benefit applicants, disproportionately lower-income households; potential differential impact by disability status and migration background.
=== "4. Specific risks of harm"
    Wrongful deprioritisation delaying essential support; proxy discrimination via postcode; opacity leaving applicants unable to contest.
=== "5–6. Oversight & redress"
    Caseworker reviews every non-approval; applicants told an AI tool was used and given a route to human reconsideration; subgroup outcome monitoring with a defined threshold that triggers suspension.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Are we a public body, a public-service provider, or a deployer of Annex III credit/insurance systems? Which deployed high-risk systems are therefore in scope? Do DPIAs already exist we can complement? Who signs the FRIA, and who notifies the authority?

    **Workshop.** Complete a FRIA live for one covered system using the six-element template; identify where the DPIA already answers an element and where a genuine rights gap exists.

    **Deliverables.** The FRIA template tailored to the organisation; a register of Article 27-covered systems; a DPIA↔FRIA overlap map; a notification and update-trigger procedure.

    **PowerPoint outline.** FRIA vs. DPIA → who is covered → the six elements → reuse and notification → a worked FRIA → embedding it in deployment sign-off.

### RACI

| Activity | AI Gov Office | Deployer Business Owner | DPO / Privacy | Legal | Affected-Group / DEI input |
|----------|:---:|:---:|:---:|:---:|:---:|
| Determine Article 27 coverage | **A** | C | C | R | I |
| Complete the six elements | R | **A** | C | C | C |
| Complement with DPIA | C | C | **A** | C | I |
| Notify market surveillance authority | R | C | C | **A** | I |
| Update on change | **A** | R | C | I | I |

### Current → future → roadmap

=== "Current state"
    High-risk systems deployed with a DPIA at most; no rights-specific assessment; no notification; no update trigger.
=== "Future state"
    Every Article 27-covered system has a completed FRIA before first use, complementing its DPIA, notified to the authority, and refreshed on change.
=== "Roadmap"
    **0-3 mo:** identify covered systems; adopt the template. **3-9 mo:** complete FRIAs for live covered systems; wire notification. **9+ mo:** integrate FRIA sign-off into the deployment gate and set update triggers.

**KPIs.** % Article 27-covered systems with a completed FRIA before first use; FRIAs complementing an existing DPIA (reuse rate); notifications filed; FRIAs updated on material change.

## Real enterprise & industry examples

!!! example "FRIA that changed the design"
    Completing element 4 for a public housing-allocation model surfaced a postcode proxy for ethnicity. The rights harm was fixed — feature removed, subgroup monitoring added — before first use, which is exactly when a FRIA is meant to bite. {REG}

!!! example "Reusing the DPIA"
    A credit-scoring deployer found its GDPR DPIA already covered data and some risk elements; the FRIA complemented it with the rights-specific persons-affected and redress sections rather than starting over. {REG}

## Best practices

- Determine coverage precisely — Article 27 names *who*, and it is narrower than "all high-risk." {REG}
- Do it before first use, where it can still change the deployment.
- Complement the DPIA; do not duplicate it.
- Make element 6 real — a named redress route, not a sentence.
- Wire FRIA completion into the deployment go/no-go gate.

## Anti-patterns

!!! antipattern "FRIA = DPIA rebadged"
    Submitting a data-protection assessment with a new title. A FRIA must address rights, affected groups, oversight, and redress — not just data.

!!! antipattern "FRIA after go-live"
    Completing it once the system is already deciding on people, when its findings can no longer change the design. The Article ties it to first use for exactly this reason. {REG}

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Covered system deployed without a FRIA | Med | High | Coverage register + deployment-gate check |
| FRIA is a rebadged DPIA | High | Med | Six-element template; rights-specific sign-off |
| Findings ignored (no redress) | Med | High | Mandatory element 6 with named redress route |
| FRIA goes stale | Med | Med | Defined update triggers on change of use/persons/risk |

## Implementation steps & checklist

1. Register which deployed high-risk systems are Article 27-covered.
2. Adopt the six-element template; map existing DPIAs to it.
3. Complete each element before first use; make oversight and redress concrete.
4. Notify the market surveillance authority with the AI Office template.
5. Wire FRIA sign-off into the deployment gate; set update triggers.

## Exercises

1. For one covered system, complete elements 3 and 4 (persons affected; specific risks of harm).
2. Draft element 6 — the redress mechanism — as something an affected person could actually use.

## Interview questions

- Who is required to complete a FRIA under Article 27, and when? {REG}
- How does a FRIA differ from a DPIA, and how can the two be run together?
- Why does the Article tie the FRIA to first use rather than to any point in operation? {OPN}

## Executive talking points

- The FRIA is a deployer duty about people and rights — distinct from, but combinable with, the DPIA.
- It is required before first use for public bodies, public-service providers, and credit/insurance deployers.
- Its value is catching a rights harm while the deployment can still change; wire it into the go/no-go gate.

## Official references

See the [References](../references.html) page: the EU AI Act (`eu-ai-act-2024`, Article 27) is the source of every mandatory element and the notification duty.

## Cross-links

- Companion template: [[chap:12-01-use-case-intake-template|AI use-case intake and risk triage]] (which flags high-risk systems in the first place).
- Framework: [[chap:04-01-eu-ai-act-risk-classification|the EU AI Act risk-classification framework]].
- Where FRIAs bite: [[chap:11-02-insurance|insurance]] (Annex III 5c) and [[chap:13-01-credit-scoring-case|credit scoring]] (Annex III 5b).

## Key takeaways

!!! takeaway "What to remember"
    - The FRIA is a **deployer** duty under **Article 27**, about **fundamental rights**, required **before first use**. {REG}
    - It is required of **public bodies, public-service providers, and credit/insurance deployers** — not every high-risk deployer. {REG}
    - Complete **six elements**, **complement the DPIA**, **notify** the authority, and **update on change**. {REG}
