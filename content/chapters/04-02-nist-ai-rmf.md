---
title: "The NIST AI Risk Management Framework"
slug: "04-02-nist-ai-rmf"
part: 4
summary: "How NIST's voluntary AI RMF — Govern, Map, Measure, Manage — gives enterprises an operational spine for doing what binding regimes like the EU AI Act require, plus the Generative AI Profile."
reading_minutes: 15
updated: "2026-07-08"
status: published
volatility: medium
quiz: "04-02"
objectives:
  - "Explain the four functions of the NIST AI RMF and how they interlock"
  - "List the trustworthy-AI characteristics the framework measures against"
  - "Use the RMF to operationalise EU AI Act obligations rather than duplicate them"
---

## Learning objectives

- Explain the four functions of the [[nist-ai-rmf|NIST AI RMF]] — [[ai-rmf-functions|Govern, Map, Measure, Manage]] — and how they interlock.
- List the [[trustworthy-ai|trustworthy-AI characteristics]] the framework measures against.
- Use the RMF as the *operational* layer beneath a binding regime such as the EU AI Act, rather than running two parallel programmes.

## Executive summary

The EU AI Act tells you *what* you must achieve; it does not tell you *how* to run the risk work day to day. The NIST AI Risk Management Framework (AI RMF 1.0, 2023) fills exactly that gap. {STD} It is voluntary, jurisdiction-neutral, and organised around four functions — Govern, Map, Measure, Manage — that any team can adopt regardless of which laws bind them.

The framework's insight is that AI risk is socio-technical: it lives in the interaction of a model, its data, its users, and its context, not in the model alone. So it refuses to reduce "trustworthiness" to accuracy. Instead it names seven characteristics — valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; and fair with harmful bias managed — and asks you to make trade-offs among them explicit. {STD}

For a dual-jurisdiction enterprise the RMF is the unifier. Map its functions onto the EU AI Act's obligation families and India's DPDP duties and you get one operating rhythm that satisfies both. NIST also publishes a **Generative AI Profile** (NIST AI 600-1, 2024) that specialises the framework for foundation-model risks. {STD}

## Business perspective

Adopting the RMF is a low-friction executive decision precisely because it is voluntary and non-prescriptive: it commits the organisation to a *method*, not to a controls checklist that might conflict with existing ones. That makes it the natural backbone to declare — "we manage AI risk using the NIST AI RMF" — under which EU AI Act conformity, ISO 42001 certification, and DPDP compliance all sit as specific obligations. It also signals maturity to regulators, customers, and boards without waiting for legislation. {OPN}

## Technical perspective

```mermaid
flowchart TD
  G[GOVERN<br/>culture, roles, accountability, policy] --- M1[MAP<br/>context & risk identification]
  G --- M2[MEASURE<br/>analyse, benchmark, track]
  G --- M3[MANAGE<br/>prioritise, treat, monitor]
  M1 --> M2 --> M3 --> M1
  G:::gov
  classDef gov fill:#0d6e6e,color:#fff;
```

**Govern** is cross-cutting: it establishes the risk culture, roles, and policies inside which the other three operate. **Map** builds context — what is the system for, who does it affect, what could go wrong. **Measure** turns mapped risks into tracked quantities using quantitative and qualitative methods, including [[red-teaming]]. **Manage** allocates resources to treat risks and feeds monitoring back into Map. The loop is continuous, mirroring the [[ai-lifecycle|lifecycle]].

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Is there a named accountable owner for AI risk (Govern)? Do we characterise context and affected parties before building (Map)? What do we actually measure beyond accuracy (Measure)? How are risks treated and monitored (Manage)?

    **Workshop.** Take two systems through the four functions; expose which function is weakest (usually Measure — teams track accuracy and nothing else).

    **Deliverables.** An RMF adoption plan; a crosswalk mapping RMF outcomes to EU AI Act articles and DPDP duties; a measurement plan naming metrics per trustworthiness characteristic.

    **PowerPoint outline.** Why "how" not just "what" → the four functions → trustworthiness beyond accuracy → RMF-to-regulation crosswalk → adoption roadmap.

### RACI

| Activity | AI Gov Office | Model Owner | Risk | Legal | Data Office |
|----------|:---:|:---:|:---:|:---:|:---:|
| Govern (policy, roles) | **A** | C | C | C | C |
| Map (context/risk) | C | **A** | C | C | R |
| Measure (metrics/eval) | C | R | **A** | I | C |
| Manage (treat/monitor) | **A** | R | C | I | C |

