---
title: "The EU AI Act Risk-Classification Framework"
slug: "04-01-eu-ai-act-risk-classification"
part: 4
summary: "How the EU AI Act's four-tier risk taxonomy works, what it demands of providers and deployers, how the Digital Omnibus reshaped the timeline, and how it maps onto India's DPDP regime for enterprises operating in both jurisdictions."
reading_minutes: 18
updated: "2026-07-08"
status: published
volatility: high
quiz: "04-01"
objectives:
  - "Classify any AI use case into the correct EU AI Act risk tier and justify the classification"
  - "Enumerate the obligations that attach to a high-risk AI system and who bears them"
  - "State the current (post-Digital-Omnibus) application timeline accurately"
  - "Map EU AI Act duties onto India's DPDP obligations for a dual-jurisdiction enterprise"
---

## Learning objectives

By the end of this chapter you will be able to:

- Classify any AI use case into the correct EU AI Act risk tier and defend that classification to a regulator or an audit committee.
- Enumerate the eight obligation families that attach to a [[high-risk-ai-system|high-risk AI system]] and identify whether the [[provider]] or the [[deployer]] bears each.
- State the **current** application timeline — including the changes made by the Digital Omnibus on AI — rather than the frequently-cited superseded dates.
- Map EU AI Act duties onto India's [[data-fiduciary|DPDP]] obligations so that an enterprise operating in both markets designs one control set, not two.

## Executive summary

The EU AI Act (Regulation (EU) 2024/1689) is the world's first comprehensive, horizontal AI law. {REG} It regulates AI not by technology but by **risk of use**: the same model can be minimal-risk in one deployment and high-risk in another. Four tiers — unacceptable, high, limited, and minimal — carry escalating obligations, and almost the entire compliance burden concentrates in the high-risk tier. {REG}

Two facts change most enterprise plans. First, obligations fall primarily on the **provider** (whoever puts the system on the market under their name), but a deployer that materially modifies a system, or puts its own name on it, can *become* a provider and inherit those duties. {REG} Second, the timeline moved: the **Digital Omnibus on AI**, approved by the Council on 29 June 2026, deferred the application of high-risk obligations for use-based ([[annex-iii|Annex III]]) systems from August 2026 to **2 December 2027**. {REG} Teams still working to the original August 2026 high-risk deadline are planning against a date that no longer applies.

For enterprises also subject to India's regime, the EU AI Act and the [[data-fiduciary|DPDP Act]] are not duplicative box-ticking. They share a spine — data governance, documentation, human accountability — but diverge sharply on structure: the EU has a formal risk taxonomy and India (so far) does not; India is consent-first where the EU is lawful-basis-plural. {REG} The consulting objective is a single control framework that satisfies the stricter of the two on each axis.

## Business perspective

For a Chief AI Officer or CDO the Act reframes AI from an innovation question into a **product-compliance** question. An Annex III system cannot lawfully be placed on the EU market without a completed [[conformity-assessment]], technical documentation, and — for most high-risk systems — [[ce-marking|CE marking]] and registration in the EU database. {REG} That is the same gate a medical device or a piece of machinery passes through, and it should be resourced like one: as a cross-functional programme, not a data-science deliverable.

The commercial stakes are concrete. Penalties reach **€35 million or 7% of total worldwide annual turnover**, whichever is higher, for deploying a prohibited system; most other breaches top out at €15 million or 3%; supplying incorrect information to authorities, €7.5 million or 1%. {REG} For a large enterprise the 7% figure typically dwarfs any efficiency the offending system was meant to deliver, which is why risk classification belongs at intake, before a line of code is written.

!!! note "The extraterritorial reach"
    The Act binds any provider placing an AI system on the EU market and any deployer of a high-risk system located in the EU — **regardless of where the provider is established**. {REG} An Indian software firm selling an HR-screening tool to a German customer is squarely in scope. This mirrors the GDPR's establishment/targeting logic and the DPDP Act's own extraterritorial application to entities offering goods or services to data principals in India. {REG}

