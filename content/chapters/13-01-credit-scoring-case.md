---
title: "Case Study: Governing an AI Credit-Scoring Model"
slug: "13-01-credit-scoring-case"
part: 13
summary: "A worked capstone that governs one AI credit-scoring model end to end — EU AI Act high-risk classification, banking model-risk management, and India's DPDP fairness duties resolved into a single control set."
reading_minutes: 16
updated: "2026-07-08"
status: published
volatility: medium
quiz: "13-01"
objectives:
  - "Classify a real credit-scoring system and identify every regime that binds it"
  - "Reconcile EU AI Act, banking model-risk, and DPDP duties into one control set"
  - "Design the human-oversight and explainability controls the case actually requires"
  - "Sequence the work into a defensible remediation roadmap"
---

## Learning objectives

By the end of this chapter you will be able to:

- Classify a credit-scoring system under the EU AI Act and enumerate every regime that binds it.
- Reconcile overlapping EU AI Act, banking [[model-risk-management|model-risk]], and [[data-fiduciary|DPDP]] obligations into a single, non-duplicative control set.
- Design the [[human-oversight]] and [[explainability]] controls this specific use case requires.
- Sequence remediation into a roadmap you could defend to a regulator or a board.

## Executive summary

"Fabrikam Bank" (composite) runs an ML model that scores retail loan applicants. The case is deliberately ordinary — creditworthiness assessment is the archetypal regulated AI use case — and that is why it is the capstone: it sits at the intersection of three regimes that most enterprises meet separately and must govern together.

Under the EU AI Act, creditworthiness assessment is an explicit [[annex-iii|Annex III]] use case, so the model is a [[high-risk-ai-system|high-risk AI system]] and the bank, having built it, is the [[provider]]. {REG} Independently, banking supervisors already expect rigorous [[model-risk-management|model-risk management]] — validation, monitoring, documentation — for any model driving credit decisions. {REG} And where the bank serves India, the [[data-fiduciary|DPDP]] regime adds consent, breach, and — for a [[significant-data-fiduciary|Significant Data Fiduciary]] — [[ai-fairness-assessment|algorithmic fairness assessment]] duties. {REG}

The temptation is three parallel compliance projects. The correct answer is one: the evidence that satisfies EU high-risk data-governance and documentation duties is largely the same evidence banking model-risk validation produces and the same evidence a DPDP fairness assessment needs. This chapter builds that single control set and shows where each regime is the binding constraint. {OPN}

## Business perspective

Credit scoring is where AI governance stops being abstract. A misfiring model does not just create regulatory exposure; it denies real people credit, and it does so at scale and invisibly. The board's question is therefore two-sided: are we exposed to €35 million / 7%-of-turnover EU penalties and to supervisory action from the banking regulator, *and* are we confident the model is fair and explainable enough to defend a declined-applicant complaint? {REG}

Treating the three regimes as one programme is also a cost argument. Fabrikam's model-risk function already validates the model annually; extending that validation to capture EU technical-documentation and DPDP fairness evidence is incremental, whereas three separate teams producing three overlapping evidence packs is waste the board can see.

!!! note "Why credit scoring is the recurring worked example"
    It is high-risk under an explicit Annex III heading, it is already model-risk-regulated in banking, and it processes personal data — so it exercises every axis of the dual EU + India spine at once. Master this case and the pattern transfers to insurance underwriting, hiring, and benefits eligibility. {OPN}

## Technical perspective

Work the classification and control mapping as a flow. Establish role and tier first, then let each regime attach its obligations to the shared model lifecycle rather than to a separate process.

```mermaid
flowchart TD
  A[Credit-scoring model] --> B{EU AI Act:<br/>Annex III use case?}
  B -- Yes, creditworthiness --> C[HIGH-RISK · bank is PROVIDER]
  C --> D[Shared control set on the model lifecycle]
  D --> E[Data governance & bias testing]
  D --> F[Technical documentation / model card]
  D --> G[Human oversight on adverse decisions]
  D --> H[Monitoring & drift detection]
  E --> I{Maps to}
  F --> I
  G --> I
  H --> I
  I --> J[EU AI Act high-risk duties]
  I --> K[Banking model-risk management]
  I --> L[DPDP SDF fairness assessment]
```

### One model lifecycle, three regimes mapped

