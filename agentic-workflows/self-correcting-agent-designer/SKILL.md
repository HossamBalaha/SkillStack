---
name: self-correcting-agent-designer
description: "Implement reflection loops where agents critique and revise their own outputs with verification gates that stop infinite revision cycles. Use this skill when asked to make an agent self-correcting, add reflection and revision loops, verify agent outputs automatically, or stop agents from endlessly rewriting without improving."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [self-correction, reflection, verification-gates, revision-loops, quality]
related: [agentic-workflows/agent-evaluation-framework, agentic-workflows/agent-fallback-designer, ai-output-judgement/consistency-checker]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Self-Correcting Agent Designer

## When To Use

- Agent outputs need a quality pass before delivery.
- Self-critique loops are planned but must not spiral.
- Verification must be objective — the agent grading its own homework is not enough.
- Revision cycles waste tokens without measurable improvement.
- A rubric-based reflection loop needs designing.

## Workflow

1. Define the verification gate: objective checks (tests, schemas, tool verification) run before any self-critique.
2. Separate the actor and the critic: the critique uses a rubric with named dimensions, not a general 'is this good'.
3. Bound the loop: maximum revision rounds with a default exit on no measurable improvement.
4. Require delta evidence: each revision must fix named issues from the critique; otherwise it reverts.
5. Keep the best version: revisions win only when the verification score improves; otherwise the earlier version ships.
6. Feed critiques to the eval set: recurring weaknesses become training or prompt fixes.
7. Cost the loop: reflection doubles tokens; apply it where quality failures are expensive.
8. Log every round: the critique, the change, and the score delta — the loop's history is auditable.
9. Escalate when stuck: after the round limit, the task routes to a stronger model or a human.
10. Measure the loop itself: how often do revisions improve, and by how much — loops that never help are deleted.

## Inputs

- The task type and its verifiable quality criteria.
- The verification mechanisms available (tests, schemas, tools, judges).
- The token budget for reflection.
- The escalation path when the loop gives up.

## Outputs

- A reflection loop design with rubric, round limits, and improvement gating.
- An objective verification gate preceding self-critique.
- Round-by-round logging for audit and analysis.
- Loop effectiveness metrics (improvement rate, cost per gain).

## Key Rules

- Objective verification runs before self-critique; the rubric critiques what the checks cannot see.
- Rounds are bounded; a loop without a limit is a cost incident.
- Every revision cites the issue it fixes; untargeted rewrites are reverted.
- The best-scoring version ships, not the last one.
- Actor and critic are separate passes with separate prompts.
- Loop effectiveness is measured; loops that never improve are removed.
- Stuck tasks escalate — stronger model or human — instead of circling.
- Reflection runs where quality failure is expensive; cheap tasks skip the loop.

## Examples

```python
"""A bounded self-correction loop with improvement gating.

The critic scores against a rubric; revisions ship only when the
verification score improves; the loop exits on the round limit or
the no-improvement rule.
"""

from dataclasses import dataclass


RUBRIC_DIMENSIONS = ["correctness", "completeness", "format_conformance", "clarity"]


@dataclass
class RoundRecord:
    Round: int
    Critique: list          # named issues found
    Changes: list           # issues addressed
    Scores: dict
    Action: str             # "revise", "accept", "revert", "escalate"


def ObjectiveGate(output: str, checks: list) -> list:
    # Run the objective checks first; failures block self-critique.
    return [check["name"] for check in checks if (not check["verify"](output))]


def ShouldRevise(scores: dict, previousBest: dict, minGain: float = 0.05) -> bool:
    # Revision continues only with measurable improvement headroom.
    current = sum(scores.values()) / max(len(scores), 1)
    best = sum(previousBest.values()) / max(len(previousBest), 1)
    return (best - current) >= minGain


def RunLoop(initialOutput: str, verifier, critic, reviser, maxRounds: int = 3) -> dict:
    # The bounded reflection loop with best-version retention.
    best = initialOutput
    bestScores = verifier(initialOutput)
    history = []
    for roundIndex in range(1, maxRounds + 1):
        critique = critic(best)
        if (not critique):
            history.append(RoundRecord(roundIndex, [], [], bestScores, "accept"))
            break
        revised = reviser(best, critique)
        revisedScores = verifier(revised)
        revisedMean = sum(revisedScores.values()) / max(len(revisedScores), 1)
        bestMean = sum(bestScores.values()) / max(len(bestScores), 1)
        if (revisedMean > bestMean):
            best, bestScores = revised, revisedScores
            history.append(RoundRecord(roundIndex, critique, critique, revisedScores, "revise"))
        else:
            history.append(RoundRecord(roundIndex, critique, [], revisedScores, "revert"))
            break
    else:
        history.append(RoundRecord(maxRounds, [], [], bestScores, "escalate"))
    return {"output": best, "scores": bestScores, "history": history}
```
