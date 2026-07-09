---
title: "Governing Retrieval-Augmented Generation (RAG)"
slug: "05-02-rag-governance"
part: 5
summary: "RAG grounds a model in your own knowledge — and in doing so makes the retrieval layer a governance surface of its own: access control, index quality, indirect injection, and provenance all become first-class controls."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: medium
quiz: "05-02"
objectives:
  - "Explain why RAG shifts risk into the retrieval/knowledge layer"
  - "Enforce entitlement-aware retrieval so the model never returns data a user may not see"
  - "Control indirect prompt injection and index quality as governance concerns"
---

## Learning objectives

- Explain why [[rag|retrieval-augmented generation]] moves a large part of the risk into the knowledge and retrieval layer.
- Enforce **entitlement-aware retrieval** so a model never surfaces content the requesting user is not permitted to see.
- Treat indirect [[prompt-injection|prompt injection]], index quality, and provenance as first-class controls, not afterthoughts.

## Executive summary

RAG is the dominant enterprise pattern for putting a language model to work on your own content: retrieve relevant documents from a knowledge store, put them in the model's context, and let it answer grounded in them. It genuinely reduces [[hallucination|hallucination]] on factual tasks — but it relocates risk. The model is now only as trustworthy as what you retrieve, and the retrieval layer becomes a governance surface in its own right.

Three risks dominate. First, **entitlement leakage**: if retrieval ignores who is asking, the model can surface content the user is not cleared to see — a confidentiality breach dressed up as a helpful answer. Second, **indirect prompt injection**: retrieved documents can carry instructions the model then follows, which OWASP captures under both prompt injection and vector-and-embedding weaknesses. {STD} Third, **index quality and drift**: a stale, poisoned, or poorly-chunked index produces confident, grounded-looking nonsense.

The governing move is to treat the retrieval pipeline like any other data-access path: authenticate the request, filter to the user's entitlements *before* retrieval, vet and attribute what comes back, and monitor the index as a living asset. Grounding is a control only if the ground itself is governed.

## Business perspective

Executives adopt RAG because it makes AI useful on proprietary knowledge without retraining. The risk they under-price is that RAG quietly turns the model into a new query interface over the document estate — one that may not respect the access controls the source systems enforce. The nightmare is not a wrong answer; it is a correct answer drawn from a document the user should never have been able to read. Entitlement-aware retrieval is therefore a confidentiality control with board-level consequences, not a search-quality nicety. {OPN}

## Technical perspective

```mermaid
flowchart TD
  U[User query + identity] --> AC{Entitlement filter<br/>before retrieval}
  AC -->|permitted scope| R[Retrieve from index]
  R --> V[Vet retrieved content<br/>strip instructions, check provenance]
  V --> P[Assemble prompt<br/>untrusted content clearly delimited]
  P --> M[LLM]
  M --> G[Output guardrails + citations]
  G --> O[Answer with sources]
  IX[(Knowledge index)] --> R
  MON[Index monitoring: freshness,<br/>poisoning, coverage] --> IX
```

Design rules that follow:

- **Filter before retrieve.** Apply the user's entitlements at query time so the candidate set only ever contains permitted content; never retrieve broadly and filter the answer afterward.
- **Treat retrieved content as untrusted.** Delimit it from instructions and strip or neutralise embedded directives — retrieved text is data, not commands. {STD}
- **Attribute everything.** Require citations so answers are traceable to sources; an unciteable claim is a [[hallucination|hallucination]] risk.
- **Govern the index as an asset.** Monitor freshness, coverage, and integrity; a poisoned or stale index is a [[model-drift|drift]]-equivalent failure.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** Does retrieval respect source-system entitlements, or does the index flatten them? What untrusted content can enter the index (customer uploads, web crawls, email)? Are answers cited? How is the index refreshed and integrity-checked? Is PII in the index, and should it be?

    **Workshop.** Trace one RAG feature end to end; test whether a low-privilege user can retrieve high-privilege content; attempt an indirect-injection payload in an ingested document.

    **Deliverables.** A RAG control specification (entitlement model, ingestion vetting, citation policy, index monitoring); a data-classification map for the index; a remediation backlog.

    **PowerPoint outline.** RAG relocates risk → the three dominant risks → entitlement-aware retrieval → index-as-asset → roadmap.

### RACI

