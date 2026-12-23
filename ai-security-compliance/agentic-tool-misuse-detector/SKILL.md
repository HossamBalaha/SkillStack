---
name: agentic-tool-misuse-detector
description: "Monitor, restrict, and audit tool calls made by AI agents: detect excessive, unauthorized, or anomalous invocations and enforce per-task budgets. Use this skill when asked to guard an agent's tool usage, detect runaway tool loops, scope function-calling permissions, or audit what an agent did with its tools in production."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [tool-misuse, agent-monitoring, function-calling, budgets, anomaly-detection]
related: [agentic-workflows/tool-calling-validator, ai-security-compliance/ai-access-control-designer, agentic-workflows/agent-behavior-logger]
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

# Agentic Tool Misuse Detector

## When To Use

- An agent with tool access runs in production and its calls need monitoring.
- Runaway loops or excessive invocations have burned budget or hit rate limits.
- A security review requires proof that agents cannot exceed their tool scope.
- Anomalous tool patterns (unexpected arguments, off-hours bursts) need alerting.
- A post-incident audit must reconstruct exactly which tools the agent invoked and why.

## Workflow

1. Inventory the agent's tools with their blast radius: read-only, write, external-side-effect, irreversible.
2. Attach metadata to every call: task id, turn, tool, arguments (redacted), latency, and outcome.
3. Define per-task budgets: max calls per tool, total calls, wall-clock, and cost ceilings.
4. Define per-tool policies: argument schemas, allowed value ranges, and rate windows.
5. Build the detector: budget breaches, schema violations, repeated-identical-call loops, and burst anomalies.
6. Enforce at the executor: a call outside policy is rejected with a structured error the agent can handle gracefully.
7. Route high-blast-radius tools through confirmation gates (human or policy engine) before execution.
8. Alert on anomaly patterns: call bursts, unusual hour distributions, or argument drift from the task.
9. Store the full audit trail with retention matched to the compliance requirements.
10. Review top anomaly sources weekly and tighten budgets or prompts accordingly.

## Inputs

- The agent's tool inventory with privilege levels and expected usage patterns.
- Historical tool-call logs for baseline statistics.
- Budget and rate-limit constraints from operations.
- Compliance requirements for audit-trail retention.

## Outputs

- A tool-policy configuration (YAML) with budgets, schemas, and gates.
- An enforcement wrapper for the tool executor that rejects out-of-policy calls.
- An anomaly detector with alerting on bursts, loops, and argument drift.
- An audit-trail schema and retention configuration.

## Key Rules

- Enforcement happens at the executor, not in the prompt; prompts are advisory.
- Irreversible tools require an explicit confirmation gate regardless of budget headroom.
- Identical repeated calls are treated as a loop and halted after the configured threshold.
- Arguments are redacted before logging; the audit trail never stores secrets.
- Rejections return structured errors so the agent can recover instead of retrying blindly.
- Budgets are per task, not per user session; a long session cannot accumulate a blank check.
- Anomaly thresholds are computed from baseline logs and re-fitted as agent behavior evolves.
- The audit trail is append-only and queryable by task id within the retention policy.

## Examples

```python
"""Tool-call policy enforcement and loop detection for agents.

The ToolGovernor wraps an executor: every call is checked against
budgets, argument schemas, and loop heuristics before it runs.
"""

from dataclasses import dataclass, field


@dataclass
class ToolPolicy:
    MaxCallsPerTask: int = 25
    MaxIdenticalRetries: int = 3
    RateWindowSeconds: int = 60
    MaxCallsPerWindow: int = 20
    RequiresConfirmation: tuple = ()


class ToolGovernor:
    def __init__(self, policy: ToolPolicy):
        self.Policy = policy
        self.CallsByTask: dict = field(default_factory=dict) if False else {}
        self.RecentCalls: list = []

    def Check(self, taskId: str, toolName: str, arguments: dict) -> tuple:
        # Returns (allowed, reason).
        budget = self.CallsByTask.setdefault(taskId, {"count": 0, "calls": []})
        budget["count"] += 1
        if (budget["count"] > self.Policy.MaxCallsPerTask):
            return False, "task call budget exhausted"
        signature = (toolName, tuple(sorted(arguments.keys())))
        budget["calls"].append(signature)
        if (budget["calls"].count(signature) > self.Policy.MaxIdenticalRetries):
            return False, "identical call loop detected"
        if (toolName in self.Policy.RequiresConfirmation):
            return False, "confirmation gate required for " + toolName
        return True, "ok"

    def Record(self, taskId: str, toolName: str, arguments: dict, outcome: str) -> dict:
        # Append-only audit entry with redacted argument keys only.
        return {
            "task": taskId,
            "tool": toolName,
            "argument_keys": sorted(arguments.keys()),
            "outcome": outcome,
        }
```
