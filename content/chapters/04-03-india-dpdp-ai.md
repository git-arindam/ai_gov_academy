---
title: "India's DPDP Act and the AI Governance Overlay"
slug: "04-03-india-dpdp-ai"
part: 4
summary: "How India's Digital Personal Data Protection Act and its 2025 Rules govern AI in practice — consent-first processing, Significant Data Fiduciary duties, the algorithmic fairness assessment, and the phased rollout to May 2027."
reading_minutes: 16
updated: "2026-07-08"
status: published
volatility: high
quiz: "04-03"
objectives:
  - "State the DPDP rollout phases and what applies when"
  - "Explain how DPDP governs AI despite not being an AI law"
  - "Identify the SDF duties that function as AI governance obligations"
---

## Learning objectives

- State the three DPDP rollout phases and what becomes enforceable at each.
- Explain how a data-protection law with no AI-specific taxonomy nonetheless governs enterprise AI.
- Identify the [[significant-data-fiduciary|Significant Data Fiduciary]] duties — especially the [[ai-fairness-assessment|algorithmic fairness assessment]] — that operate as AI governance obligations.

## Executive summary

India has no horizontal AI law analogous to the EU AI Act. What it has, and what binds enterprises today, is the Digital Personal Data Protection Act, 2023, given operational effect by the DPDP Rules notified on 13 November 2025. {REG} Because virtually every enterprise AI system processes personal data, DPDP is the effective AI regulation for India — it just governs AI through the lens of the [[data-principal|data principal]]'s rights rather than through a risk taxonomy.

The regime is **consent-first**: unlike the GDPR, there is no legitimate-interest basis and no separate category of sensitive data. {REG} It applies a uniform 18-year threshold for children, requires notification of **all** personal-data breaches, and controls cross-border transfer through a negative list. Compliance phases in: the [[data-protection-board|Data Protection Board]] from November 2025, [[consent-manager|consent managers]] from November 2026, and full substantive obligations from **13 May 2027**. {REG}

The AI hook is the [[significant-data-fiduciary|Significant Data Fiduciary]] tier. SDFs must appoint a Data Protection Officer, run [[dpia|DPIAs]] and annual audits, and — most importantly for AI — conduct due diligence including an **algorithmic fairness assessment**. {REG} That single obligation converts DPDP from a privacy law into an AI-accountability law for the largest processors.

## Business perspective

For an India-operating enterprise, DPDP resets the default for AI data. A model trained or run on personal data now needs a lawful, consent-based footing, itemised notice, purpose limitation, and — if the firm is an SDF — documented fairness and impact assessments. {REG} Penalties are severe: up to ₹250 crore for a security-safeguard failure, ₹200 crore for breach-notification or children's-data failures, and ₹50 crore for other breaches, potentially per instance. {REG}

The strategic move for firms already preparing for the EU AI Act is to recognise the overlap and build once. The evidence a DPIA and fairness assessment demand is largely the evidence EU high-risk documentation demands. {OPN}

## Technical perspective

```mermaid
flowchart TD
  A[Enterprise AI system] --> B{Processes personal data<br/>of individuals in India?}
  B -- No --> Z[DPDP not triggered<br/>other duties may apply]
  B -- Yes --> C[Consent-first basis + itemised notice<br/>purpose limitation, retention limits]
  C --> D{Notified as a<br/>Significant Data Fiduciary?}
  D -- No --> E[Core Data Fiduciary duties<br/>security, breach notice, principal rights]
  D -- Yes --> F[SDF duties: DPO, DPIA,<br/>annual audit, algorithmic fairness assessment]
  F --> G[AI governance evidence base]
  E --> G
```

The consent-first design has a concrete engineering consequence: consent state becomes part of the data model. Systems must record what was consented to, for what purpose, and support withdrawal — which then must propagate to downstream models and derived datasets.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Which AI systems process personal data of individuals in India? Are we likely to be designated an SDF? Can we evidence consent, purpose, and retention per dataset? Do we run DPIAs, and do they cover algorithmic fairness? Can we honour withdrawal downstream?

    **Workshop.** Map data flows for two AI systems end to end; test whether consent, purpose limitation, and withdrawal actually hold through training and inference.

    **Deliverables.** DPDP applicability and SDF-likelihood assessment; data-flow maps; a DPIA + fairness-assessment template; a phased readiness plan to 13 May 2027; an EU↔India control crosswalk.

    **PowerPoint outline.** DPDP as de-facto AI regulation → the phases and the clock → SDF duties as AI governance → the EU overlap → readiness roadmap.

### RACI

| Activity | Privacy/DPO | AI Gov Office | Model Owner | Legal | Data Office |
|----------|:---:|:---:|:---:|:---:|:---:|
| DPDP applicability & SDF assessment | **A** | C | I | C | C |
| Consent & notice design | R | C | C | **A** | R |
| DPIA | **A** | R | C | C | C |
| Algorithmic fairness assessment | C | **A** | R | I | C |
| Breach notification | **A** | I | I | C | R |

