---
name: agent-cost-tracker
description: "Monitor and attribute API and compute costs to specific agent workflows, steps, and tasks with budgets and anomaly alerts. Use this skill when asked to track agent costs, attribute spend per workflow or customer, set cost budgets per task, or alert on runaway agent spending."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [cost-tracking, attribution, budgets, anomaly-alerts, unit-economics]
related: [llmops-production/llm-cost-optimizer, agentic-workflows/agent-behavior-logger, llmops-production/llm-observability-setup]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agent Cost Tracker

## When To Use

- Agent spending must be attributed to workflows, customers, or tasks.
- Runaway agents burn budget before anyone notices.
- Unit economics per task or per customer need computing.
- Cost budgets per workflow need enforcement, not just reporting.
- Cost anomalies (spikes, drifts) need alerting.

## Workflow

1. Instrument cost at the source: every model and tool call logs its token and compute cost with the task id.
2. Attribute costs along the hierarchy: call, step, workflow, task, and customer.
3. Compute unit economics: cost per completed task, per successful task, and per customer.
4. Set budgets per workflow with soft (alert) and hard (stop) thresholds.
5. Detect runaway conditions: step count and cost exceeding historical percentiles for the task class.
6. Alert on anomalies with the workflow, task, and the top cost drivers attached.
7. Report efficiency alongside spend: cost per success, not just cost.
8. Charge back or report per customer where multi-tenant.
9. Review weekly: top workflows by cost, trend changes, and budget breaches.
10. Feed the numbers into optimization: the most expensive workflow gets the next improvement effort.

## Inputs

- Telemetry with per-call costs and task identifiers.
- Pricing per model and tool.
- Budget thresholds per workflow.
- Customer or tenant mapping where relevant.

## Outputs

- Cost attribution reports per workflow, task, and customer.
- Unit-economics metrics: cost per completed and per successful task.
- Budget enforcement with soft and hard thresholds.
- Anomaly alerts with runaway detection.

## Key Rules

- Every cost record carries its task id; unattributed spend is a defect.
- Cost per success is the efficiency metric; raw spend hides failing expensive workflows.
- Hard budget stops are safe: the agent pauses and reports, not half-executes.
- Runaway detection uses historical percentiles per task class, not global averages.
- Alerts include the top cost drivers — a number without a cause is noise.
- Pricing changes re-baseline the cost model on the day they land.
- Chargeback reporting is reconciled against provider invoices monthly.
- The most expensive workflow gets a standing review item, every week.

## Examples

```python
"""Cost attribution and runaway detection for agent workflows.

Calls roll up along the task hierarchy; runaway detection compares
against per-class historical percentiles.
"""

from dataclasses import dataclass
import statistics


@dataclass
class CostedCall:
    TaskId: str
    Workflow: str
    Step: str
    CustomerId: str
    CostUsd: float
    Tokens: int


def AttributeByWorkflow(calls: list) -> dict:
    # Roll costs up to the workflow level.
    totals: dict = {}
    for call in calls:
        bucket = totals.setdefault(call.Workflow, {"cost": 0.0, "calls": 0, "tasks": set()})
        bucket["cost"] += call.CostUsd
        bucket["calls"] += 1
        bucket["tasks"].add(call.TaskId)
    return {wf: {"cost_usd": round(b["cost"], 4), "calls": b["calls"],
                 "tasks": len(b["tasks"])} for wf, b in totals.items()}


def CostPerSuccess(calls: list, successfulTasks: set) -> dict:
    # Efficiency: spend divided by tasks that actually succeeded.
    totalCost = sum(c.CostUsd for c in calls)
    tasks = {c.TaskId for c in calls}
    successes = tasks & successfulTasks
    return {
        "total_cost_usd": round(totalCost, 4),
        "tasks": len(tasks),
        "successful_tasks": len(successes),
        "cost_per_success_usd": round(totalCost / max(len(successes), 1), 4),
    }


def DetectRunaway(calls: list, historyByClass: dict, multiplier: float = 3.0) -> list:
    # Flag tasks costing multiples of their class's historical p95.
    byTask: dict = {}
    for call in calls:
        byTask[call.TaskId] = byTask.get(call.TaskId, 0.0) + call.CostUsd
    flagged = []
    for taskId, cost in byTask.items():
        baseline = historyByClass.get(taskId.split("-")[0], [])
        if (len(baseline) < 10):
            continue
        p95 = statistics.quantiles(baseline, n=20)[18]
        if (cost > multiplier * p95):
            flagged.append({"task": taskId, "cost_usd": round(cost, 4),
                            "p95_baseline": round(p95, 4)})
    return flagged
```
