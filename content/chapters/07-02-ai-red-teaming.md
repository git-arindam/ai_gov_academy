---
title: "AI Red-Teaming"
slug: "07-02-ai-red-teaming"
part: 7
summary: "Structured adversarial testing of AI systems — how to scope, run, and operationalise red-teaming so it produces evidence regulators accept and findings engineering can fix, rather than a one-off stunt."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: medium
quiz: "07-02"
objectives:
  - "Define AI red-teaming and distinguish it from evaluation and pen-testing"
  - "Scope a red-team exercise by architecture and harm model"
  - "Operationalise findings into a fix-and-retest loop that produces evidence"
---

## Learning objectives

- Define [[red-teaming|AI red-teaming]] and distinguish it from benchmark evaluation and traditional penetration testing.
- Scope a red-team exercise around the system's architecture and its harm model.
- Turn findings into a fix-and-retest loop that produces the evidence the EU AI Act and NIST expect.

## Executive summary

Red-teaming is structured adversarial testing: deliberately trying to make an AI system misbehave — produce harmful content, leak data, be manipulated via [[prompt-injection|injection]], or take an unintended action — before an attacker or an unlucky user does. It is distinct from benchmark **evaluation** (does the system meet its quality bar on expected inputs?) and from **penetration testing** (are the surrounding systems secure?). Red-teaming targets the model's behaviour under adversarial and unexpected inputs, which non-determinism makes impossible to certify by testing alone. {OPN}

It is also increasingly an expectation rather than a nicety. The NIST Generative AI Profile treats adversarial testing as a core risk-measurement activity, and the EU AI Act's accuracy-robustness-and-cybersecurity obligation for high-risk systems is hard to evidence without it. {STD} Red-teaming is how you *measure* the risks the [[nist-ai-rmf|NIST RMF]] asks you to manage.

The failure mode is the one-off stunt: a dramatic jailbreak demo that produces headlines internally and no fixes. Red-teaming earns its keep only as a **loop** — scope by harm model, probe, triage findings by severity and reachability, fix, and retest — with results captured as evidence. Coverage should be prioritised by architecture, exactly as with the OWASP Top 10.

## Business perspective

The board question red-teaming answers is "how do we know this will not embarrass or harm us in ways we did not anticipate?" For consumer-facing generative systems the reputational tail risk is real and fast-moving, and "we tested it on the happy path" is not a defensible answer after an incident. Red-teaming converts unknown behavioural risk into a managed, evidenced backlog — and, done before launch, it is far cheaper than the incident it prevents. {OPN}

## Technical perspective

```mermaid
flowchart LR
  S[Scope: harm model +<br/>architecture] --> P[Probe: manual +<br/>automated adversarial tests]
  P --> T[Triage: severity ×<br/>reachability]
  T --> F[Fix: guardrails, prompts,<br/>permissions, model choice]
  F --> RT[Retest same vectors]
  RT --> E[Evidence: findings,<br/>fixes, residual risk]
  E --> P
```

How to scope by architecture (mirroring the [[chap:07-01-owasp-llm-top10|OWASP prioritisation]]):

- **Chat-only** → jailbreaks, harmful-content generation, sensitive-data disclosure, [[prompt-injection|direct injection]].
- **RAG** → indirect injection through retrieved content, entitlement leakage, poisoned-index behaviour.
- **Agentic** → tool misuse, [[excessive-agency|excessive agency]], injection-driven actions, multi-step manipulation.

Methods combine **manual** creativity (human red-teamers find what automated suites miss) and **automated** adversarial generation (breadth and regression coverage). Findings are triaged by severity and reachability — an exploit that requires implausible access is lower priority than one reachable by any user.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** What harms would matter most for this system? Has anyone tried to break it adversarially, or only tested the happy path? Are findings tracked and retested, or shown once? Who owns remediation? Is red-teaming scheduled or one-off?

    **Workshop.** Build the harm model for one system; run a time-boxed red-team; triage findings live; assign fixes and a retest date.

    **Deliverables.** A red-team scope and harm model; a findings register with severity/reachability; a fix-and-retest plan; an evidence pack for the EU AI Act robustness obligation.

    **PowerPoint outline.** Red-team vs. eval vs. pen-test → scope by architecture → the loop, not the stunt → evidence for regulators → cadence and ownership.

### RACI

