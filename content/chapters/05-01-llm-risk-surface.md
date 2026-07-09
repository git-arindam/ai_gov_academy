---
title: "The LLM Risk Surface"
slug: "05-01-llm-risk-surface"
part: 5
summary: "What is genuinely new about governing large language models — non-determinism, the instruction/data confusion, hallucination, and the RAG attack surface — and the control patterns that address each."
reading_minutes: 14
updated: "2026-07-08"
status: published
volatility: medium
quiz: "05-01"
objectives:
  - "Identify what is novel about LLM risk versus classical ML risk"
  - "Explain the instruction/data confusion at the root of prompt injection"
  - "Select control patterns (guardrails, grounding, evaluation) for each risk"
---

## Learning objectives

- Identify what is genuinely novel about the [[foundation-model|foundation-model]] risk surface versus classical ML.
- Explain the instruction/data confusion that makes [[prompt-injection|prompt injection]] structurally hard to eliminate.
- Select control patterns — [[guardrails]], grounding via [[rag|RAG]], and evaluation/[[red-teaming|red teaming]] — appropriate to each risk.

## Executive summary

Large language models break several assumptions that classical AI governance relied on. They are **non-deterministic**: the same input can produce different outputs, so testing is statistical, not exhaustive. They process **instructions and data in the same channel**, so content can be crafted to act as commands — the root of prompt injection. They **hallucinate**: they produce fluent, confident, false output. And when connected to knowledge stores or tools, they inherit a new **retrieval and action attack surface**.

None of this means LLMs are ungovernable; it means the controls differ. Because you cannot enumerate every output, you govern the *envelope*: input and output guardrails, grounding to trusted sources, continuous evaluation, and human review sized to impact. Because instructions and data share a channel, you segregate untrusted content and constrain what the model is allowed to *do*, not just say.

This chapter frames the surface conceptually; [[chap:07-01-owasp-llm-top10|the OWASP Top 10 chapter]] enumerates the specific vulnerabilities, and [[chap:06-01-agentic-autonomy-gating|the agent chapter]] handles the action layer.

## Business perspective

The business risk of LLMs is not that they are wrong occasionally — all models are — but that they are wrong *fluently and at scale*, in ways that look authoritative to users and customers. A hallucinated policy answer, a leaked snippet of training data, or an injected instruction that exfiltrates data are reputational and legal events, not just quality bugs. The governance investment that pays off is not a better model; it is the envelope of controls around whatever model you use. {OPN}

## Technical perspective

```mermaid
flowchart TD
  U[User input] --> GI[Input guardrails<br/>validate, classify, strip]
  R[(Knowledge store)] -->|retrieved context| P[Prompt assembly]
  GI --> P
  P --> M[LLM]
  M --> GO[Output guardrails<br/>filter, ground-check, PII scan]
  GO --> H{High impact?}
  H -- yes --> HR[Human review]
  H -- no --> O[Action / response]
  HR --> O
```

Four novelties and their control response:

- **Non-determinism** → govern statistically: evaluation sets, sampling in production, acceptance thresholds rather than pass/fail on one run.
- **Instruction/data confusion** → segregate untrusted content, mark provenance, never let retrieved or user content silently become instructions; constrain downstream actions.
- **[[hallucination|Hallucination]]** → ground with RAG to trusted sources, ground-check outputs, and surface uncertainty; never treat fluency as correctness.
- **Retrieval/tool surface** → treat the vector store and tools as security boundaries with access control and monitoring.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** For each LLM feature: what can it *do* (read, write, act)? What untrusted content enters its context? Is output validated before use? How is it evaluated, and how often? Who reviews high-impact outputs?

    **Workshop.** Threat-model one LLM feature against the four novelties; identify which envelope controls are missing.

    **Deliverables.** An LLM control-pattern reference; an evaluation-and-red-team plan; a guardrail specification; a mapping to OWASP LLM Top 10.

    **PowerPoint outline.** Why LLMs are different → the four novelties → the control envelope → evaluation & red-teaming → roadmap.

### RACI

