---
title: "Playbook: Healthcare and Life Sciences"
slug: "11-03-healthcare-life-sciences"
part: 11
summary: "Governing AI in healthcare, where clinical use is already regulated as a medical device (EU MDR/IVDR + AI Act, US FDA), patient-facing generative use carries acute hallucination risk, and everything sits on sensitive health data under WHO, ICMR, and DPDP."
reading_minutes: 16
updated: "2026-07-08"
status: published
volatility: high
quiz: "11-03"
objectives:
  - "Split a healthcare AI portfolio into clinical, administrative, and patient-facing use, and govern each proportionately"
  - "Determine when medical AI is EU AI Act high-risk via the MDR/IVDR device route, and reconcile the two regimes"
  - "Apply WHO, FDA, ICMR, and DPDP expectations around one anchor: patient safety"
  - "Design the human-oversight and hallucination controls clinical and patient-facing AI require"
---

## Learning objectives

By the end of this chapter you will be able to:

- Split a healthcare AI portfolio into clinical, administrative, and patient-facing use, and match governance load to each.
- Determine when medical AI is an EU AI Act [[high-risk-ai-system|high-risk system]] via the medical-device route, and reconcile the AI Act with the MDR/IVDR.
- Apply WHO, US FDA, India's ICMR, and [[data-fiduciary|DPDP]] expectations around a single anchor — patient safety.
- Design the [[human-oversight|human-oversight]] and [[hallucination|hallucination]] controls that clinical and patient-facing AI actually require.

## Executive summary

Healthcare is simultaneously one of the most AI-dense and one of the most heavily regulated sectors, which makes it — like banking and insurance — a clean case of the handbook's central thesis: extend the regulation you already answer to rather than build a parallel AI regime. The regulation you already answer to here is **medical-device law** plus clinical-quality governance, and most clinical AI slots into it.

The organising move is to split the portfolio three ways. **Clinical AI** (diagnosis, triage, treatment recommendation) is frequently a regulated medical device: under the EU AI Act it becomes high-risk through the medical-device route, and in the US it runs the FDA device pathway. **Administrative AI** (ambient documentation, coding, scheduling) carries a lighter device burden but still touches the medical record and sensitive data. **Patient-facing generative AI** (symptom chatbots, patient-guided use) is where the WHO's sharpest caution lands, because a fluent, confident, wrong answer becomes a patient-safety hazard. {PRAC}

Four regimes converge on this portfolio: the EU AI Act read together with the MDR/IVDR (via MDCG 2025-6), the US FDA's lifecycle approach to AI-enabled devices, the WHO's ethics guidance on large multi-modal models, and — in India — ICMR's biomedical-AI ethics guidelines over a DPDP base. They converge on one idea the sector already lives by: **patient safety and the clinician's accountability for the decision.** Build the control set around that and the rest largely follows. {OPN}

## Business perspective

For a health-system CDO or a medtech's Chief AI Officer, the governance question is a clinical-risk and patient-safety question in new clothing: can we show a regulator, and a patient, that an AI-influenced clinical decision was safe, overseen by an accountable clinician, and made on sound data? AI raises the stakes because a diagnostic model that drifts or a patient chatbot that hallucinates can cause direct physical harm, not just financial loss. {PRAC}

The board exposure is threefold: regulatory (EU penalties up to 7% of turnover for high-risk breaches, plus loss of CE marking or FDA authorisation that removes the product from market), clinical-liability, and reputational. The efficient path is to fold AI-Act and AI-specific obligations into the device quality-management system and clinical-governance processes that already exist, rather than standing up a disconnected AI programme. {OPN}

## Technical perspective

The first decision is whether a clinical AI is a regulated device and therefore high-risk. Under AI Act Article 6(1), a medical-device AI (MDAI) is high-risk when it **is a device or a safety component of one** *and* is **subject to third-party conformity assessment by a notified body** under the MDR/IVDR — which most clinical AI (Class IIa/B and above) is. {REG}

```mermaid
flowchart TD
  A[Healthcare AI use case] --> B{Clinical / diagnostic purpose?}
  B -- No --> ADM[Administrative or patient-facing:<br/>data, privacy, hallucination controls]
  B -- Yes --> C{Medical device or safety component<br/>under MDR/IVDR?}
  C -- No --> ADM
  C -- Yes --> D{Requires notified-body<br/>conformity assessment?}
  D -- No, in-house Art 5.5 --> E[Not high-risk under Art 6.1<br/>other AI-Act duties still apply]
  D -- Yes --> F[HIGH-RISK MDAI under Art 6.1]
  F --> G[Comply with MDR/IVDR AND AI Act;<br/>Annex I prevails where both apply]
  G --> H[Integrate AI-Act duties into the device QMS]
```