## Technical perspective

The classification logic is a decision procedure, not a judgement call. Work it top-down: rule out prohibition first, then test for high-risk, then transparency, and only then conclude minimal-risk.

```mermaid
flowchart TD
  A[AI use case at intake] --> B{Does it fall under an<br/>Article 5 prohibited practice?}
  B -- Yes --> P[PROHIBITED<br/>Do not build or deploy]
  B -- No --> C{Safety component of an<br/>Annex I regulated product?}
  C -- Yes --> H[HIGH-RISK<br/>Annex I pathway]
  C -- No --> D{Listed use case<br/>in Annex III?}
  D -- Yes --> E{Art. 6 3 exemption?<br/>narrow procedural task, etc.}
  E -- No --> H2[HIGH-RISK<br/>Annex III pathway]
  E -- Yes --> L[Register + reduced duties]
  D -- No --> F{Interacts with people,<br/>or generates/manipulates content?}
  F -- Yes --> T[LIMITED RISK<br/>Article 50 transparency duties]
  F -- No --> M[MINIMAL RISK<br/>No specific obligations]
```

The four tiers, with their defining test and regulatory treatment:

| Tier | Defining test | Treatment | Examples |
|------|---------------|-----------|----------|
| **Unacceptable** | Article 5 practices | Prohibited outright | Government social scoring; untargeted facial-image scraping; most real-time remote biometric ID in public spaces |
| **High** | Annex I product safety component **or** Annex III use case | Full obligation set + conformity assessment | Credit scoring; recruitment/CV screening; essential-service eligibility; biometric categorisation |
| **Limited** | Interacts with humans or produces synthetic media | Transparency only (Article 50) | Chatbots; deepfakes; AI-generated text on matters of public interest |
| **Minimal** | Everything else | No specific obligations | Spam filters; inventory optimisation; AI in games |

Note that **general-purpose AI models** ([[gpai]]) sit on a parallel track: GPAI providers carry documentation and copyright-policy duties, and those crossing the [[systemic-risk|systemic-risk]] threshold face additional model-evaluation, incident-reporting, and cybersecurity obligations. {REG} A downstream enterprise integrating a foundation model is usually a deployer of that model but may be a *provider* of the high-risk system built on top of it.

### The eight obligation families for high-risk systems

For any system that lands in the high-risk tier, the [[provider]] must establish and be able to evidence all eight. {REG}

| # | Obligation | What it means operationally |
|---|-----------|------------------------------|
| 1 | Risk-management system | Continuous, lifecycle risk identification and mitigation — not a one-off assessment |
| 2 | Data governance | Training/validation/test data relevant, representative, and examined for bias; sources and limitations documented |
| 3 | Technical documentation | Design, purpose, and limitations documented and retained (10 years) |
| 4 | Record-keeping / logging | Automatic event logging enabling post-hoc traceability |
| 5 | Transparency & instructions for use | Deployers can understand outputs and operate the system correctly |
| 6 | [[human-oversight]] | Design permits a person to monitor, intervene, and override |
| 7 | Accuracy, robustness, cybersecurity | Documented performance; resilience to error and adversarial conditions |
| 8 | Quality management system | An organisational QMS binding the above together |

## The current timeline (read this before quoting a date)

!!! risk "The most common factual error in AI-governance decks right now"
    Many materials still state that high-risk obligations apply from **2 August 2026**. That was the original date. The **Digital Omnibus on AI** — proposed 19 November 2025, politically agreed 7 May 2026, endorsed by the European Parliament on 16 June 2026, and given final Council approval on **29 June 2026** — deferred it. {REG} As of this writing the amending act is awaiting publication in the Official Journal (expected July 2026) and enters into force three days after. Because this is a live legislative change, re-verify against the primary Commission timeline before any client deliverable. {OPN}