| Activity | AI Gov Office | Product Owner | Red Team / AppSec | ML/Platform | Risk |
|----------|:---:|:---:|:---:|:---:|:---:|
| Harm model & scope | **A** | R | C | C | C |
| Run the exercise | I | C | **A** | C | I |
| Triage findings | C | R | **A** | C | C |
| Remediate | I | **A** | C | R | I |
| Evidence & cadence | **A** | R | C | I | C |

### Current → future → roadmap

=== "Current state"
    Testing covers the happy path only; occasional ad-hoc jailbreak demos; no findings register; no retest.
=== "Future state"
    Red-teaming scoped by harm model and architecture; manual + automated; findings triaged, fixed, retested; scheduled cadence; evidence retained.
=== "Roadmap"
    **0-3 mo:** harm model + first red-team on the highest-risk system. **3-9 mo:** findings register, fix-and-retest loop, automation for regression. **9+ mo:** continuous/scheduled red-teaming wired into release.

**KPIs.** Systems with a current red-team; findings by severity open/closed; mean time to remediate; % findings retested; regression coverage.

## Real enterprise & industry examples

!!! example "The stunt that changed nothing"
    A flashy internal jailbreak demo circulated widely but produced no tracked findings and no fixes. Re-framing it as a loop — register, fix, retest — turned theatre into risk reduction.

!!! example "Automated regression catches a reopened hole"
    A guardrail fix for one injection vector was silently undone by a later prompt change. An automated red-team suite in the release pipeline caught the regression before production.

## Best practices

- Scope by harm model and architecture; do not test generically.
- Combine manual creativity with automated breadth and regression.
- Triage by severity **and** reachability; fix the reachable ones first.
- Run it as a scheduled loop and retain findings as evidence. {STD}

## Anti-patterns

!!! antipattern "The one-off jailbreak stunt"
    A dramatic demo with no findings register, no owner, and no retest — attention without risk reduction.

!!! antipattern "Red-team without remediation"
    Producing a findings report that no one is accountable for fixing. Findings without an owner are just anxiety.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Unknown adversarial behaviour in production | High | High | Scheduled red-teaming scoped by harm model |
| Fixed vulnerability silently reopened | Med | High | Automated red-team regression in the pipeline |
| Findings never remediated | High | Med | Findings register with owner and retest date |
| No evidence for robustness obligation | Med | Med | Retained findings + fix-and-retest records |

## Implementation steps & checklist

1. Build a harm model for the system.
2. Scope probes by architecture (chat / RAG / agentic).
3. Run manual + automated adversarial tests.
4. Triage by severity and reachability; assign owners.
5. Fix, retest, and retain the evidence; schedule the next cycle.

## Exercises

1. Write the harm model for one AI feature: what are the top five things that must never happen?
2. Design three adversarial probes appropriate to its architecture.

## Interview questions

- How does red-teaming differ from evaluation and from penetration testing? {OPN}
- Why does non-determinism make red-teaming necessary rather than optional?
- How do you turn a red-team finding into evidence for the EU AI Act robustness obligation?

## Executive talking points

- Red-teaming converts unknown behavioural risk into a managed, evidenced backlog.
- It is a loop — scope, probe, fix, retest — not a one-off demo.
- It is how we measure the robustness the EU AI Act and NIST expect us to manage.

## Official references

See the [References](../references.html) page: the NIST Generative AI Profile (`nist-genai-profile-2024`), the OWASP Top 10 for LLM Applications 2025 (`owasp-llm-top10-2025`), OWASP agentic resources (`owasp-agentic-2026`), and MITRE ATLAS (`mitre-atlas`).

## Cross-links

- Context: [[chap:07-01-owasp-llm-top10|OWASP Top 10 for LLM Applications]].
- Measures the risks in: [[chap:05-01-llm-risk-surface|the LLM risk surface]] and [[chap:06-02-multi-agent-governance|multi-agent systems]].
- Feeds: [[chap:04-02-nist-ai-rmf|the NIST RMF]] Measure function.

## Key takeaways

!!! takeaway "What to remember"
    - Red-teaming is adversarial testing — distinct from evaluation and pen-testing — and the way you **measure** behavioural risk.
    - Scope by **harm model and architecture**; triage by **severity and reachability**.
    - Run it as a **loop with retained evidence**, not a one-off stunt. {STD}