| Shared control | EU AI Act duty | Banking model-risk | India DPDP |
|----------------|----------------|--------------------|------------|
| Documented, representative training data with bias examination | Data governance (Art. 10) {REG} | Data quality in model development {REG} | Basis for [[ai-fairness-assessment\|fairness assessment]] {REG} |
| [[model-card\|Model card]] + technical file | Technical documentation (Art. 11) {REG} | Model documentation standard {REG} | DPIA input for an SDF {REG} |
| [[human-oversight\|Human oversight]] on adverse actions | Human oversight (Art. 14) {REG} | Effective challenge / override {REG} | Meaningful review of automated decisions {PRAC} |
| Ongoing performance & [[model-drift\|drift]] monitoring | Post-market monitoring {REG} | Ongoing monitoring & revalidation {REG} | Continued accuracy of personal data {REG} |
| [[explainability\|Explainability]] of individual decisions | Transparency to deployer/affected person {REG} | Conceptual soundness {REG} | Ability to explain an adverse decision {PRAC} |

The pattern is the point: five controls, one evidence base, three regimes satisfied. The binding constraint differs by control — the EU is strictest on documentation and human oversight, banking supervision on validation rigour, DPDP on the fairness assessment and consent — so you build to the strictest on each row.

### The explainability control, concretely

A declined applicant may ask why. The model must therefore support a per-decision reason that a human adjudicator can stand behind. For a gradient-boosted scorecard this typically means monotonic constraints on intuitive features plus reason-code generation; for opaque models it means a validated post-hoc explainer whose fidelity is itself tested. {PRAC} The [[algorithmic-bias|bias]] testing runs across protected-characteristic proxies with documented thresholds and remediation. {REG}

## Consulting perspective

An engagement here is rarely "build governance from scratch" — the bank already has a model-risk function. The value is integration: extending existing validation to carry AI Act and DPDP evidence, and installing the missing oversight and fairness controls without duplicating the model-risk machinery.

!!! consultant "What a Big 4 team does on the credit-scoring case"
    **Discovery questions.** Is the model in scope for the EU market or EU-located deployers? Are we provider or deployer? Does model-risk validation already produce documentation we can extend? Are we an SDF in India? Can we generate per-decision reason codes today?

    **Workshop agenda.** (1) Confirm tier and role; (2) map existing model-risk artifacts to EU + DPDP duties; (3) identify the true gaps (usually oversight design, fairness assessment, drift monitoring); (4) design the integrated control set; (5) roadmap and ownership.

    **Deliverables.** Classification memo; a three-column obligation-mapping matrix (as above); gap analysis; integrated control design; remediation roadmap; board exposure summary.

    **PowerPoint outline.** The system & its exposure → classification → the one-control-set thesis → gap analysis → integrated design → roadmap & investment.

### RACI

| Activity | AI Governance Office | Model Risk | Data Science | Legal & Privacy | Board Risk Committee |
|----------|:---:|:---:|:---:|:---:|:---:|
| Classify & confirm role | **A** | C | C | C | I |
| Extend validation to EU/DPDP evidence | C | **A** | R | C | I |
| Design human-oversight control | **A** | C | R | C | I |
| Fairness assessment (SDF) | C | R | R | **A** | I |
| Accept residual risk | R | C | I | C | **A** |

### Current → future → roadmap

=== "Current state"
    Model validated annually for model-risk purposes; no EU AI Act technical file; no formal fairness assessment; adverse-decision review inconsistent; drift monitored informally.

=== "Future state"
    One control set on the model lifecycle producing evidence that satisfies all three regimes; documented human oversight on adverse actions; a fairness assessment refreshed on revalidation; monitored drift with thresholds.

=== "Roadmap"
    **0–3 months:** classification memo; map existing artifacts; identify gaps.
    **3–9 months:** build the technical file from validation output; install oversight and reason-code controls; run the first fairness assessment.
    **9–18 months:** automate drift monitoring into MLOps; align the annual validation cycle to also refresh EU + DPDP evidence.

**KPIs.** Time-to-explanation for an adverse decision; fairness-metric results within threshold; % of adverse decisions with recorded human review; drift alerts actioned within SLA; single evidence pack accepted by all three review lenses.

## Real enterprise & industry examples

!!! example "Reason codes as the oversight linchpin"
    Fabrikam's existing scorecard could produce reason codes but they were not surfaced to adjudicators. Wiring them into the decline workflow satisfied EU human-oversight, banking effective-challenge, and DPDP explanation duties with one change — the clearest instance of the one-control-set thesis.