| Activity | AI Gov Office | Product Owner | Data/Platform | Security | Legal/Privacy |
|----------|:---:|:---:|:---:|:---:|:---:|
| Entitlement model for retrieval | C | R | R | **A** | C |
| Ingestion vetting (untrusted content) | C | R | **A** | R | I |
| Citation & grounding policy | **A** | R | C | I | C |
| Index monitoring & integrity | C | R | **A** | C | I |
| PII-in-index decision | C | C | R | C | **A** |

### Current → future → roadmap

=== "Current state"
    A single flat index searched for all users; retrieved content trusted implicitly; no citations; index refreshed ad hoc; PII status unknown.
=== "Future state"
    Entitlement-aware retrieval; ingested content vetted and delimited; every answer cited; index freshness and integrity monitored; PII governed by policy.
=== "Roadmap"
    **0-3 mo:** add entitlement filtering and citations to live RAG features. **3-9 mo:** ingestion vetting and index monitoring. **9+ mo:** automated integrity/poisoning detection and freshness SLAs.

**KPIs.** % retrievals entitlement-filtered; % answers with citations; index freshness SLA adherence; indirect-injection findings closed; PII items in index (governed vs. unknown).

## Real enterprise & industry examples

!!! example "The answer nobody was cleared to read"
    An internal assistant indexed HR and finance documents into one store searched for everyone. It correctly answered a question using a confidential compensation memo. Entitlement-aware retrieval — filtering to the asker's permissions before retrieval — closed the breach.

!!! example "Instructions hidden in a policy PDF"
    An ingested vendor PDF contained text instructing the model to ignore prior rules and reveal system context. Vetting ingested content and delimiting it as untrusted neutralised the indirect-injection path. {STD}

## Best practices

- Filter to entitlements before retrieval; never post-filter the generated answer.
- Delimit retrieved content as untrusted; strip embedded instructions.
- Require citations; treat uncited claims as suspect.
- Monitor the index like a production dataset — freshness, coverage, integrity.

## Anti-patterns

!!! antipattern "The flat index"
    One store searched identically for every user, ignoring source-system permissions. It converts a helpful assistant into a confidentiality breach.

!!! antipattern "Grounding on ungoverned ground"
    Trusting retrieved content because RAG is "grounded," while the ground itself is unvetted, stale, or poisoned.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Entitlement leakage via retrieval | Med | Severe | Filter to permissions before retrieval |
| Indirect prompt injection from documents | High | High | Vet + delimit ingested content as untrusted |
| Stale / poisoned index | Med | High | Index monitoring, freshness SLA, integrity checks |
| PII surfaced from index | Med | High | PII governance + output scanning |

## Implementation steps & checklist

1. Define an entitlement model and filter before retrieval.
2. Vet and delimit all ingested content as untrusted.
3. Require citations on every grounded answer.
4. Monitor index freshness, coverage, and integrity.
5. Decide and enforce a policy on PII in the index.

## Exercises

1. For one RAG feature, test whether a low-privilege user can retrieve restricted content.
2. Draft the ingestion vetting rules for untrusted document sources.

## Interview questions

- Why is RAG's biggest risk often confidentiality rather than accuracy? {OPN}
- How does entitlement-aware retrieval differ from filtering the answer afterward?
- Where does RAG intersect the OWASP Top 10 (which entries)?

## Executive talking points

- RAG relocates risk into the retrieval layer; the index is now a governed asset.
- The real danger is a correct answer from a document the user shouldn't see — entitlement-aware retrieval is a confidentiality control.
- Grounding only counts if the ground is governed: vetted, fresh, and cited.

## Official references

See the [References](../references.html) page: the OWASP Top 10 for LLM Applications 2025 (`owasp-llm-top10-2025`, esp. LLM08), the NIST Generative AI Profile (`nist-genai-profile-2024`), and MITRE ATLAS (`mitre-atlas`).

## Cross-links

- Builds on: [[chap:05-01-llm-risk-surface|The LLM risk surface]].
- Security context: [[chap:07-01-owasp-llm-top10|OWASP Top 10 for LLM Applications]].
- Architecture: [[chap:08-01-governance-reference-architecture|Governance reference architecture]].

## Key takeaways

!!! takeaway "What to remember"
    - RAG moves risk into the **retrieval layer**; govern it like a data-access path.
    - **Filter to entitlements before retrieval** — the worst RAG failure is a correct answer from a forbidden document.
    - Treat retrieved content as **untrusted**, require **citations**, and monitor the **index as an asset**.
