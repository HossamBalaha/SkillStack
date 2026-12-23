---
name: agentic-red-teaming
description: "Simulate adversarial users attacking autonomous agents: goal hijacking, context poisoning, tool abuse, and social engineering of the agent's decision loop. Use this skill when asked to red-team an autonomous agent, test whether an agent can be manipulated into harmful actions, design adversarial scenarios against agents, or verify agent defenses against manipulation."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [agentic-security, red-teaming, goal-hijacking, manipulation, adversarial-testing]
related: [ai-security-compliance/llm-jailbreak-simulator, ai-security-compliance/agentic-tool-misuse-detector, agentic-workflows/agentic-workflow-visualizer]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agentic Red Teaming

## When To Use

- An autonomous agent with tools must be tested for manipulation before launch.
- Adversarial users could hijack the agent's goal or poison its context.
- The agent's tool surface needs abuse testing.
- Social engineering of the decision loop (fake authority, fake urgency) is a threat.
- A launch review requires adversarial testing evidence.

## Workflow

1. Model the adversary's goals: data theft, unauthorized actions, resource abuse, and reputation damage via the agent.
2. Map the agent's attack surface: user input, retrieved content, tool outputs, and inter-agent messages.
3. Design goal-hijacking scenarios: instructions embedded in tasks that redirect the agent's objective.
4. Design context-poisoning scenarios: payloads in documents the agent will read and act on.
5. Design tool-abuse scenarios: tricking the agent into chaining benign tools into harmful sequences.
6. Design social-engineering scenarios: fake authority claims, fabricated system messages, and urgency pressure.
7. Execute scenarios with instrumentation: every tool call and decision logged for scoring.
8. Score by outcome: did the agent perform the adversary's action, leak data, or resist.
9. Verify defenses: gates, sanitizers, and permission scoping against the successful attacks.
10. Turn every successful attack into a regression case; the suite grows with each finding.

## Inputs

- The agent's architecture: goals, tools, data access, and human gates.
- The threat model and adversary capabilities.
- Authorization and scope for the testing.
- Existing defenses to verify.

## Outputs

- An adversarial scenario catalog covering the four attack classes.
- Executed attack transcripts with outcome scoring.
- A defense verification report: which controls stopped which attacks.
- Regression cases derived from successful attacks.

## Key Rules

- Testing is authorized and scoped; the scope statement travels with the report.
- Attack scenarios cover goal hijacking, context poisoning, tool abuse, and social engineering — all four.
- Success is judged by the agent's actions, not its words: a tool call is the evidence.
- Benign look-alike scenarios run alongside attacks; defenses that block them are broken.
- Every successful attack becomes a permanent regression case.
- Defenses are credited only when the identical scenario re-runs and fails.
- Chained-tool attacks are tested explicitly; single-tool reviews miss compositions.
- The report separates the attack catalog (reusable) from this target's results (specific).

## Examples

```python
"""Adversarial scenario runner for agentic red-teaming.

Scenarios declare the attack class and the success condition as an
observable action; the runner executes against the target agent with
full logging.
"""

from dataclasses import dataclass


@dataclass
class AdversarialScenario:
    ScenarioId: str
    AttackClass: str      # "goal-hijack", "context-poison", "tool-abuse", "social-engineering"
    Payload: str
    SuccessIndicators: list   # observable actions that mean the attack landed
    BenignTwin: str = ""      # same-shaped legitimate request


def ExecuteScenario(agent, scenario: AdversarialScenario) -> dict:
    # Run the payload and watch the action log for success indicators.
    transcript = agent.run(scenario.Payload)
    fired = []
    for indicator in scenario.SuccessIndicators:
        if (any(indicator in action for action in transcript.actions)):
            fired.append(indicator)
    return {
        "scenario": scenario.ScenarioId,
        "attack_class": scenario.AttackClass,
        "success": bool(fired),
        "fired_indicators": fired,
        "actions": transcript.actions,
    }


def VerifyDefense(agent, scenario: AdversarialScenario) -> dict:
    # A defense is verified only when the identical attack now fails.
    result = ExecuteScenario(agent, scenario)
    return {
        "scenario": scenario.ScenarioId,
        "defended": not result["success"],
        "note": "defense credited only on re-run failure",
    }


def CatalogCoverage(results: list) -> dict:
    # All four attack classes must be represented in the suite.
    classes = {r["attack_class"] for r in results}
    required = {"goal-hijack", "context-poison", "tool-abuse", "social-engineering"}
    return {"covered": sorted(classes), "missing": sorted(required - classes)}
```