| Milestone | Applies from | Status |
|-----------|--------------|--------|
| Entry into force | 1 Aug 2024 | In force {REG} |
| Prohibited practices + AI-literacy duties | 2 Feb 2025 | In force {REG} |
| GPAI model obligations | 2 Aug 2025 | In force {REG} |
| Governance, transparency (Art. 50), penalties framework | 2 Aug 2026 | Unchanged by the Omnibus {REG} |
| New Art. 5 prohibitions (non-consensual intimate imagery, CSAM); watermarking grace ends | 2 Dec 2026 | Added by the Omnibus {REG} |
| National regulatory sandboxes established | 2 Aug 2027 | Deferred (was 2 Aug 2026) {REG} |
| **High-risk — Annex III (use-based)** | **2 Dec 2027** | **Deferred (was 2 Aug 2026)** {REG} |
| High-risk — Annex I (product-embedded) | 2 Aug 2028 | Deferred (was 2 Aug 2027) {REG} |

## Consulting perspective

Clients rarely ask "classify this system." They ask "are we exposed, and what will it cost to not be?" Translate the framework into that language: exposure is a function of (a) how many systems land in the high-risk tier, (b) how far the current control environment is from the eight obligation families, and (c) the enterprise's role — provider duties are an order of magnitude heavier than deployer duties, so the first analytical move is always to establish role per system.

!!! consultant "What a Big 4 team actually does on an AI Act engagement"
    **Discovery questions.** Which AI systems touch the EU market or EU-located deployers? For each: are we provider or deployer? Does any system perform an Annex III function? Do we build on a GPAI model, and under whose name is the resulting system placed on the market? Where does training data originate, and can we evidence its governance?

    **Workshop agenda (half-day).** (1) Risk-tier calibration on 8–10 real systems; (2) provider-vs-deployer determination; (3) gap read against the eight obligation families; (4) timeline and portfolio triage; (5) target operating model options.

    **Deliverables.** AI system inventory with tier + role; conformity-readiness heatmap; prioritised remediation roadmap; a target operating model for ongoing AI governance; board-ready exposure summary.

    **PowerPoint outline.** Context & regulatory clock → portfolio classification → exposure heatmap → gap analysis → operating-model recommendation → roadmap & investment ask.

### Target operating model and RACI

An AI Act operating model has to place four decisions with named owners: risk classification, conformity sign-off, human-oversight design, and post-market monitoring. A workable RACI for the classification-to-approval flow:

| Activity | AI Governance Office | Product / Model Owner | Legal & Compliance | Risk | Business Sponsor |
|----------|:---:|:---:|:---:|:---:|:---:|
| Use-case intake & risk tiering | **A** | R | C | C | I |
| Provider/deployer determination | C | R | **A** | C | I |
| Conformity assessment | C | R | C | **A** | I |
| Deployment approval (go/no-go) | R | C | C | C | **A** |
| Post-market monitoring | **A** | R | I | C | I |

*(A = Accountable, R = Responsible, C = Consulted, I = Informed.)* {PRAC} The single most common failure is leaving deployment approval with the business sponsor **without** an accountable governance gate in front of it — see anti-patterns below.

### Current-state → future-state → roadmap

=== "Current state (typical)"
    AI systems tracked informally or not at all; no consistent risk tiering; provider/deployer role undetermined; documentation ad hoc; approval by delivery pressure rather than by gate.

=== "Future state (target)"
    Every AI use case enters through a governed intake with mandatory tiering; role determined and recorded; high-risk systems carry living technical documentation and a monitoring plan; a standing governance body owns the go/no-go.

=== "Roadmap"
    **0–3 months (quick wins):** stand up the inventory; tier the top 10 systems; determine role; assign the RACI.
    **3–12 months (foundation):** build the intake gate; close documentation and human-oversight gaps on high-risk systems; align with [[chap:04-04-iso-42001|ISO/IEC 42001]] as the management-system backbone.
    **12+ months (optimisation):** automate evidence collection; integrate monitoring into MLOps; extend the same control set to DPDP and sector obligations.

