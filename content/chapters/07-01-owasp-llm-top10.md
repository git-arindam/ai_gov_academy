---
title: "OWASP Top 10 for LLM Applications"
slug: "07-01-owasp-llm-top10"
part: 7
summary: "The 2025 OWASP Top 10 for LLM Applications as a shared security vocabulary — all ten risks, why the list shifted toward agentic and RAG architectures, and how to prioritise by your own architecture."
reading_minutes: 15
updated: "2026-07-08"
status: published
volatility: high
quiz: "07-01"
objectives:
  - "Name the ten risks in the OWASP LLM Top 10 (2025) and what each means"
  - "Explain what changed in the 2025 edition and why"
  - "Prioritise the list by application architecture (chat, RAG, agentic)"
---

## Learning objectives

- Name the ten risks in the OWASP Top 10 for LLM Applications (2025) and state what each means.
- Explain what the 2025 edition changed relative to 2023, and why.
- Prioritise the list against your own architecture — chat-only, [[rag|RAG]], or [[ai-agent|agentic]].

## Executive summary

The OWASP Top 10 for LLM Applications is the common security vocabulary for AI applications, maintained by the OWASP GenAI Security Project. {STD} The current **2025 edition** reflects the shift from chat-only apps to RAG-powered and agentic systems: it adds System Prompt Leakage and Vector and Embedding Weaknesses, renames Overreliance to Misinformation, substantially expands [[excessive-agency|Excessive Agency]], and folds the old Insecure Plugin Design and Model Theft entries into Supply Chain and Excessive Agency. {STD}

The ten, in rank order: LLM01 Prompt Injection; LLM02 Sensitive Information Disclosure; LLM03 Supply Chain; LLM04 Data and Model Poisoning; LLM05 Improper Output Handling; LLM06 Excessive Agency; LLM07 System Prompt Leakage; LLM08 Vector and Embedding Weaknesses; LLM09 Misinformation; LLM10 Unbounded Consumption. {STD}

The list is not a flat checklist. Its value is as a prioritisation lens: chat apps weight LLM01/02/09; RAG systems add LLM08; agentic systems weight LLM06/03/10 heavily. Most production systems mix all three patterns, so you need a defensible position on every entry even if the depth varies. {STD}

## Business perspective

For security and compliance leaders the Top 10 translates novel AI risk into a format existing security programmes already understand, which makes it the fastest way to get AppSec, risk, and audit speaking the same language about AI. It also maps cleanly to the EU AI Act's security-and-robustness obligation and to NIST's "secure and resilient" characteristic, so aligning to it does double duty. {OPN}

## Technical perspective

The ten risks arranged by where they live in an LLM application:

| # | Risk | Where it lives | Primary mitigation |
|---|------|----------------|--------------------|
| LLM01 | Prompt Injection | Input / retrieved content | Segregate untrusted content; constrain actions; output checks |
| LLM02 | Sensitive Information Disclosure | Output | Output PII/secret scanning; minimal context; data sanitisation |
| LLM03 | Supply Chain | Models, data, packages, adapters | Vet third-party models/datasets; provenance; dependency hygiene |
| LLM04 | Data & Model Poisoning | Training / fine-tune / embeddings | Data provenance; integrity checks; anomaly detection |
| LLM05 | Improper Output Handling | Output → downstream | Treat output as untrusted input; validate before use |
| LLM06 | Excessive Agency | Action layer | Least privilege; [[autonomy-gating|autonomy gating]]; human confirmation |
| LLM07 | System Prompt Leakage | Prompt / output | Don't put secrets in prompts; assume the prompt can leak |
| LLM08 | Vector & Embedding Weaknesses | RAG retrieval layer | Access control on stores; tenant isolation; content vetting |
| LLM09 | Misinformation | Output | Grounding; cite-or-refuse; human review for high impact |
| LLM10 | Unbounded Consumption | Inference / cost | Rate limits; quotas; timeouts; abuse monitoring |

```mermaid
flowchart LR
  subgraph Chat-only
    L1[LLM01] --- L2[LLM02] --- L9[LLM09]
  end
  subgraph "+ RAG"
    L8[LLM08] --- L4[LLM04]
  end
  subgraph "+ Agentic"
    L6[LLM06] --- L3[LLM03] --- L10[LLM10]
  end
```

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Which architecture patterns are in play (chat/RAG/agentic)? Is untrusted content segregated (LLM01)? Are outputs validated before downstream use (LLM05)? Are vector stores access-controlled and tenant-isolated (LLM08)? Are agent actions least-privileged and gated (LLM06)? Are there rate/cost limits (LLM10)?

    **Workshop.** Score one application against all ten with reachability in mind — which risks are actually exploitable in this stack, not just theoretically present.

    **Deliverables.** A per-application Top 10 assessment; a control-to-risk map; a prioritised remediation backlog; a mapping to the EU AI Act security obligation.

    **PowerPoint outline.** The shared vocabulary → the ten risks → prioritise by architecture → reachability-based scoring → remediation roadmap.

