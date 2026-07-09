---
title: "Template: AI Use-Case Intake and Risk Triage"
slug: "12-01-use-case-intake-template"
part: 12
summary: "A ready-to-use intake questionnaire and scoring rubric that classifies any proposed AI use case into a governance tier at the front door, routing it to the right controls before build begins."
reading_minutes: 14
updated: "2026-07-08"
status: published
volatility: medium
quiz: "12-01"
objectives:
  - "Run a proposed AI use case through a standard intake questionnaire"
  - "Score and tier a use case so governance effort is proportionate to risk"
  - "Route each tier to the correct controls, approvers, and evidence"
  - "Adapt the instrument to your own regulatory footprint without losing comparability"
---

## Learning objectives

By the end of this chapter you will be able to:

- Administer a standard intake questionnaire that captures everything needed to classify an AI use case.
- Convert intake answers into a defensible governance tier using an explicit rubric rather than opinion.
- Route each tier to the right controls, approvers, and evidence so effort is proportionate to risk.
- Adapt the instrument to your own regulatory footprint while keeping results comparable across the portfolio.

## Executive summary

Most AI governance failures are not decisions made badly — they are decisions never routed to anyone. A use case is built, then discovered. The intake gate exists to make discovery impossible to skip: nothing gets budget, data, or a production endpoint until it has passed through a single front door that classifies it and attaches the right controls. {PRAC}

This chapter provides that front door as a reusable instrument: an **intake questionnaire** (what we need to know), a **triage rubric** (how answers become a tier), and a **routing table** (what each tier requires). It operationalises the [[risk-tiering]] principle introduced with the [[chap:04-01-eu-ai-act-risk-classification|EU AI Act]] and feeds the [[ai-inventory]] that the [[chap:09-01-current-state-assessment|current-state assessment]] relies on.

The instrument is deliberately regulation-aware but not regulation-specific: it screens for EU AI Act prohibited practices and high-risk use cases, for [[data-fiduciary|DPDP]] triggers, and for the LLM- and agent-specific risks covered later in the handbook, then rolls them into one tier. An enterprise adopts it once and every proposed system speaks the same language. {OPN}

## Business perspective

For a CDO or Chief AI Officer the intake gate is the cheapest control in the entire programme and the one with the highest leverage. It converts governance from a late-stage blocker — the thing that says no the week before launch — into an early-stage router that most use cases pass through in minutes. Low-risk automation is waved through; the small number of genuinely high-risk systems are surfaced while they are still cheap to shape. {OPN}

The business case is avoided rework and avoided exposure. A system discovered at audit that should have been tiered high-risk is a remediation project; the same system caught at intake is a design constraint. The gate also produces the portfolio view executives are invariably asked for — how many AI systems do we run, how many are high-risk, how many touch personal data — as a by-product rather than a special exercise.

!!! note "Make the gate mandatory, not advisory"
    An intake process that teams can route around is theatre. The gate has teeth only when it owns something teams need: access to production data, a deployment endpoint, or budget release. Wire the gate to one of those and completion becomes automatic. {PRAC}

## Technical perspective

The instrument is a pipeline: intake answers feed a rubric, the rubric emits a tier, the tier routes to controls. Keep the scoring deterministic so two reviewers reach the same tier from the same answers.

```mermaid
flowchart TD
  A[New AI use case] --> B[Intake questionnaire]
  B --> C{Any prohibited-practice<br/>or unacceptable-use flag?}
  C -- Yes --> X[BLOCK: escalate to Legal + Ethics]
  C -- No --> D[Score across 6 risk dimensions]
  D --> E{Highest dimension<br/>score?}
  E -- Any 'high' --> T3[Tier 3 - High]
  E -- Max 'medium' --> T2[Tier 2 - Limited]
  E -- All 'low' --> T1[Tier 1 - Minimal]
  T3 --> R[Route to controls + approvers by tier]
  T2 --> R
  T1 --> R
  R --> I[Record in AI inventory]
```

### Part A — Intake questionnaire

Every proposed use case answers the same questions. Store the answers; they are the audit trail for the classification.

