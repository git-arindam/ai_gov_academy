---
title: "Embedding Governance in MLOps and LLMOps"
slug: "08-02-governance-in-mlops"
part: 8
summary: "How to wire governance controls into the CI/CD and MLOps pipeline as gates and automated evidence capture, so conformity is produced by the pipeline rather than reconstructed before an audit."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: low
quiz: "08-02"
objectives:
  - "Map governance gates onto MLOps/LLMOps pipeline stages"
  - "Automate evidence capture so conformity is a build artifact"
  - "Extend CI/CD checks to models, prompts, and evaluations"
---

## Learning objectives

- Map governance gates onto the stages of an [[mlops|MLOps]]/LLMOps pipeline.
- Automate evidence capture so conformity documentation is a build artifact, not an audit-time scramble.
- Extend CI/CD-style checks to models, prompts, and evaluations — not just code.

## Executive summary

The [[chap:08-01-governance-reference-architecture|reference architecture]] says governance must be enforced by tooling. This chapter is where that becomes concrete: the enforcement point is the delivery pipeline. Just as CI/CD made "does it pass the tests?" a precondition for shipping code, governed MLOps makes "is it tiered, validated, documented, and evaluated?" a precondition for promoting a model or prompt to production.

The core moves are two. First, **gates**: the pipeline blocks promotion unless the governance preconditions for the system's [[risk-tiering|risk tier]] are met — a [[model-card|model card]] exists, validation passed, evaluations cleared thresholds, red-team regression is green. Second, **automated evidence capture**: every pipeline run emits its artifacts — data lineage, eval results, approvals, versions — into an evidence store, so the [[ai-lifecycle|lifecycle]] record assembles itself.

This reframes governance from paperwork to plumbing. It also solves the sustainability problem: manual governance does not scale past a few systems, but a gate in the pipeline governs the hundredth model as cheaply as the first. The prize is that conformity evidence for the EU AI Act, [[iso-42001|ISO 42001]], and [[data-fiduciary|DPDP]] becomes a query over build artifacts.

## Business perspective

Executives already fund CI/CD because it makes releases safe and repeatable. Governed MLOps is the same argument applied to AI risk: it turns governance from a people-dependent bottleneck into an automated precondition that scales. The alternative — a governance office manually reviewing every model — either becomes a delivery bottleneck teams route around, or silently rubber-stamps to keep up. Wiring gates into the pipeline is how governance keeps pace with delivery without becoming its enemy. {OPN}

## Technical perspective

```mermaid
flowchart LR
  C[Commit: code / prompt / model] --> B[Build + register in model registry]
  B --> G1{Gate: tier-appropriate<br/>model card present?}
  G1 -- no --> X1[Block]
  G1 -- yes --> EV[Automated evaluation<br/>+ red-team regression]
  EV --> G2{Gate: thresholds met?}
  G2 -- no --> X2[Block]
  G2 -- yes --> AP{Gate: required approvals<br/>for this tier?}
  AP -- no --> X3[Block / route to approver]
  AP -- yes --> D[Deploy]
  D --> M[Monitor: drift, quality, cost]
  B -.evidence.-> ES[(Evidence store)]
  EV -.evidence.-> ES
  AP -.evidence.-> ES
  M -.evidence.-> ES
```

Practical extensions of a normal pipeline:

- **Version everything, including prompts and eval sets.** A prompt change is a release; treat it like one.
- **Gate by tier.** Tier 1 systems get lightweight checks; high-risk systems require the full precondition set. The gate reads the tier from the registry.
- **Evaluate and red-team in CI.** Quality thresholds and adversarial regression run automatically; failing either blocks promotion.
- **Emit evidence automatically.** Lineage, eval results, approvals, and versions flow to the evidence store as a by-product.
- **Monitor continuously.** [[model-drift|Drift]], quality, and cost monitors emit to the same store and can trigger re-validation.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** How are models and prompts promoted to production today — pipeline or manual? Are model cards and evaluations required to ship, or optional? Are prompts versioned? Is any evidence captured automatically? Can a high-risk model be deployed without an approval?

    **Workshop.** Trace one model from commit to production; mark where a governance gate exists vs. where promotion is manual/uncontrolled; identify the highest-leverage gate to automate first.

    **Deliverables.** A pipeline gate design (per tier); an evidence-capture schema; a prompt-and-eval versioning standard; an integration plan with existing CI/CD and MLOps.

    **PowerPoint outline.** Governance as plumbing → gates by tier → automated evidence → the scaling argument → integration roadmap.

