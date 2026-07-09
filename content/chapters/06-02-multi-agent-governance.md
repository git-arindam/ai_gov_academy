---
title: "Governing Multi-Agent Systems"
slug: "06-02-multi-agent-governance"
part: 6
summary: "When agents call other agents, risk compounds: emergent behaviour, cascading errors, unclear accountability, and inter-agent trust. Governing multi-agent systems means bounding the system, not just each agent."
reading_minutes: 13
updated: "2026-07-08"
status: published
volatility: medium
quiz: "06-02"
objectives:
  - "Identify the risks that emerge specifically from agents interacting with agents"
  - "Assign accountability in a system with no single decision-maker"
  - "Apply containment patterns: bounded orchestration, trust boundaries, circuit breakers"
---

## Learning objectives

- Identify the risks that emerge specifically when a [[multi-agent-system|multi-agent system]] composes multiple [[ai-agent|agents]].
- Assign accountability when no single agent makes the decision.
- Apply containment patterns — bounded orchestration, inter-agent trust boundaries, and circuit breakers — on top of single-agent [[autonomy-gating|autonomy gating]].

## Executive summary

A single agent's risk is [[excessive-agency|excessive agency]] — governed by least privilege and [[autonomy-gating|autonomy gating]] (see the previous chapter). A *multi-agent* system adds a distinct layer of risk that does not exist for any agent alone: behaviour emerges from interaction. Agents delegating to agents can cascade a single error across steps, amplify each other's mistakes, loop unboundedly, and diffuse accountability until no one owns the outcome.

The governance principle is that you must bound the **system**, not merely each agent. Every agent can be individually well-gated and the composition still fail — an orchestrator that fans work out to sub-agents can consume unbounded resources; a sub-agent compromised by [[prompt-injection|injection]] can feed poisoned instructions to its peers; a chain of "reasonable" delegations can end in an irreversible action no human ever saw. OWASP's agentic-security work catalogues these interaction hazards. {STD}

