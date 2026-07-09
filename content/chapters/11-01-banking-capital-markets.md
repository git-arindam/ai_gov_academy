---
title: "Playbook: Banking and Capital Markets"
slug: "11-01-banking-capital-markets"
part: 11
summary: "How AI governance lands in banks and capital-markets firms, where decades-old model risk management (SR 11-7) meets the EU AI Act and India's DPDP, and how sector supervisors expect AI to be governed under existing prudential frameworks."
reading_minutes: 15
updated: "2026-07-08"
status: published
volatility: medium
quiz: "11-01"
objectives:
  - "Map AI governance onto existing model risk management in banks"
  - "Reconcile EU AI Act, DPDP, and sector supervision in one control set"
  - "Apply the three-lines-of-defence model to AI"
---

## Learning objectives

- Map AI governance onto banks' existing [[model-risk-management|model risk management]] rather than building it separately.
- Reconcile the EU AI Act, India's DPDP, and sector supervision into one control set.
- Apply the [[three-lines-of-defence|three-lines-of-defence]] model to AI accountability.

## Executive summary

Banks are the one industry that has governed models for decades. US supervisory guidance SR 11-7 has required independent validation, documented assumptions, and ongoing monitoring of models since 2011; European and Indian supervisors expect equivalent discipline. {REG} That is a gift: AI governance in a bank should *extend model risk management*, not stand up a parallel programme. The [[ai-lifecycle|lifecycle]] controls, independent validation, and monitoring the EU AI Act and NIST RMF ask for are, in banking, largely MRM under a new name.

The reconciliation an enterprise must engineer: the EU AI Act adds a formal high-risk classification (credit scoring is explicitly Annex III high-risk), India's DPDP adds consent-first data duties and the SDF [[ai-fairness-assessment|algorithmic fairness assessment]], and sector supervisors expect all of it to sit inside existing prudential and IT-governance frameworks. India's RBI has been developing responsible-AI guidance (e.g. the FREE-AI committee work), and SEBI/IRDAI supervise AI use in their domains, generally by extending existing expectations rather than by new AI-specific law. {PRAC}

The organising model is three lines of defence: the business owns model risk (first line), independent model validation and compliance challenge it (second), and internal audit assures the whole (third). AI slots into these lines cleanly.

## Business perspective

For a bank CRO or CDO, the message is reassuring and specific: you already have most of the machinery. The work is to (a) bring AI/ML models — especially generative and agentic use cases — under the MRM inventory and validation regime; (b) add the EU AI Act's classification and conformity layer where the bank operates in the EU; and (c) fold DPDP's consent and fairness duties into the same validation evidence. The cost of *not* doing this is supervisory findings and, under the EU Act, penalties up to 7% of turnover. {REG}

## Technical perspective

```mermaid
flowchart TD
  subgraph L1[First line: the business]
    O[Model owners: develop, use, own risk]
  end
  subgraph L2[Second line: risk & compliance]
    V[Independent model validation]
    C[Compliance: EU Act, DPDP, conduct]
  end
  subgraph L3[Third line: internal audit]
    A[Independent assurance]
  end
  O --> V --> A
  O --> C --> A
  REG[Supervisors: RBI / SEBI / EU NCAs] -.-> L2
```

Practically, the AI additions to a mature MRM function are: classify models against the EU AI Act (credit, insurance pricing, and fraud models frequently land high-risk); extend validation to cover AI-specific risks ([[ai-bias|bias]], [[model-drift|drift]], explainability, and for GenAI the [[chap:05-01-llm-risk-surface|LLM risk surface]]); and add DPDP consent/fairness evidence to the validation pack.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Are AI/ML models in the MRM inventory and validation regime? Which are EU AI Act high-risk? Are GenAI/agentic use cases governed at all, or outside MRM? Is DPDP consent/fairness evidence part of validation? How do the three lines cover AI?

    **Workshop.** Take two models (one classical credit model, one GenAI assistant) through MRM + EU Act + DPDP; expose where the classical process covers AI and where it has gaps (usually GenAI and agentic).

    **Deliverables.** An AI-in-MRM integration plan; a high-risk classification of the model inventory; a unified validation pack (MRM + EU Act + DPDP); a three-lines RACI for AI.

    **PowerPoint outline.** You already govern models → the AI deltas (classification, GenAI, fairness) → three-lines mapping → unified validation → roadmap.

### RACI (three lines applied to AI)