### RACI

| Activity | AI Gov Office | Platform/MLOps Eng | Model Owner | Risk/Validation | Security |
|----------|:---:|:---:|:---:|:---:|:---:|
| Define gates per tier | **A** | R | C | C | C |
| Implement pipeline gates | C | **A** | C | I | R |
| Evaluation & red-team in CI | C | R | R | **A** | C |
| Evidence capture schema | **A** | R | I | C | I |
| Drift/quality monitoring | C | **A** | R | C | I |

### Current → future → roadmap

=== "Current state"
    Code has CI/CD; models and prompts are promoted manually; model cards optional; evidence assembled by hand pre-audit.
=== "Future state"
    Tier-aware gates block non-conformant promotion; evaluation and red-team run in CI; evidence captured automatically; prompts and eval sets versioned.
=== "Roadmap"
    **0-3 mo:** register models; require a model card to promote high-risk systems. **3-9 mo:** evaluation + red-team gates in CI; evidence capture. **9+ mo:** full drift monitoring wired to re-validation triggers.

**KPIs.** % promotions passing through gates; % high-risk models blocked without a model card; eval/red-team coverage in CI; time to produce conformity evidence; prompt-version coverage.

## Real enterprise & industry examples

!!! example "The prompt change that wasn't a release"
    A team edited a production system prompt directly, weakening an injection guardrail. Treating prompts as versioned, gated artifacts — with red-team regression in CI — would have caught it. After the incident, prompt changes went through the pipeline like code.

!!! example "Evidence as a build artifact"
    A firm made its model registry emit lineage, evaluation results, and approvals to an evidence store on every promotion. When an auditor asked for a high-risk model's technical file, it was a query, not a project.

## Best practices

- Treat prompts and eval sets as versioned, gated release artifacts.
- Gate promotion by risk tier, reading the tier from the registry.
- Run evaluation and red-team regression in CI; block on failure.
- Emit evidence automatically; never reconstruct it before an audit.

## Anti-patterns

!!! antipattern "Manual governance at delivery speed"
    A governance office hand-reviewing every model. It either bottlenecks delivery or rubber-stamps to keep up; neither scales.

!!! antipattern "Ungated prompt edits"
    Changing production prompts outside the pipeline, so behavioural changes ship without evaluation or evidence.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Non-conformant model reaches production | High | High | Tier-aware promotion gate |
| Governance can't scale with delivery | High | Med | Automated gates instead of manual review |
| Prompt change ships without evaluation | Med | High | Versioned, gated prompts + CI red-team |
| Audit-time evidence scramble | High | Med | Automated evidence capture into a store |

## Implementation steps & checklist

1. Register models and prompts; version eval sets.
2. Define governance gates per risk tier.
3. Implement the gates in the pipeline (block on failure).
4. Run evaluation and red-team regression in CI.
5. Emit evidence to a store on every run; wire drift monitors to re-validation.

## Exercises

1. Trace one model from commit to production and mark every point that is manually controlled.
2. Specify the promotion gate for a high-risk model: what must be true to ship?

## Interview questions

- Why is the delivery pipeline the natural enforcement point for AI governance? {OPN}
- How should a prompt change be treated, and why?
- How does automated evidence capture change the economics of an audit?

## Executive talking points

- Governed MLOps makes conformity a precondition for shipping, the way CI/CD made tests a precondition.
- It scales: a pipeline gate governs the hundredth model as cheaply as the first.
- Conformity evidence becomes a query over build artifacts, not a pre-audit project.

## Official references

See the [References](../references.html) page: ISO/IEC 42001 (`iso-42001-2023`) and the NIST AI RMF (`nist-ai-rmf-2023`), which the pipeline operationalises.

## Cross-links

- Realises: [[chap:08-01-governance-reference-architecture|the governance reference architecture]].
- Runs: [[chap:07-02-ai-red-teaming|red-team]] regression and evaluation in CI.
- Enforces: [[chap:12-01-use-case-intake-template|intake tiering]] at promotion time.

## Key takeaways

!!! takeaway "What to remember"
    - The delivery **pipeline** is where governance is enforced — gates block non-conformant promotion by tier.
    - Treat **prompts and eval sets as versioned, gated artifacts**; run evaluation and red-team in CI.
    - **Automated evidence capture** turns conformity into a query, and lets governance scale with delivery.
