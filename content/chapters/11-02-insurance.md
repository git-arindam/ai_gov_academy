---
title: "Playbook: Insurance"
slug: "11-02-insurance"
part: 11
summary: "AI governance for insurers, where EU AI Act high-risk pricing/underwriting rules, EIOPA's supervisory expectations layered on Solvency II/IDD/DORA, and India's DPDP and IRDAI expectations converge on the fair treatment of policyholders."
reading_minutes: 14
updated: "2026-07-08"
status: published
volatility: medium
quiz: "11-02"
objectives:
  - "Classify insurance AI use cases against the EU AI Act high-risk boundary"
  - "Reconcile EIOPA expectations, sectoral law, DPDP, and IRDAI into one control set"
  - "Apply fairness and human-oversight controls across the insurance value chain"
---

## Learning objectives

- Classify insurance AI use cases against the EU AI Act high-risk boundary — knowing which fall inside and which EIOPA's opinion covers.
- Reconcile EIOPA's supervisory expectations, sectoral law (Solvency II, IDD, DORA), India's [[data-fiduciary|DPDP]], and IRDAI into one control set.
- Apply fairness and [[human-oversight|human-oversight]] controls across pricing, underwriting, claims, and fraud.

## Executive summary

Insurance is an AI-dense industry — pricing, underwriting, claims management, and fraud detection are all being automated — and it is heavily regulated, which makes it a clean case of the handbook's central thesis: extend existing regulation rather than build a parallel AI regime. Under the EU AI Act, one insurance use case is explicitly [[high-risk-ai-system|high-risk]]: **risk assessment and pricing in life and health insurance** ([[annex-iii|Annex III]]). {REG} Those systems carry the full high-risk obligation set, and — because Annex III point 5(c) is named in Article 27 — their deployers must also perform a Fundamental Rights Impact Assessment (FRIA) before first use. {REG}

For the many insurance AI systems that are *not* high-risk, the EU regime is lighter, but they are not ungoverned: EIOPA's August 2025 Opinion on AI Governance and Risk Management tells national supervisors how to read existing insurance law — Solvency II, the Insurance Distribution Directive, and DORA — in light of AI. {REG} Crucially, EIOPA introduced no new rules and explicitly excluded prohibited and high-risk systems from its scope; it set principle-based, proportionate expectations covering fairness, data governance, record-keeping, transparency, explainability, human oversight, and cyber-resilience. {REG}

In India, insurers processing personal data sit under DPDP (consent-first, SDF fairness duties) with IRDAI as sector supervisor. The convergence point across all of it is the one insurers already answer to: **fair treatment of policyholders**. Build the control set around that and the EU, EIOPA, DPDP, and IRDAI expectations are largely satisfied together. {OPN}

## Business perspective

For an insurance executive the AI-governance question is really a familiar conduct question wearing new clothes: does our automated pricing, underwriting, and claims handling treat customers fairly, and can we evidence it to a supervisor? AI sharpens the stakes — more granular pricing can improve insurability for some and price others out, which EIOPA flagged as a consumer-protection concern. {REG} The board risk is twofold: regulatory (EU penalties up to 7% of turnover for high-risk breaches; supervisory action under sectoral law) and reputational (an unfair or opaque model that a regulator or journalist exposes). Governing AI as an extension of existing conduct and model-governance frameworks is both cheaper and more defensible than a bolt-on. {OPN}

## Technical perspective

```mermaid
flowchart TD
  A[Insurance AI use case] --> B{Life/health risk<br/>assessment or pricing?}
  B -- Yes --> H[EU AI Act HIGH-RISK<br/>+ FRIA before first use]
  B -- No --> C{Other value-chain use<br/>underwriting, claims, fraud, marketing}
  C --> E[EIOPA opinion: interpret Solvency II /<br/>IDD / DORA - proportionate governance]
  H --> D[One control set: fairness, data governance,<br/>explainability, human oversight, records, cyber]
  E --> D
  D --> I{India?}
  I -- Yes --> J[DPDP consent + SDF fairness;<br/>IRDAI expectations]
  I -- No --> K[EU + sectoral only]
```

The control set is the same regardless of which regime is binding on a given system; only its intensity varies with risk. Across the value chain:

- **Pricing / underwriting (life & health)** → high-risk: full obligations + FRIA; the sharpest fairness and explainability demands.
- **Claims management** → human oversight on adverse determinations; explainability for disputed decisions.
- **Fraud detection** → false-positive fairness (wrongly flagging legitimate claimants) and human review before adverse action.
- **Marketing / distribution** → transparency and conduct rules under IDD.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Which AI systems touch life/health pricing or underwriting (the high-risk line)? Are FRIAs planned for those? How is fairness evidenced across the value chain? Do existing Solvency II/ORSA/model-governance processes already cover much of this? For India, are we an SDF, and does IRDAI apply?

    **Workshop.** Classify the value-chain AI portfolio against the high-risk boundary; map existing sectoral governance (model governance, ORSA, conduct) to AI-Act and EIOPA expectations; find the gaps (usually fairness evidence and FRIA).

    **Deliverables.** A value-chain AI classification; a mapping of EIOPA/Solvency II/IDD/DORA duties to the control set; a FRIA plan for high-risk systems; a DPDP/IRDAI overlay for India.

    **PowerPoint outline.** Insurance is AI-dense and already regulated → the high-risk line → EIOPA reads existing law → one control set on fair treatment → India overlay → roadmap.

### RACI