| # | Question | Why it matters |
|---|----------|----------------|
| 1 | What decision or output does the system produce, and who or what acts on it? | Establishes use context — risk lives in use, not technology |
| 2 | Are we the [[provider\|provider]], the [[deployer\|deployer]], or both? | Determines which obligations attach |
| 3 | Does the output affect a person's access to employment, credit, education, essential services, or legal standing? | Screens for [[annex-iii\|Annex III]] high-risk use cases |
| 4 | Does it process personal data? Whose, and how sensitive? | Triggers [[data-fiduciary\|DPDP]] and privacy obligations |
| 5 | Does it use an LLM or [[foundation-model\|foundation model]]? Is it retrieval-augmented or [[ai-agent\|agentic]]? | Routes to LLM / agent risk surfaces |
| 6 | What is the degree of autonomy — does a human approve each action, or does the system act unattended? | Sets the [[autonomy-gating\|autonomy]] control level |
| 7 | What is the blast radius if it is wrong — reversible, costly, or harmful? | Drives the impact dimension of the score |
| 8 | What market(s) does it operate in? | Determines jurisdictional reach (EU, India, both) |

### Part B — Triage rubric

Score six dimensions low / medium / high. The overall tier is the **highest single dimension** — risk does not average out.

| Dimension | Low (1) | Medium (2) | High (3) |
|-----------|---------|------------|----------|
| Impact on individuals | No material effect | Indirect / advisory | Determines access to a right or essential service |
| Personal data | None | Non-sensitive, consented | Sensitive, children's, or large-scale |
| Autonomy | Human approves each action | Human on the loop | Acts unattended |
| Explainability need | Not required | Helpful | Legally/contractually required |
| Reversibility | Fully reversible | Costly to reverse | Irreversible harm possible |
| Regulatory trigger | None | Transparency only | Prohibited-screen or high-risk use case |

!!! control "The prohibited screen runs first and overrides the score"
    If question 3 or dimension 6 flags an EU AI Act Article 5 prohibited practice — social scoring, untargeted biometric scraping, most real-time public biometric identification — the use case is **blocked** regardless of any other answer, and escalated to Legal and the ethics function. {REG} No score can rescue a prohibited use.

### Part C — Routing table

| Tier | Meaning | Required controls | Approver | Evidence retained |
|------|---------|-------------------|----------|-------------------|
| **Tier 1 — Minimal** | No specific regulatory duty | Register in [[ai-inventory\|inventory]]; standard change management | Product owner | Intake record |
| **Tier 2 — Limited** | Transparency / disclosure duties | Tier 1 + user-facing AI disclosure; basic monitoring | AI Governance Office | Intake + disclosure design |
| **Tier 3 — High** | High-risk obligations apply | Tier 2 + [[dpia\|DPIA]], [[ai-fairness-assessment\|fairness assessment]], [[human-oversight\|human oversight]] design, [[model-card\|model card]], [[conformity-assessment\|conformity assessment]], post-market monitoring | Governance body (go/no-go) | Full technical file |

## Consulting perspective

The instrument is also a deliverable. Clients rarely have an intake gate; standing one up is often the single highest-value artifact of an early engagement because it changes the operating model rather than producing another slide.

!!! consultant "What a Big 4 team does with the intake template"
    **Discovery questions.** Who currently approves an AI project? What must a team obtain before production — data access, an endpoint, budget sign-off? Where could the gate attach so it cannot be skipped? What is the appetite for blocking versus routing?

    **Workshop agenda.** (1) Calibrate the rubric on 10 real use cases; (2) agree tier definitions and approvers; (3) decide the enforcement hook; (4) assign ownership of the gate; (5) integration points (ticketing, MLOps).

    **Deliverables.** The tailored intake form; the scoring rubric; the routing/RACI; a one-page "how to submit a use case" guide; the inventory schema the gate populates.

    **PowerPoint outline.** The discovery problem (systems found, not governed) → the gate concept → tier definitions → routing → enforcement hook → rollout plan.

### RACI

| Activity | AI Governance Office | Product Owner | Legal & Privacy | Risk | Governance Body |
|----------|:---:|:---:|:---:|:---:|:---:|
| Submit intake | C | **R** | I | I | I |
| Score & tier | **A** | C | C | C | I |
| Prohibited screen | R | I | **A** | C | I |
| Tier-3 go/no-go | R | C | C | C | **A** |
| Maintain the instrument | **A** | I | C | C | I |

### Current → future → roadmap

=== "Current state"
    AI projects approved ad hoc by whoever holds the budget; no common risk language; systems discovered after launch; no portfolio view.