MDCG 2025-6 / AIB 2025-1 (19 June 2025) is the guidance that reconciles the two regimes. Its load-bearing clarifications: the MDR/IVDR **manufacturer is the AI Act [[provider|provider]]**; where both Annex I and Annex III would apply, **Annex I prevails**; being high-risk under the AI Act does **not** push the device into a higher MDR/IVDR class; and the AI Act **adds** data-governance, transparency, human-oversight, and post-market-monitoring duties that manufacturers should integrate into existing MDR/IVDR processes to avoid duplication. {REG} Because clinical AI takes the Annex I product-safety route, its high-risk obligations phase in on the later Annex I timeline (2 August 2028 under the Digital Omnibus deferral) rather than the Annex III date. {REG}

In the US, the FDA regulates AI-enabled device software across the total product lifecycle; its **Predetermined Change Control Plan** mechanism lets a manufacturer pre-specify and get authorisation for future model modifications without a new submission — the regulator's direct answer to [[model-drift|model drift]] and continuously-updated models. {PRAC}

## Consulting perspective

!!! consultant "What a Big 4 team does on healthcare AI"
    **Discovery questions.** Which AI is clinical vs administrative vs patient-facing? Which clinical AI is a regulated device (and in which markets)? Are we the manufacturer/provider or a deployer (health institution)? Is there a device QMS we can extend? Where does a clinician actually sign off? How is patient-facing generative output constrained against hallucination?

    **Workshop agenda.** (1) Classify the portfolio three ways; (2) run each clinical system through the Article 6(1) device test; (3) map existing device QMS / clinical-governance controls to AI-Act and FDA duties; (4) find the gaps — usually human-oversight design, post-market monitoring, and hallucination controls on patient-facing use; (5) roadmap.

    **Deliverables.** A three-way portfolio classification; an Article-6(1) high-risk determination per clinical system; a mapping of device-QMS controls to AI-Act/FDA obligations; a hallucination-control spec for patient-facing AI; a DPDP/ICMR overlay for India.

    **PowerPoint outline.** Healthcare is AI-dense and already device-regulated → the three-way split → the device route to high-risk → integrate into the QMS, don't duplicate → patient-safety anchor → India overlay → roadmap.

### RACI

| Activity | AI Governance / Regulatory Affairs | Clinical Safety Officer | Medical-Device QMS | Data Protection / DPO | Clinical Users |
|----------|:---:|:---:|:---:|:---:|:---:|
| Portfolio classification | **A** | C | C | C | I |
| Article 6(1) device / high-risk determination | **A** | C | R | I | I |
| Human-oversight design (clinical) | C | **A** | C | I | R |
| Hallucination controls (patient-facing) | **A** | R | I | C | C |
| Health-data consent & DPIA | C | C | I | **A** | I |

### Current → future → roadmap

=== "Current state"
    Clinical AI treated under the device QMS but AI-Act duties not mapped; patient-facing generative pilots with no hallucination controls; administrative AI writing to the record without a defined clinician sign-off; health-data consent inconsistent.

=== "Future state"
    Every clinical AI has an Article-6(1) determination and AI-Act duties folded into the device QMS; patient-facing AI is scope-limited, grounded, and escalates to humans; a clinician is the accountable overseer on clinical decisions; DPDP/ICMR evidence is part of the pack.

=== "Roadmap"
    **0–3 months:** classify the portfolio; run the device/high-risk test; inventory health-data flows.
    **3–9 months:** integrate AI-Act duties into the device QMS; design clinical human-oversight; build hallucination controls for patient-facing use.
    **9–18 months:** post-market monitoring and drift detection (align to FDA PCCP where relevant); refresh consent and DPIAs; continuous clinical-safety review.

**KPIs.** % clinical AI with an Article-6(1) determination; % clinical decisions with recorded clinician oversight; hallucination/escalation rate on patient-facing AI; health-data consent coverage; post-market monitoring alerts actioned within SLA.

## Real enterprise & industry examples

!!! example "Diagnostic imaging triage — high-risk MDAI"
    A radiology triage model that flags suspected intracranial haemorrhage is a medical device requiring notified-body assessment, so it is high-risk under Article 6(1). It carries MDR *and* AI-Act duties; the human-oversight control is that a radiologist confirms every flag and the model never auto-reports. Building the AI-Act technical file from the existing device documentation avoided duplicate work. {REG}

!!! example "Ambient documentation — administrative, but not risk-free"
    An ambient scribe drafting clinical notes is administrative, not a diagnostic device — but a hallucinated line in the medical record is a patient-safety and record-integrity hazard. The control is mandatory clinician review before the note is signed, never silent auto-filing. {PRAC}

!!! example "Patient symptom chatbot — the WHO's central caution"
    A patient-facing symptom checker is exactly the LMM use the WHO warns about: fluent, confident, potentially wrong advice acting on health decisions. Controls were scope limits, grounding to vetted content, explicit non-diagnostic framing, and hard escalation to a human for red-flag symptoms. {PRAC}

## Best practices