Containment rests on three additions: **bounded orchestration** (limits on depth, breadth, iterations, and spend), **inter-agent trust boundaries** (an agent treats another agent's output as untrusted input), and **circuit breakers** (automatic halts on anomalous loops or cost). Above all, one named human owner is accountable for the system as a whole, however many agents it contains.

## Business perspective

Multi-agent systems are sold on autonomy: describe a goal, let a team of agents figure out the steps. That is exactly what makes them hard to govern — the value proposition is the reduction of human checkpoints. Executives should treat a multi-agent deployment as a step-change in risk appetite, not an incremental feature, and require that the system have a single accountable owner, a bounded operating envelope, and a kill switch before it touches anything irreversible. {OPN}

## Technical perspective

```mermaid
flowchart TD
  O[Orchestrator agent] --> A1[Sub-agent A]
  O --> A2[Sub-agent B]
  A1 --> T1{Trust boundary:<br/>peer output = untrusted}
  A2 --> T1
  T1 --> ACT[Proposed action]
  ACT --> CB{Circuit breaker:<br/>depth / loops / spend within bounds?}
  CB -- exceeded --> HALT[Halt + escalate to human]
  CB -- within --> GATE{Irreversible / high blast radius?}
  GATE -- yes --> H[Human confirmation]
  GATE -- no --> EXEC[Execute + log with full trace]
  H --> EXEC
```

Controls that are specific to the multi-agent case:

- **Bounded orchestration.** Cap recursion depth, fan-out breadth, iteration count, wall-clock time, and cumulative spend. Unbounded orchestration is the multi-agent form of OWASP's unbounded consumption. {STD}
- **Inter-agent trust boundaries.** An agent must treat another agent's output as untrusted input — validate it, don't obey it — so a compromised agent cannot command its peers.
- **Circuit breakers.** Detect anomalous loops, runaway cost, or repeated failures and halt the system, escalating to a human.
- **End-to-end trace and attribution.** Log the full delegation chain so any action is attributable to the originating request and the responsible owner.

## Consulting perspective

!!! consultant "What a Big 4 team does"
    **Discovery questions.** How many agents, and who orchestrates them? What bounds exist on depth, breadth, iterations, and spend? Does any agent trust another's output as instructions? Is there a system-level kill switch? Who is the single accountable owner? Can you reconstruct the full trace of a given action?

    **Workshop.** Map the agent topology; inject a fault in one sub-agent and trace how far it propagates; test whether the circuit breaker fires.

    **Deliverables.** An agent-topology and trust-boundary map; a bounded-orchestration policy; a circuit-breaker and kill-switch specification; a system-level accountability assignment.

    **PowerPoint outline.** Single-agent vs. system risk → emergent hazards → containment patterns → accountability → roadmap to bounded autonomy.

### RACI

| Activity | AI Gov Office | System Owner | Platform Eng | Security | Risk |
|----------|:---:|:---:|:---:|:---:|:---:|
| System-level accountability | **A** | R | I | I | C |
| Bounded-orchestration policy | **A** | R | R | C | C |
| Inter-agent trust boundaries | C | R | **A** | R | I |
| Circuit breakers & kill switch | C | R | **A** | C | C |
| End-to-end trace/attribution | C | R | **A** | C | I |

### Current → future → roadmap

=== "Current state"
    Agents chained for capability with no system-level bounds; peer output trusted; no circuit breaker; accountability diffused; traces partial.
=== "Future state"
    Bounded orchestration; inter-agent trust boundaries; circuit breakers and a kill switch; one accountable system owner; full end-to-end traces.
=== "Roadmap"
    **0-3 mo:** assign a system owner; add spend/iteration bounds and a kill switch. **3-9 mo:** trust boundaries and circuit breakers. **9+ mo:** anomaly-based loop detection and full trace analytics.

**KPIs.** % multi-agent systems with a named owner; systems with enforced bounds and a kill switch; circuit-breaker activations reviewed; % actions with a complete delegation trace.

## Real enterprise & industry examples

!!! example "The loop that spent the budget"
    Two agents delegated a task back and forth, each judging the other's output insufficient, until the orchestration consumed a large cloud bill overnight. A spend/iteration circuit breaker would have halted it in minutes.

!!! example "Poison passed down the chain"
    A retrieval sub-agent ingested an injection payload and passed it as an "instruction" to an action sub-agent. An inter-agent trust boundary — validating rather than obeying peer output — contained it. {STD}

## Best practices

- Bound the system: depth, breadth, iterations, time, and spend.
- Make every agent treat peer output as untrusted input.
- Install circuit breakers and a system-level kill switch before any irreversible capability.
- Assign one accountable human owner for the whole system.

## Anti-patterns

!!! antipattern "Sum-of-safe-parts fallacy"
    Assuming that because each agent is individually gated, the composition is safe. Emergent behaviour is a property of the system, not the parts.

!!! antipattern "Ownerless swarm"
    A multi-agent system with no single accountable human — so when it errs, there is no one to answer for it.

## Risk analysis & governance controls

| Risk | Likelihood | Impact | Control |
|------|:---:|:---:|---------|
| Unbounded orchestration / runaway cost | Med | High | Bounds + spend circuit breaker |
| Cascading error across agents | Med | High | Inter-agent validation; circuit breakers |
| Injection propagated between agents | Med | High | Trust boundaries; untrusted-content handling |
| Diffuse accountability | High | Med | Single named system owner; full trace |

## Implementation steps & checklist

1. Assign one accountable owner for the whole system.
2. Set bounds on depth, breadth, iterations, time, and spend.
3. Enforce inter-agent trust boundaries (validate peer output).
4. Install circuit breakers and a kill switch.
5. Log the full delegation trace for every action.

## Exercises

1. Draw your agent topology and mark every point where one agent trusts another's output.
2. Define the circuit-breaker thresholds (loops, spend, time) for one multi-agent workflow.

## Interview questions

- What risk exists in a multi-agent system that does not exist for any single agent? {OPN}
- How do you assign accountability when no single agent makes the decision?
- What is an inter-agent trust boundary and why does it matter?

## Executive talking points

- Multi-agent systems add emergent, system-level risk beyond any single agent — govern the system, not just the parts.
- Require bounds, circuit breakers, a kill switch, and one accountable owner before irreversible capability.
- Treat a multi-agent deployment as a change in risk appetite, not an incremental feature.

## Official references

See the [References](../references.html) page: OWASP GenAI Security Project agentic resources (`owasp-agentic-2026`), the OWASP Top 10 for LLM Applications 2025 (`owasp-llm-top10-2025`), and MITRE ATLAS (`mitre-atlas`).

## Cross-links

- Builds on: [[chap:06-01-agentic-autonomy-gating|Autonomy gating for agentic systems]].
- Security: [[chap:07-01-owasp-llm-top10|OWASP Top 10 for LLM Applications]].
- Architecture: [[chap:08-01-governance-reference-architecture|Governance reference architecture]].

## Key takeaways

!!! takeaway "What to remember"
    - Multi-agent risk is **emergent** — bound the system, not just each agent.
    - Add **bounded orchestration, inter-agent trust boundaries, and circuit breakers** on top of single-agent gating.
    - Every multi-agent system needs **one accountable human owner** and a **kill switch**.