!!! example "Fairness testing changes a feature, not just a report"
    Bias testing revealed a proxy feature correlated with a protected characteristic. Remediation removed the feature and documented the decision — evidence that serves the DPDP fairness assessment and the EU data-governance duty simultaneously. {REG}

## Best practices

- **Establish tier and role before anything else** — everything downstream depends on provider-vs-deployer.
- **Extend the model-risk function; do not duplicate it.** It is your cheapest source of EU and DPDP evidence.
- **Surface reason codes into the human workflow**, not just into a report.
- **Test fairness against thresholds you set in advance**, and remediate the feature, not the metric.
- **Tie EU/DPDP evidence refresh to the existing revalidation cycle** so it is sustainable.

## Anti-patterns

!!! antipattern "Three parallel compliance projects"
    Separate teams producing overlapping evidence for the EU Act, the banking regulator, and DPDP — triple the cost, and inconsistencies between the three packs become audit findings.

!!! antipattern "Oversight that cannot actually override"
    A documented human-oversight policy with no mechanism for an adjudicator to see the reason and reverse the decision. Oversight that cannot change an outcome is not oversight. {REG}

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Model classified as low-risk in error | Low | Severe | Mandatory intake tiering; creditworthiness is expressly Annex III |
| Adverse decisions unexplainable | Med | High | Reason-code generation validated for fidelity |
| Proxy discrimination undetected | Med | Severe | Pre-set fairness thresholds; documented bias testing |
| Silent model drift | High | High | Automated drift monitoring with actioned thresholds |
| Duplicated, inconsistent evidence | High | Med | One control set mapped to three regimes |

## Implementation steps & checklist

1. Confirm the model is high-risk (Annex III creditworthiness) and that the bank is provider.
2. Inventory existing model-risk artifacts and map them to EU and DPDP duties.
3. Identify the real gaps — usually oversight design, fairness assessment, drift monitoring.
4. Build the technical file from validation output; install reason-code oversight.
5. Run the fairness assessment against pre-set thresholds; remediate features as needed.
6. Automate drift monitoring; tie evidence refresh to the annual revalidation cycle.

## EU ↔ India: where each regime binds hardest

| Control | Binding constraint |
|---------|--------------------|
| Technical documentation & human oversight | **EU AI Act** — most prescriptive |
| Validation & ongoing monitoring rigour | **Banking model-risk supervision** |
| Fairness assessment, consent, breach notification | **India DPDP** (for an SDF) |

Build each row to its strictest owner and the other regimes are satisfied by construction.

## Exercises

1. For a scoring model you know, write the classification memo: tier, role, and every regime that binds it.
2. Fill the three-column obligation-mapping matrix for that model and mark the binding constraint per row.
3. Design the adverse-decision workflow that satisfies EU oversight, banking challenge, and DPDP explanation at once.

## Interview questions

- Why is an AI credit-scoring model simultaneously an EU high-risk system, a banking model-risk concern, and a DPDP fairness matter — and how do you avoid governing it three times? {OPN}
- What makes human oversight *real* in an adverse-credit-decision workflow?
- How would you evidence that a scorecard is fair, and to whom would that evidence be shown?

## Executive talking points

- Credit scoring is high-risk under the EU Act, model-risk-regulated in banking, and a DPDP fairness matter — one model, three regimes.
- The right answer is one control set on the model lifecycle, built to the strictest constraint per control.
- The existing model-risk function is the cheapest source of most required evidence; extend it, don't duplicate it.

## Official references

See the [References](../references.html) page: the EU AI Act (`eu-ai-act-2024`), the banking model-risk guidance (`sr-11-7`), the RBI framework for responsible AI in finance (`rbi-frec-ai-2025`), and the DPDP Rules (`dpdp-rules-2025`).

## Cross-links

- Applies: [[chap:04-01-eu-ai-act-risk-classification|the EU AI Act framework]] and [[chap:04-03-india-dpdp-ai|the DPDP overlay]].
- Sector context: [[chap:11-01-banking-capital-markets|the banking and capital-markets playbook]].
- Uses: [[chap:12-01-use-case-intake-template|the intake and triage template]] for the initial classification.

## Key takeaways

!!! takeaway "What to remember"
    - Creditworthiness assessment is expressly **high-risk** under the EU AI Act; the builder is the **provider**. {REG}
    - The same model is also a **banking model-risk** concern and a **DPDP fairness** matter.
    - Build **one control set** on the model lifecycle, to the strictest constraint per control.
    - Real human oversight can **see the reason and reverse the decision** — a policy alone does not qualify. {REG}