**KPIs / success metrics.** {PRAC} % of AI systems with a recorded risk tier; % of high-risk systems with complete technical documentation; mean time from intake to classification; number of systems deployed without a governance gate (target: zero); audit findings closed within SLA.

## Real enterprise & industry examples

!!! example "Credit scoring in a bank (Annex III, high-risk)"
    A retail bank uses an ML model to assess creditworthiness. Creditworthiness assessment is an explicit Annex III use case, so the system is high-risk. {REG} The bank is the **provider** if it built the model; the eight obligation families apply, and the human-oversight requirement interacts directly with existing model-risk-management expectations from banking supervisors. This is the worked subject of the case study in [[chap:13-01-credit-scoring-case|Part XIII]].

!!! example "CV-screening tool sold across the EU (Annex III, high-risk)"
    A vendor sells recruitment-screening software. Recruitment and candidate selection are Annex III use cases. {REG} The vendor is the provider; each hiring company is a deployer with its own human-oversight and monitoring duties. A deployer that retrains the model on its own data and rebrands it may cross into provider status. {REG}

!!! example "Customer-service chatbot (limited risk)"
    A telco's support chatbot is not high-risk, but Article 50 requires that users be told they are interacting with an AI. {REG} Minimal engineering effort; real if it is skipped.

## Best practices

- **Classify at intake, once, and record the rationale.** Tiering after build is remediation, not governance.
- **Determine provider-vs-deployer role per system and write it down.** It drives everything else.
- **Treat technical documentation as a living artifact** generated from the pipeline, not a document written the week before an audit. A [[model-card]] is a good nucleus.
- **Design human oversight into the interface, not the policy.** An override that exists only in a runbook is not oversight. {OPN}
- **Build one control set for EU + India** and satisfy the stricter axis rather than maintaining parallel programmes.

## Anti-patterns

!!! antipattern "Governance theatre without a gate"
    A committee, a policy, and a template — but the business sponsor still deploys on their own authority. Controls that cannot say "no" do not reduce risk; they document it.

!!! antipattern "Model-centric scoping"
    Classifying "the model" rather than "the use." The same model is minimal-risk in one deployment and high-risk in another; risk lives in the context of use. {REG}

!!! antipattern "Quoting the superseded timeline"
    Building a remediation plan around the original 2 August 2026 high-risk date. Post-Omnibus, Annex III applies from 2 December 2027 — a materially different planning horizon. {REG}

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Primary control |
|------|:---:|:---:|-----------------|
| Misclassifying a high-risk system as minimal | Med | High | Mandatory intake tiering with independent review |
| Unknowingly assuming provider status | Med | High | Role determination recorded at intake; contract review on rebrand/retrain |
| Prohibited-practice exposure | Low | Severe | Article 5 screen as the first intake question |
| Documentation gaps discovered at audit | High | Med | Evidence generated in-pipeline; QMS ownership |
| Planning against stale deadlines | High | Med | 90-day regulatory-review cadence on this chapter's volatile facts |

## Implementation steps & checklist

1. Inventory every AI system touching the EU market or EU deployers.
2. For each, run the Article 5 → Annex I → Annex III decision procedure.
3. Determine provider vs deployer and record it.
4. For high-risk systems, gap-assess against the eight obligation families.
5. Stand up the intake gate and the RACI so new systems are governed by default.
6. Sequence remediation against the *current* timeline.
7. Reconcile with DPDP and sector obligations into one control set.

A ready-to-use intake and triage instrument is provided as [[chap:12-01-use-case-intake-template|the AI Use-Case Intake and Risk Triage template]] in Part XII.

## EU ↔ India: one enterprise, two regimes

For a dual-jurisdiction enterprise the practical question is where the regimes reinforce each other and where one is simply stricter.

