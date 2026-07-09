---
title: "A Working Taxonomy of AI for Governance"
slug: "01-02-taxonomy-of-ai"
part: 1
summary: "A governance-oriented taxonomy that separates the distinctions regulators actually care about — capability, autonomy, and generality — from the technical distinctions that rarely change your obligations."
reading_minutes: 11
updated: "2026-07-08"
status: published
volatility: low
quiz: "01-02"
objectives:
  - "Distinguish the AI categories that change governance obligations from those that do not"
  - "Place a system on the capability, generality, and autonomy axes"
  - "Explain why 'is it AI?' is the wrong first question"
---

## Learning objectives

- Distinguish the distinctions that change your obligations (generality, autonomy, use context) from those that rarely do (algorithm family).
- Place any system on three governance-relevant axes.
- Explain why "is it AI?" matters less than "what can it do, and where."

## Executive summary

Governance does not care whether a system is a gradient-boosted tree or a transformer; it cares what the system can do, how autonomously, and in what context. {OPN} A useful taxonomy therefore sorts AI along axes that move obligations: **generality** (narrow vs general-purpose), **autonomy** (assistive vs agentic), and **use context** (which maps to [[risk-tiering|risk tier]]).

The [[ai-system|regulatory definition]] of an AI system is deliberately broad and technology-neutral, so the first governance question is never "is it AI?" but "does this use fall under a controlled category?" A spam filter and a credit model may share an algorithm; only one is high-risk, and the difference is context, not code. {REG}

This chapter gives the vocabulary — [[foundation-model|foundation models]], [[gpai|GPAI]], [[ai-agent|agents]] — used throughout the handbook, and warns against taxonomies that sort by technique rather than by consequence.

## Business perspective

A taxonomy that sorts by consequence lets leaders allocate scrutiny where harm concentrates. The board question is "how many of our systems are general-purpose or agentic, and how many touch a regulated use?" — because those two axes predict cost and exposure far better than a count of "ML projects." {OPN}

## Technical perspective

Three axes, each of which shifts obligations:

```mermaid
flowchart TD
  S[Any AI system] --> G{Generality?}
  G -->|Narrow, single task| N[Narrow AI]
  G -->|Broad, adaptable| F[Foundation / GPAI model]
  S --> A{Autonomy?}
  A -->|Produces output for a human| AS[Assistive]
  A -->|Plans and acts via tools| AG[Agentic]
  S --> U{Use context?}
  U --> RT[Risk tier per EU AI Act]
```

| Axis | Values | Why it changes obligations |
|------|--------|-----------------------------|
| Generality | Narrow ↔ [[foundation-model\|foundation]]/[[gpai\|GPAI]] | GPAI carries its own obligation track and [[systemic-risk\|systemic-risk]] tier {REG} |
| Autonomy | Assistive ↔ [[ai-agent\|agentic]] | Autonomy drives [[excessive-agency\|excessive-agency]] risk and oversight design {STD} |
| Use context | Minimal ↔ high-risk | Determines EU AI Act tier and India SDF duties {REG} |

Algorithm family (rules, classical ML, deep learning, LLM) is useful for *engineering* but rarely changes *obligations* on its own — it matters only insofar as it affects explainability and robustness.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery.** For each system: narrow or general? assistive or agentic? which use context? built or bought?
    **Deliverable.** A portfolio scatter on the generality × autonomy plane, shaded by risk tier — an instantly legible exposure map.
    **PPT outline.** Why technique is the wrong lens → the three axes → portfolio scatter → where to concentrate governance.

### RACI

| Activity | AI Gov Office | Architecture | Business |
|----------|:---:|:---:|:---:|
| Classify system on the three axes | **A** | R | C |
| Maintain the portfolio map | **A** | C | I |

### Current → future → roadmap

=== "Current"
    Systems counted by technology or team; no consistent classification.
=== "Future"
    Every system tagged on three axes at intake; portfolio map maintained.
=== "Roadmap"
    0–3 mo: define axes and tag top systems. 3–12 mo: fold tagging into intake. 12+ mo: automate from the model registry.

**KPIs.** % of systems classified on all three axes; share of portfolio that is agentic or GPAI-based. {PRAC}

## Real enterprise & industry examples

!!! example "Same model, two obligations"
    An enterprise uses one foundation model behind both an internal writing assistant (assistive, minimal-risk) and a customer-eligibility tool (assistive, high-risk). Same technology; different tier, different duties. Classify the *use*, not the model.

## Best practices

- Classify by consequence (autonomy, generality, context), not by algorithm. {OPN}
- Track GPAI dependence explicitly — it determines whether you are a downstream deployer or a provider. {REG}

## Anti-patterns

!!! antipattern "Technique-sorted inventories"
    Grouping the AI portfolio by "deep learning vs classical ML." It looks rigorous and tells you almost nothing about risk.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Under-scoping an agentic system | Med | High | Autonomy axis flagged at intake |
| Missing GPAI provider status | Med | High | Generality axis + contract review |

## Implementation steps & checklist

1. Adopt the three axes as intake fields.
2. Tag the existing portfolio.
3. Produce the generality × autonomy scatter.

## Exercises

1. Plot five of your systems on the generality × autonomy plane and shade by risk tier.

## Interview questions

- Why is algorithm family a poor basis for governance classification? {OPN}
- How does the autonomy axis connect to OWASP's excessive-agency risk?

## Executive talking points

- Sort AI by what it can do and where, not by how it was built.
- Generality and autonomy are the two axes that predict cost and exposure.

## Official references

See the References page; the EU AI Act's technology-neutral definition underpins this chapter.

## Cross-links

- Previous: [[chap:01-01-ai-systems-lifecycle|The AI system lifecycle]]
- Next: [[chap:02-01-responsible-ai-principles|Responsible AI principles]]
- [[chap:06-01-agentic-autonomy-gating|Autonomy gating]] builds on the autonomy axis.

## Key takeaways

!!! takeaway "What to remember"
    - Governance sorts AI by generality, autonomy, and use context — not technique.
    - "Is it AI?" is the wrong first question; "what can it do, and where?" is right.
    - The same model can sit in different risk tiers depending on the use.