### Current → future → roadmap

=== "Current state"
    Risk work equals model accuracy; no shared vocabulary; trade-offs implicit; measurement stops at the leaderboard.
=== "Future state"
    Named accountability (Govern); documented context per system (Map); a measurement plan per trustworthiness characteristic (Measure); treatment and monitoring in place (Manage).
=== "Roadmap"
    **0-3 mo:** adopt RMF vocabulary; assign Govern ownership. **3-12 mo:** build measurement plans; crosswalk to the EU AI Act. **12+ mo:** integrate Measure/Manage into MLOps and apply the GenAI Profile to foundation-model use.

**KPIs.** % systems with a documented Map; number of trustworthiness characteristics actively measured (target: all seven where relevant); % risks with a treatment owner.

## Real enterprise & industry examples

!!! example "Measuring beyond accuracy"
    A fraud model scored 0.94 AUC and was declared "good." Under Measure, the team added subgroup false-positive rates and found the model froze legitimate accounts for one customer segment at triple the base rate — a fairness and reputational risk invisible on the headline metric.

!!! example "Applying the GenAI Profile"
    A support-automation team using a foundation model used the Generative AI Profile to enumerate GenAI-specific risks — confabulation, data leakage, prompt injection — and fed them straight into Map, rather than discovering them in production. {STD}

## Best practices

- Treat Govern as the precondition, not a documentation afterthought.
- Write a **measurement plan** per system: which trustworthiness characteristics matter, and how each is measured.
- Use the RMF as the umbrella and hang binding obligations under it.
- For any generative use, start from the GenAI Profile's risk list. {STD}

## Anti-patterns

!!! antipattern "Accuracy theatre"
    Reporting a single headline metric as evidence of trustworthiness. The RMF exists because that is not enough.

!!! antipattern "Framework duplication"
    Running an RMF programme and an EU AI Act programme as separate tracks with separate evidence. Crosswalk them; collect evidence once.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Unmeasured non-accuracy risks | High | High | Measurement plan per trustworthiness characteristic |
| No accountable owner | Med | High | Govern function assigns accountability |
| GenAI risks discovered late | High | Med | Apply the GenAI Profile at Map |
| Trade-offs left implicit | Med | Med | Document trade-offs (e.g. accuracy vs. fairness) explicitly |

## Implementation steps & checklist

1. Declare the RMF as your AI risk method (Govern).
2. Assign accountable ownership for AI risk.
3. For each system, document a Map (purpose, affected parties, risks).
4. Write a measurement plan (Measure) covering the relevant characteristics.
5. Define treatment and monitoring (Manage) and loop it back to Map.
6. Crosswalk RMF outcomes to the EU AI Act and DPDP so evidence is shared.

## Exercises

1. For one system, write its Map: purpose, affected parties, top five risks.
2. Choose three trustworthiness characteristics and define one metric for each.

## Interview questions

- Why does the RMF separate Govern from the other three functions? {OPN}
- The Act says "what" and the RMF says "how" — give a concrete example of that division.
- What does the Generative AI Profile add for a foundation-model deployment?

## Executive talking points

- The RMF is the *how* beneath the EU AI Act's *what*; adopting it is a method commitment, not a controls straitjacket.
- Trustworthiness is more than accuracy — we measure seven characteristics and make trade-offs explicit.
- One framework umbrella, one evidence base, many regulations satisfied.

## Official references

See the [References](../references.html) page: NIST AI RMF 1.0 (NIST AI 100-1) and the Generative AI Profile (NIST AI 600-1).

## Cross-links

- Previous: [[chap:04-01-eu-ai-act-risk-classification|The EU AI Act risk-classification framework]] — the binding "what".
- [[chap:04-04-iso-42001|ISO/IEC 42001]] — the certifiable management system that formalises Govern.
- [[chap:05-01-llm-risk-surface|The LLM risk surface]] — where the GenAI Profile's risks live in detail.

## Key takeaways

!!! takeaway "What to remember"
    - The RMF's four functions — **Govern, Map, Measure, Manage** — are the operational "how" beneath binding regimes.
    - Trustworthiness spans **seven characteristics**; accuracy alone is not evidence.
    - Use the RMF as the umbrella and **crosswalk** obligations under it to avoid duplicate programmes.