| Activity | AI Gov Office | Chief Actuary / Underwriting | Risk & Compliance | Data/Privacy (DPO) | Internal Audit |
|----------|:---:|:---:|:---:|:---:|:---:|
| High-risk classification | **A** | R | C | C | I |
| FRIA (high-risk systems) | R | C | **A** | C | I |
| Fairness evidence across value chain | C | R | **A** | C | I |
| DPDP consent + SDF fairness (India) | C | I | C | **A** | I |
| Assurance | I | I | C | C | **A** |

### Current → future → roadmap

=== "Current state"
    Actuarial models governed traditionally; newer ML pricing/claims/fraud models outside that governance; fairness untested; no FRIA; EIOPA expectations unmapped.
=== "Future state"
    Value-chain portfolio classified; high-risk systems carry FRIAs and full obligations; fairness evidenced everywhere; EIOPA/sectoral duties mapped to one control set; India overlay in place.
=== "Roadmap"
    **0-3 mo:** classify the portfolio; identify high-risk pricing/underwriting systems. **3-9 mo:** FRIAs, fairness evidence, EIOPA mapping. **9+ mo:** integrate into ORSA/model-governance and monitoring.

**KPIs.** % value-chain AI classified; high-risk systems with a completed FRIA; fairness metrics evidenced across pricing/claims/fraud; adverse determinations with human review.

## Real enterprise & industry examples

!!! example "Granular pricing that priced people out"
    A health insurer's ML pricing model improved segmentation but sharply raised premiums for a vulnerable cohort — exactly EIOPA's stated concern. As a high-risk system it required a FRIA and documented fairness controls; the FRIA surfaced the access-to-insurance harm before launch. {REG}

!!! example "Fraud model's false positives"
    A claims-fraud model flagged legitimate claimants from one demographic at an elevated rate. Human review before adverse action plus subgroup false-positive monitoring turned a conduct risk into a managed control.

## Best practices

- Draw the high-risk line first: life/health pricing and underwriting are Annex III; treat them as such (and plan FRIAs). {REG}
- For non-high-risk uses, meet EIOPA's proportionate expectations by extending Solvency II/IDD/DORA governance, not inventing new process. {REG}
- Anchor the whole control set on fair treatment of policyholders — the duty every regime shares.
- Monitor subgroup fairness across pricing, claims, and fraud, not just aggregate accuracy.

## Anti-patterns

!!! antipattern "AI outside actuarial governance"
    Letting ML pricing/claims/fraud models sit outside the model-governance and conduct frameworks that already govern actuarial models.

!!! antipattern "Aggregate-accuracy fairness"
    Judging a pricing or fraud model on overall accuracy while ignoring subgroup outcomes — the exact place unfair treatment hides.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| High-risk pricing model without FRIA/obligations | Med | High | Classify + FRIA + full obligation set |
| Unfair pricing / reduced insurability | Med | High | Subgroup fairness testing; FRIA; human review |
| Fraud false positives harming claimants | Med | Med | Human review before adverse action; subgroup monitoring |
| India personal-data/consent gaps | Med | Med | DPDP consent + SDF fairness; IRDAI alignment |

## Implementation steps & checklist

1. Classify the value-chain AI portfolio against the high-risk boundary.
2. Plan FRIAs for life/health pricing and underwriting systems.
3. Map EIOPA/Solvency II/IDD/DORA expectations to one control set.
4. Evidence subgroup fairness across pricing, claims, and fraud.
5. Add the DPDP/IRDAI overlay for India; integrate into ORSA/model governance.

## Exercises

1. Classify five insurance AI use cases as high-risk or not, and justify each.
2. Draft the fairness evidence you would produce for a life-insurance pricing model.

## Interview questions

- Which insurance AI use case is explicitly high-risk under the EU AI Act, and what extra duty attaches to its deployers? {REG}
- What does EIOPA's opinion do, and what does it deliberately not do?
- How does "fair treatment of policyholders" unify the EU, EIOPA, DPDP, and IRDAI expectations?

## Executive talking points

- Life/health pricing and underwriting are EU AI Act high-risk and need a FRIA; most other insurance AI is governed proportionately via EIOPA's reading of existing law.
- EIOPA added no new rules — it clarified how Solvency II, IDD, and DORA apply to AI.
- Anchor everything on fair treatment of policyholders; one control set serves EU, EIOPA, DPDP, and IRDAI.

## Official references

See the [References](../references.html) page: the EU AI Act (`eu-ai-act-2024`, Annex III and Article 27 FRIA), EIOPA's Opinion on AI governance (`eiopa-ai-opinion-2025`), and the DPDP Rules (`dpdp-rules-2025`).

## Cross-links

- Sector sibling: [[chap:11-01-banking-capital-markets|Banking and capital markets]].
- Frameworks: [[chap:04-01-eu-ai-act-risk-classification|EU AI Act]] and [[chap:04-03-india-dpdp-ai|DPDP]].
- Fairness mechanics: [[chap:13-01-credit-scoring-case|the credit-scoring case study]].

## Key takeaways

!!! takeaway "What to remember"
    - **Life/health pricing and underwriting are EU AI Act high-risk** and trigger a FRIA before first use. {REG}
    - **EIOPA's 2025 Opinion adds no new rules** — it reads Solvency II/IDD/DORA in light of AI for non-high-risk systems. {REG}
    - Anchor the control set on **fair treatment of policyholders**; it unifies EU, EIOPA, DPDP, and IRDAI.