| Activity | AI Gov Office | Product Owner | AppSec | ML/Platform | Legal |
|----------|:---:|:---:|:---:|:---:|:---:|
| Threat model the feature | C | R | **A** | C | I |
| Guardrail spec & build | C | R | C | **A** | I |
| Evaluation & red teaming | **A** | R | C | R | I |
| Human-review policy | **A** | R | I | I | C |

### Current → future → roadmap

=== "Current state"
    LLM shipped with a system prompt and hope; no output validation; evaluation is a demo; no red-teaming.
=== "Future state"
    Input/output guardrails; grounding for factual tasks; continuous evaluation; scheduled red-teaming; human review sized to impact.
=== "Roadmap"
    **0-3 mo:** add output guardrails + PII scanning to live features. **3-9 mo:** grounding + evaluation harness. **9+ mo:** continuous red-teaming and drift monitoring.

**KPIs.** % features with output validation; grounded-answer rate; evaluation coverage; red-team findings closed; hallucination/complaint rate.

## Real enterprise & industry examples

!!! example "Indirect injection through a document"
    A support assistant summarising customer-uploaded PDFs followed instructions hidden in a malicious PDF and revealed its system prompt. The fix was not a better model but treating retrieved content as untrusted and constraining actions. {STD}

!!! example "Fluent and wrong"
    A policy chatbot confidently cited a non-existent clause. Grounding to the actual policy corpus plus a "cite-or-refuse" output guardrail cut fabricated citations sharply.

## Best practices

- Govern the envelope, not the model: input/output guardrails around whatever model you use.
- Ground factual tasks with RAG and require citations; treat ungrounded claims as suspect.
- Treat all retrieved and user content as untrusted; segregate it from instructions.
- Evaluate continuously and red-team on a schedule; one-time testing is not evidence. {PRAC}

## Anti-patterns

!!! antipattern "Prompt-only security"
    Believing a cleverly worded system prompt prevents injection. It does not; instructions and data share a channel. {STD}

!!! antipattern "Fluency mistaken for accuracy"
    Shipping ungrounded generative answers for factual tasks because they *read* well.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Prompt injection (direct/indirect) | High | High | Content segregation; output guardrails; action constraints |
| Hallucination / misinformation | High | Med | Grounding; cite-or-refuse; human review for high impact |
| Sensitive data disclosure | Med | High | Output PII/secret scanning; minimal context |
| Unvalidated output to downstream systems | Med | High | Treat output as untrusted input; validate before use |

## Implementation steps & checklist

1. Inventory LLM features and, for each, what it can read/write/do.
2. Add output guardrails (PII, secrets, ground-check) to live features first.
3. Ground factual features with RAG and require citations.
4. Segregate untrusted content from instructions.
5. Stand up an evaluation harness and a red-team cadence.

## Exercises

1. For one LLM feature, list every source of untrusted content entering its context.
2. Write three output-guardrail rules and the action each takes on failure.

## Interview questions

- Why can't prompt injection be fully solved with a better system prompt? {OPN}
- How does non-determinism change how you test and accept an AI feature?
- When does RAG reduce risk, and what new risk does it add?

## Executive talking points

- LLM risk is fluent, confident error at scale — governed by the control envelope, not model choice.
- Prompt injection is structural; we segregate untrusted content and constrain actions.
- Evaluation and red-teaming are continuous, not one-off.

## Official references

See the [References](../references.html): the OWASP Top 10 for LLM Applications (2025), the NIST Generative AI Profile, and MITRE ATLAS.

## Cross-links

- [[chap:07-01-owasp-llm-top10|OWASP Top 10 for LLM Applications]] — the enumerated vulnerabilities.
- [[chap:06-01-agentic-autonomy-gating|Autonomy gating for agentic systems]] — governing the action layer.
- [[chap:04-02-nist-ai-rmf|NIST AI RMF]] — where the GenAI Profile fits.

## Key takeaways

!!! takeaway "What to remember"
    - LLMs are **non-deterministic**, confuse **instructions with data**, **hallucinate**, and add a **retrieval/tool** surface.
    - Govern the **envelope**: guardrails, grounding, evaluation, human review sized to impact.
    - Prompt injection is structural — segregate untrusted content and constrain actions. {STD}