### RACI

| Activity | AppSec | AI Gov Office | Product Owner | Platform Eng | Risk |
|----------|:---:|:---:|:---:|:---:|:---:|
| Top 10 assessment | **A** | C | R | C | I |
| Control implementation | C | I | R | **A** | I |
| Reachability triage | **A** | C | R | C | I |
| Regulatory mapping | C | **A** | I | I | C |

### Current → future → roadmap

=== "Current state"
    No AI-specific threat model; controls mapped (if at all) to the 2023 list; RAG and agent gaps unaddressed.
=== "Future state"
    Every LLM app assessed against the 2025 Top 10; controls prioritised by architecture and reachability; mapped to regulatory obligations.
=== "Roadmap"
    **0-3 mo:** assess live apps against the 2025 list; fix LLM01/05 quick wins. **3-9 mo:** RAG (LLM08) and agent (LLM06) controls. **9+ mo:** continuous red-teaming against the list.

**KPIs.** % apps assessed against the 2025 Top 10; reachable high-risk findings open; mean time to remediate; red-team coverage across the ten.

## Real enterprise & industry examples

!!! example "Migrating off the 2023 map"
    A firm's AI security programme was still mapped to the 2023 list; its tool-calling agents and RAG pipeline had no coverage for Excessive Agency or Vector Weaknesses. Re-mapping to 2025 surfaced the gaps that mattered most for its actual architecture. {STD}

!!! example "Improper output handling → RCE"
    Model output passed unvalidated into a downstream system enabled a code-execution path (LLM05). Treating model output as untrusted input closed it.

## Best practices

- Use the list as a prioritisation lens, not a flat checklist; weight by architecture.
- Score by *reachability* — which risks are actually exploitable in your stack.
- Most LLM risks are runtime problems; controls live in the application and platform, not the model.
- Re-map when the edition changes; the 2025 list materially differs from 2023. {STD}

## Anti-patterns

!!! antipattern "Stale mapping"
    Keeping a programme aligned to the 2023 list while running RAG and agents. The gaps are exactly where the 2025 additions are.

!!! antipattern "Checklist theatre"
    Ticking all ten without regard to which are reachable, spreading effort thin and missing the exploitable ones.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Prompt injection (LLM01) | High | High | Content segregation; action constraints; output validation |
| Excessive agency (LLM06) | Med | Severe | Least privilege; autonomy gating |
| Vector/embedding weakness (LLM08) | Med | High | Store access control; tenant isolation; content vetting |
| Unbounded consumption (LLM10) | Med | Med | Rate limits, quotas, timeouts |

## Implementation steps & checklist

1. Identify each LLM app's architecture pattern(s).
2. Assess against all ten 2025 risks, scoring by reachability.
3. Fix LLM01 and LLM05 first (broadest exposure).
4. Add RAG (LLM08) and agent (LLM06/10) controls per architecture.
5. Map findings to the EU AI Act security obligation and track remediation.

## Exercises

1. Score one application against the 2025 Top 10, marking each risk reachable/not.
2. For the top three reachable risks, name the runtime control that mitigates each.

## Interview questions

- What changed between the 2023 and 2025 OWASP LLM lists, and why? {STD}
- Why is prioritisation by architecture better than treating the list as a checklist?
- Which entries dominate for an agentic system, and how do you control them?

## Executive talking points

- The OWASP LLM Top 10 (2025) is our shared AI-security vocabulary and maps to EU Act security duties.
- We prioritise by architecture and reachability, not as a flat checklist.
- Most of these are runtime controls in our apps and platform — not a model choice.

## Official references

See the [References](../references.html): OWASP Top 10 for LLM Applications (2025) and MITRE ATLAS.

## Cross-links

- [[chap:05-01-llm-risk-surface|The LLM risk surface]] — the concepts behind the list.
- [[chap:06-01-agentic-autonomy-gating|Autonomy gating]] — controlling LLM06 Excessive Agency.
- [[chap:08-01-governance-reference-architecture|Governance reference architecture]] — where these runtime controls sit.

## Key takeaways

!!! takeaway "What to remember"
    - The **2025** OWASP LLM Top 10 shifted toward **RAG and agentic** risks (added LLM07, LLM08; expanded LLM06). {STD}
    - Prioritise by **architecture and reachability**, not as a checklist.
    - Most entries are **runtime** controls in the application and platform layers.