- **Split the portfolio first** (clinical / administrative / patient-facing); the split determines the control load.
- **Run the Article 6(1) device test** on every clinical AI; most clinical AI is high-risk via the device route. {REG}
- **Integrate AI-Act duties into the device QMS** rather than duplicating them — MDCG 2025-6 expects exactly this. {REG}
- **Keep an accountable clinician in the loop** on clinical decisions; AI is decision-support, not decision-maker.
- **Treat hallucination as a patient-safety hazard** in patient-facing use: scope limits, grounding, non-diagnostic framing, human escalation. {PRAC}

## Anti-patterns

!!! antipattern "AI as the clinician"
    Letting a model's output stand as a clinical decision without an accountable clinician who can see the basis and override it. Oversight that cannot change the outcome is not oversight. {REG}

!!! antipattern "Administrative means unregulated"
    Treating documentation, coding, or scheduling AI as risk-free because it is not a diagnostic device — while it quietly writes to the medical record and processes sensitive health data.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Clinical AI misclassified as non-device | Med | Severe | Article 6(1) determination on every clinical system |
| Hallucinated advice to a patient | Med | Severe | Scope limits, grounding, non-diagnostic framing, human escalation |
| Hallucinated content in the medical record | Med | High | Mandatory clinician review before sign-off |
| Model drift in a deployed device | Med | High | Post-market monitoring; FDA PCCP for planned updates |
| Sensitive health-data misuse | Med | High | Consent-first basis, minimisation, DPIA |

## Jurisdictional map

| Regime | What it governs here | Provenance |
|--------|----------------------|:---:|
| EU AI Act + MDR/IVDR (MDCG 2025-6) | Clinical AI as high-risk device; manufacturer=provider; Annex I prevails | {REG} |
| US FDA | AI-enabled device lifecycle; PCCP for planned model changes | {PRAC} |
| WHO LMM guidance (2024) | Ethics of LMMs in health; five application areas; hallucination/bias cautions | {PRAC} |
| India ICMR (2023) + DPDP | Biomedical-AI ethics over a consent-first health-data base; SDF fairness | {REG} |

## Implementation steps & checklist

1. Classify the portfolio: clinical, administrative, patient-facing.
2. Run the Article 6(1) device/high-risk test on each clinical system.
3. Fold AI-Act duties (data governance, transparency, human oversight, post-market monitoring) into the device QMS.
4. Design clinician oversight for clinical decisions; specify hallucination controls for patient-facing AI.
5. Establish consent-first health-data handling and DPIAs; add ICMR ethics review in India.
6. Stand up post-market monitoring and drift detection; use FDA PCCP where models will update.

## Exercises

1. Take three healthcare AI use cases and classify each as clinical, administrative, or patient-facing; state the governing regime for each.
2. For one clinical AI, run the Article 6(1) test and decide whether it is high-risk.
3. Draft the hallucination-control spec for a patient-facing symptom checker.

## Interview questions

- When is a clinical AI high-risk under the EU AI Act, and how does the MDR/IVDR determine its conformity route? {REG}
- Why is patient-facing generative AI the sharpest healthcare risk even when it is not a regulated device? {OPN}
- What makes human oversight "real" in a diagnostic workflow, and who is accountable?

## Executive talking points

- Most clinical AI is already device-regulated; AI governance extends the device QMS rather than replacing it.
- The three-way split — clinical, administrative, patient-facing — sets the control load; patient-facing generative AI needs hallucination controls even when it is not a device.
- Every clinical decision keeps an accountable clinician who can see the basis and override it.

## Official references

See the [References](../references.html) page: the EU AI Act (`eu-ai-act-2024`), MDCG 2025-6 on the MDR/IVDR–AI Act interplay (`mdcg-2025-6`), the FDA AI-enabled device guidance (`fda-ai-device-2025`), the WHO LMM guidance (`who-ai-health-lmm-2024`), ICMR's biomedical-AI ethics guidelines (`icmr-ai-health-2023`), and the DPDP Rules (`dpdp-rules-2025`).

## Cross-links

- Sibling playbooks: [[chap:11-01-banking-capital-markets|banking and capital markets]] and [[chap:11-02-insurance|insurance]].
- Framework basis: [[chap:04-01-eu-ai-act-risk-classification|the EU AI Act risk-classification framework]] and [[chap:04-03-india-dpdp-ai|the DPDP overlay]].
- Method: the [[chap:13-01-credit-scoring-case|credit-scoring case study]] shows the same one-control-set pattern applied end to end.

## Key takeaways

!!! takeaway "What to remember"
    - Split healthcare AI into **clinical, administrative, and patient-facing** — the split sets the control load.
    - Clinical AI is usually **high-risk via the medical-device route** (AI Act Art. 6(1) + MDR/IVDR); integrate AI-Act duties into the device QMS. {REG}
    - **Patient-facing generative AI** needs hallucination controls even when it is not a device — the WHO's central caution. {PRAC}
    - A clinician stays **accountable and able to override** every clinical decision. {REG}