| Activity | 1st line (Business) | 2nd line: Validation | 2nd line: Compliance | 3rd line: Audit |
|----------|:---:|:---:|:---:|:---:|
| Own & document model | **A** | C | I | I |
| Independent validation | R | **A** | C | I |
| EU Act classification & conformity | R | C | **A** | I |
| DPDP consent & fairness evidence | R | C | **A** | I |
| Assurance | I | C | C | **A** |

### Current → future → roadmap

=== "Current state"
    Classical models in MRM; GenAI/agentic use cases outside it; EU Act classification not done; DPDP fairness evidence absent.
=== "Future state"
    All AI in the MRM inventory; EU-market models classified and conformity-ready; validation packs include AI-specific and DPDP evidence; three lines cover AI.
=== "Roadmap"
    **0-3 mo:** bring GenAI/agentic use cases into the inventory; classify EU-market models. **3-9 mo:** extend validation for AI-specific risks; add DPDP fairness evidence. **9+ mo:** integrate monitoring; align with supervisory expectations.

**KPIs.** % AI systems in MRM inventory; % EU-market models classified; validation packs with AI + DPDP evidence; supervisory findings on AI.

## Real enterprise & industry examples

!!! example "Credit scoring: three regimes, one model"
    A retail bank's credit model is a validated MRM model, an EU AI Act Annex III high-risk system, and — in India — subject to DPDP consent and the SDF fairness assessment. One validation pack, extended, evidences all three. This is the subject of the [[chap:13-01-credit-scoring-case|Part XIII case study]].

!!! example "GenAI outside MRM"
    A markets desk deployed a GenAI research assistant with no validation because "it's not a model." Bringing it under MRM (with LLM-specific validation) closed a supervisory and conduct gap.

## Best practices

- Extend MRM to cover AI/ML, GenAI, and agentic use cases; do not build a parallel regime.
- Classify EU-market models against the Act; credit/insurance/fraud often land high-risk. {REG}
- Add DPDP consent and fairness evidence to the validation pack.
- Use three lines of defence to place accountability unambiguously. {PRAC}

## Anti-patterns

!!! antipattern "GenAI is not a model"
    Excluding LLM/agent use cases from MRM because they lack a traditional model form. Supervisors and the EU Act do not accept that distinction.

!!! antipattern "Parallel AI regime"
    Standing up an AI governance programme disconnected from the bank's existing, trusted MRM and three-lines machinery.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| GenAI/agentic use outside governance | High | High | Extend MRM inventory + validation to cover them |
| High-risk model unclassified (EU) | Med | High | EU Act classification of the inventory |
| Missing fairness evidence (India SDF) | Med | High | DPDP fairness assessment in validation pack |
| Model drift in production credit models | Med | High | Ongoing monitoring under MRM |

## Implementation steps & checklist

1. Bring all AI (incl. GenAI/agentic) into the MRM inventory.
2. Classify EU-market models against the AI Act.
3. Extend validation to AI-specific risks and GenAI.
4. Add DPDP consent and fairness evidence to validation.
5. Map AI accountability across the three lines.

## Exercises

1. Take one model and list what MRM already covers vs. what the EU Act and DPDP add.
2. Assign three-lines roles for one GenAI use case on your desk.

## Interview questions

- Why is banking better-positioned than most sectors for AI governance? {OPN}
- How does a credit model sit under three regimes at once, and how do you evidence all three once?
- Where does classical MRM fall short for GenAI and agentic systems?

## Executive talking points

- We already govern models; AI governance extends MRM rather than replacing it.
- Credit/insurance/fraud models are often EU AI Act high-risk — classify the inventory.
- One validation pack can evidence MRM, the EU Act, and DPDP together.

## Official references

See the [References](../references.html): SR 11-7 (model risk management), the EU AI Act, the DPDP Act/Rules, and RBI FREE-AI committee work.

## Cross-links

- [[chap:13-01-credit-scoring-case|Case study: governing an AI credit-scoring model]] — this playbook applied end to end.
- [[chap:04-01-eu-ai-act-risk-classification|The EU AI Act]] and [[chap:04-03-india-dpdp-ai|DPDP overlay]] — the two regimes to reconcile.
- [[chap:03-02-roles-raci|Roles & RACI]] — the accountability model behind three lines.

## Key takeaways

!!! takeaway "What to remember"
    - Banks should **extend model risk management** to AI, not build a parallel regime. {REG}
    - Credit, insurance, and fraud models are frequently **EU AI Act high-risk**.
    - **One validation pack** can evidence MRM, the EU Act, and DPDP together, structured by three lines of defence.