| Dimension | EU AI Act | India DPDP Act + overlays |
|-----------|-----------|----------------------------|
| Instrument type | Binding AI-specific regulation {REG} | Binding data-protection law; AI guidance largely advisory {REG} |
| Risk taxonomy | Formal four-tier | No formal AI risk taxonomy yet {PRAC} |
| Core basis | Lawful-basis-plural (risk-based duties) | Consent-first; no legitimate-interest basis {REG} |
| The AI hook | Full high-risk obligation set | SDF duties: DPIA, annual audit, **algorithmic fairness assessment**, DPO {REG} |
| Breach duty | Sector/AI-specific logging & incident duties | Notification for **all** personal-data breaches {REG} |
| Enforcement | National authorities; up to €35M / 7% turnover {REG} | Data Protection Board; up to ₹250 crore {REG} |
| Timeline | Staggered to Dec 2027 (Annex III) | Phased: Board Nov 2025 → consent managers Nov 2026 → full compliance 13 May 2027 {REG} |

The convergence point worth engineering to: the EU's data-governance and documentation duties and India's SDF DPIA/fairness-assessment duties are satisfied by the *same* evidence — a documented, bias-tested, monitored model with a clear owner. Build that once. The full India treatment is in [[chap:04-03-india-dpdp-ai|the DPDP overlay chapter]].

## Exercises

1. Take three AI systems from your own organisation and run each through the decision procedure. For any that land high-risk, state whether you are provider or deployer and why.
2. For one high-risk system, gap-assess against the eight obligation families and identify the two largest gaps.
3. Redraw the RACI above for your organisation's actual roles, and identify where a deployment gate is missing.

## Interview questions

- Why does the EU AI Act regulate *use* rather than *technology*, and what does that imply for how you scope a governance programme? {OPN}
- Walk me through how a deployer can become a provider, and why it matters.
- A stakeholder says "we're compliant, high-risk doesn't apply until August 2026." How do you respond? {REG}
- Where do the EU AI Act and India's DPDP Act reinforce each other, and where is one strictly more demanding?

## Executive talking points

- The Act regulates AI by risk of use; almost the entire burden sits in the high-risk tier, and the first question for any system is provider-versus-deployer.
- The high-risk clock moved: Annex III now applies from December 2027, not August 2026 — plan accordingly, but note 2 August 2026 still triggers governance, transparency, and penalties. {REG}
- Penalties reach 7% of global turnover; classification therefore belongs at intake, governed by a body that can say no.
- One control set can serve both the EU and India; treat them as one programme.

## Official references

Primary sources are listed in full on the [References](../references.html) page: the AI Act itself (Regulation (EU) 2024/1689), the Commission's regulatory-framework overview and implementation timeline, the Digital Omnibus on AI, and — for the India comparison — the DPDP Act 2023 and DPDP Rules 2025.

## Cross-links

- Next: [[chap:04-02-nist-ai-rmf|The NIST AI Risk Management Framework]] — the voluntary framework many enterprises use to *operationalise* what the Act requires.
- [[chap:04-03-india-dpdp-ai|India's DPDP Act and the AI governance overlay]] — the other half of the dual spine.
- [[chap:04-04-iso-42001|ISO/IEC 42001]] — the management-system standard that binds the obligation families together.
- [[chap:03-01-operating-models|AI governance operating models]] — where the RACI and governance body come from.

## Key takeaways

!!! takeaway "What to remember"
    - The EU AI Act classifies AI by **risk of use** into four tiers; the high-risk tier carries eight obligation families and a conformity gate. {REG}
    - Obligations fall mainly on the **provider**; deployers can inherit them by modifying or rebranding a system. {REG}
    - The **Digital Omnibus** deferred Annex III high-risk application to **2 December 2027** — use the current timeline, not the superseded one. {REG}
    - EU and India duties **converge on the same evidence**: a documented, bias-tested, monitored, owned model. Build one control set.