### Current → future → roadmap

=== "Current state"
    Consent treated as a checkbox; no data-flow map; DPIAs absent or privacy-only; fairness untested; no withdrawal propagation.
=== "Future state"
    Consent state modelled and propagated; DPIAs cover fairness; SDF duties operational; one evidence base shared with EU obligations.
=== "Roadmap"
    **Now → Nov 2026:** data mapping, consent re-architecture, SDF determination. **Nov 2026 → May 2027:** integrate consent managers, operationalise DPIAs + fairness assessments. **Post May 2027:** continuous audit and monitoring.

**KPIs.** % datasets with recorded consent basis; % AI systems with a completed DPIA; fairness assessments completed for high-impact automated decisions; withdrawal-propagation latency.

## Real enterprise & industry examples

!!! example "The algorithmic fairness assessment in practice"
    A lending fintech likely to be an SDF must, beyond a privacy DPIA, evidence that its credit model does not produce unfair outcomes across protected groups. {REG} This is the same artifact the EU AI Act's data-governance and bias duties expect — build it once, cite it twice.

!!! example "Consent withdrawal that must reach the model"
    A recommender trained on user behaviour must, on withdrawal, stop using that individual's data and be able to show it did — a requirement that reaches into retraining pipelines, not just the front-end toggle. {REG}

## Best practices

- Model consent state as first-class data and propagate withdrawal downstream.
- Fold the algorithmic fairness assessment into your DPIA so AI and privacy evidence are one artifact.
- Determine SDF likelihood early; the enhanced duties need lead time.
- Build the DPDP control set to also satisfy EU AI Act data-governance duties. {OPN}

## Anti-patterns

!!! antipattern "GDPR copy-paste"
    Assuming a GDPR programme covers DPDP. There is no legitimate-interest basis, no sensitive-data category, a stricter children's threshold, and all-breach notification — the regimes diverge. {REG}

!!! antipattern "Privacy-only DPIA"
    Running a DPIA that ignores algorithmic fairness. For an SDF deploying automated decisions, fairness is part of the duty, not an optional extra. {REG}

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| No lawful consent basis for training data | High | High | Consent re-architecture; itemised notice |
| Missing fairness assessment as an SDF | Med | High | Fairness assessment folded into DPIA |
| Withdrawal not honoured downstream | Med | High | Consent propagation into pipelines |
| Late breach notification | Med | Med | Detection + 72-hour response playbook |

## Implementation steps & checklist

1. Map personal-data flows through every AI system.
2. Establish consent-first bases with itemised notices.
3. Determine whether you are (or will be) an SDF.
4. Stand up DPIAs that include algorithmic fairness for automated decisions.
5. Build withdrawal propagation into training and inference.
6. Crosswalk to EU AI Act data-governance duties and share evidence.

## EU ↔ India comparison

| Dimension | EU AI Act | India DPDP |
|-----------|-----------|------------|
| Nature | AI-specific regulation {REG} | Data-protection law; AI governed via personal data {REG} |
| Basis | Risk-based, multiple bases | Consent-first; no legitimate interest {REG} |
| AI hook | High-risk obligation set | SDF DPIA + **algorithmic fairness assessment** {REG} |
| Children | Risk-based | Uniform 18-year threshold {REG} |
| Breach | Sector/AI duties | Notify **all** breaches {REG} |
| Clock | Annex III → Dec 2027 | Full compliance → 13 May 2027 {REG} |

## Exercises

1. For one AI system, write the itemised consent notice a data principal would see.
2. Draft the fairness-assessment section you would add to that system's DPIA.

## Interview questions

- How does a data-protection law end up governing AI in India? {OPN}
- Name three ways DPDP diverges from the GDPR that break a copy-paste programme.
- Which DPDP duty is the clearest AI governance obligation, and why?

## Executive talking points

- In India, DPDP is the effective AI regulation, and the clock runs to 13 May 2027. {REG}
- SDF duties — DPIA, audit, and the algorithmic fairness assessment — are AI governance in all but name.
- The EU and India converge on the same evidence; build one control set.

## Official references

See the [References](../references.html): the DPDP Act 2023, the DPDP Rules 2025, and NITI Aayog's Responsible AI approach documents.

## Cross-links

- Previous: [[chap:04-02-nist-ai-rmf|The NIST AI RMF]].
- [[chap:04-01-eu-ai-act-risk-classification|The EU AI Act]] — the other half of the dual spine.
- [[chap:11-01-banking-capital-markets|Banking & capital markets playbook]] — where Indian sector regulators layer on top.

## Key takeaways

!!! takeaway "What to remember"
    - India governs AI **through DPDP**: consent-first, no legitimate interest, all-breach notification. {REG}
    - The **algorithmic fairness assessment** expected of SDFs is an AI-accountability duty in a privacy law. {REG}
    - Full compliance lands **13 May 2027**; EU and India share one evidence base.
