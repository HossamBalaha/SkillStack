---
name: agent-evaluation-framework
description: "Measure agent success rates and goal completion in sandboxed environments: task-level scoring, trajectory analysis, and environment benchmarks. Use this skill when asked to evaluate agent performance, score task completion, compare agent frameworks, analyze agent trajectories, or build agent benchmarks."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [agent-evaluation, task-completion, benchmarks, trajectory-analysis, sandboxing]
related: [agentic-workflows/agent-behavior-logger, llmops-production/llm-evaluation-harness, software-testing-qa/qa-automation-architect]
prerequisites: []
outputs: [python, json, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agent Evaluation Framework

## When To Use

- An agent's task success rate must be measured, not eyeballed.
- Two agent designs must be compared on the same tasks.
- Trajectories need analysis: where do agents waste steps or fail.
- A benchmark suite for agent capabilities is being built.
- Regressions from prompt or tool changes need catching in CI.

## Workflow

1. Define the task suite: representative tasks with verifiable end states, difficulty-labeled.
2. Build sandboxed environments per task: the agent acts on a real but isolated state.
3. Score task completion by the end state, not by trajectory plausibility — the world changed or it did not.
4. Record full trajectories: steps, tool calls, observations, and token usage.
5. Compute efficiency metrics: steps to success, tool calls wasted, and cost per task.
6. Analyze failure modes from trajectories: loops, premature giving-up, wrong-tool selection.
7. Run each task multiple times; agent variance is real and must be reported.
8. Compare designs on identical tasks and seeds; mixed suites produce folklore.
9. Track the suite in CI: agent-affecting changes re-run it automatically.
10. Retire solved tasks and add harder ones; a benchmark everyone passes measures nothing.

## Inputs

- The agent system and its task domain.
- Sandbox infrastructure (or the budget to build it).
- Historical trajectories if available.
- The comparison baseline.

## Outputs

- A task suite with verifiable end states and difficulty labels.
- Sandboxed environments per task.
- Success, efficiency, and variance metrics per run.
- Trajectory-based failure analysis with mode taxonomy.

## Key Rules

- Success is measured in the world state, not in the agent's confidence.
- Every task has a machine-checkable end state; 'looks right' is not a score.
- Multiple runs per task; variance is reported next to the mean.
- Trajectories are recorded in full — failure analysis without trajectories is guesswork.
- Comparisons run on identical tasks and seeds.
- Cost per task (tokens, tool calls, wall clock) is a first-class metric.
- Solved tasks retire; the suite evolves or it rots.
- Failure modes get a taxonomy; recurring modes direct engineering.

## Examples

```python
"""Task-level scoring and trajectory analysis for agents.

VerifyEndState checks the world, not the words; TrajectoryStats
computes efficiency; FailureMode classifies what went wrong.
"""

from dataclasses import dataclass


@dataclass
class TaskResult:
    TaskId: str
    Success: bool
    Steps: int
    ToolCalls: int
    TokensUsed: int
    WallClockSeconds: float
    EndStateChecks: dict


def VerifyEndState(checks: dict) -> bool:
    # Every check on the world state must pass.
    return all(checks.values())


def TrajectoryStats(results: list) -> dict:
    # Aggregate success and efficiency with variance.
    if (not results):
        return {}
    successes = [r for r in results if (r.Success)]
    return {
        "tasks": len(results),
        "success_rate": round(len(successes) / len(results), 3),
        "mean_steps_success": round(sum(r.Steps for r in successes) / max(len(successes), 1), 1),
        "mean_tokens": round(sum(r.TokensUsed for r in results) / len(results), 0),
        "mean_wall_seconds": round(sum(r.WallClockSeconds for r in results) / len(results), 1),
    }


def FailureMode(trajectory: list) -> str:
    # Classify how it went wrong from the step sequence.
    toolCalls = [s for s in trajectory if (s.get("type") == "tool_call")]
    repeated = len(toolCalls) - len({(c["tool"], str(sorted(c.get("arguments", {})))) for c in toolCalls})
    if (repeated > 3):
        return "loop"
    if (any(s.get("type") == "give_up" for s in trajectory)):
        return "premature-give-up"
    if (trajectory and trajectory[-1].get("type") == "final_answer" and not trajectory[-1].get("verified", False)):
        return "wrong-tool-selection"
    return "unclassified"


def CompareRuns(baseline: dict, candidate: dict) -> dict:
    # Delta report on the identical task suite.
    return {
        "success_rate_delta": round(candidate["success_rate"] - baseline["success_rate"], 3),
        "steps_delta": round(candidate.get("mean_steps_success", 0) - baseline.get("mean_steps_success", 0), 1),
        "tokens_delta": round(candidate.get("mean_tokens", 0) - baseline.get("mean_tokens", 0), 0),
    }
```