=== "Future state"
    Every AI use case enters through one gate; a deterministic rubric produces a tier; controls and approvers are routed automatically; the inventory is always current.

=== "Roadmap"
    **0–1 month:** adopt the form and rubric; calibrate on real cases.
    **1–3 months:** wire the enforcement hook; train submitters; backfill existing systems.
    **3–6 months:** integrate with ticketing/MLOps; automate inventory population; report portfolio tiers to the board.

**KPIs.** % of live AI systems with an intake record; median time to tier; number of systems reaching production without passing the gate (target: zero); Tier-3 systems with a complete technical file.

## Real enterprise & industry examples

!!! example "The gate wired to data access"
    A financial-services firm made production-data access contingent on a completed intake record. Submission rates went from voluntary and sparse to effectively universal within a quarter, because no team could train a model without it. {PRAC}

!!! example "Rubric calibration surfaces a hidden high-risk system"
    During calibration a marketing "lead-scoring" tool scored high on impact and personal data once the team realised it influenced credit-limit offers — reclassifying it from an unmanaged experiment to a Tier-3 system with oversight duties.

## Best practices

- **Score the highest dimension, never the average.** A system that is low-risk on five axes and high on one is high-risk.
- **Keep the rubric deterministic** so classification is reproducible and auditable.
- **Attach the gate to something teams need** — access, endpoint, or budget.
- **Re-triage on material change**, not just at inception; autonomy and data scope drift.
- **Store the answers**, not just the tier; they justify the classification later.

## Anti-patterns

!!! antipattern "The optional gate"
    Intake exists but is advisory. Teams that are busy skip it, and the systems that most need governance are the ones most likely to route around a form.

!!! antipattern "Averaging the score"
    Rolling six dimensions into a mean lets a single high-risk factor be diluted by benign ones. The whole point of tiering is to catch the outlier dimension.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Systems bypass the gate | High | High | Enforcement hook on data/endpoint/budget |
| Inconsistent tiering between reviewers | Med | Med | Deterministic rubric; calibration set |
| Stale classifications as systems evolve | Med | Med | Mandatory re-triage on material change |
| Gate becomes a bottleneck | Med | Med | Fast-path Tier 1; only Tier 3 needs the full body |

## Implementation steps & checklist

1. Adopt Parts A–C; tailor question wording to your sectors and markets.
2. Calibrate the rubric on 10 real use cases with cross-functional reviewers.
3. Choose and wire the enforcement hook.
4. Assign the AI Governance Office as accountable owner of the instrument.
5. Backfill existing systems through the gate to seed the inventory.
6. Integrate with ticketing and MLOps so intake is part of the delivery flow.

## Exercises

1. Take three of your own AI use cases and run them through Parts A–C. Do two reviewers reach the same tier?
2. Identify where in your delivery process the gate could attach so it cannot be skipped.
3. Draft the "how to submit a use case" one-pager for your organisation.

## Interview questions

- Why is the intake gate described as the highest-leverage control in an AI governance programme? {OPN}
- Why does the rubric take the highest dimension rather than the average?
- How would you make an intake gate genuinely mandatory rather than advisory?

## Executive talking points

- One front door classifies every AI use case before build; effort is proportionate to risk.
- Prohibited uses are blocked outright; high-risk uses are surfaced while still cheap to shape.
- The gate produces the AI portfolio view — count, tiers, personal-data exposure — as a by-product.

## Official references

See the [References](../references.html) page: the EU AI Act (`eu-ai-act-2024`) for the prohibited and high-risk screens, and the DPDP Rules (`dpdp-rules-2025`) for the personal-data triggers this instrument checks.

## Cross-links

- Built on: [[chap:04-01-eu-ai-act-risk-classification|The EU AI Act risk-classification framework]].
- Feeds: [[chap:09-01-current-state-assessment|the current-state assessment]] and the AI inventory.
- Related: [[chap:06-01-agentic-autonomy-gating|autonomy gating]] for the autonomy dimension.

## Key takeaways

!!! takeaway "What to remember"
    - The intake gate makes governance a **router**, not a late-stage blocker.
    - Score six dimensions; the tier is the **highest** one, never the average.
    - A prohibited-practice flag **blocks** regardless of score. {REG}
    - Wire the gate to something teams need, or it becomes optional theatre.
