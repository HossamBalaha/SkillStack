---
name: data-pipeline-orchestrator
description: "Manage complex data pipeline DAGs with dependency resolution, retry policies, backfills, and SLA tracking in Airflow-style orchestrators. Use this skill when asked to design a pipeline DAG, configure retries and backfills, track pipeline SLAs, or fix flaky pipeline dependencies in an orchestrator."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [orchestration, dag, airflow, backfill, sla-tracking]
related: [cloud-data-architecture/streaming-pipeline-builder, data-engineering/etl-pipeline-builder, cloud-data-architecture/data-observability-setup]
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

# Data Pipeline Orchestrator

## When To Use

- Pipelines have dependencies that fail silently or run out of order.
- A DAG design is needed for a multi-stage data flow.
- Retries, backfills, and idempotency need configuring correctly.
- Pipeline SLAs need tracking and alerting.
- Manual task babysitting must end.

## Workflow

1. Model the workflow as a DAG: tasks are nodes, dependencies are edges, and every edge is a real data dependency.
2. Make every task idempotent: retries and backfills re-run tasks safely; non-idempotent tasks poison both.
3. Set retry policies per task class: exponential backoff for transient failures, zero retries for logic errors.
4. Parameterize by execution date: backfills re-run history with the same code, never a special script.
5. Declare SLAs on the tasks that matter: the alert fires on the SLA breach with the owner notified.
6. Sensor external systems properly: wait for upstream signals with timeouts; polling forever hides outages.
7. Design the failure surface: one task failing must not cascade into a sea of red — isolate blast radius.
8. Wire alerting by severity: page for SLA-breaching business-critical tasks, aggregate the rest into a digest.
9. Backfill with concurrency limits: history replays throttled, or the cluster melts.
10. Review the DAG monthly: dead tasks, missing dependencies, and silent data gaps get fixed.

## Inputs

- The pipeline stages and their true data dependencies.
- Source system reliability and failure modes.
- SLA requirements per business process.
- Backfill expectations and historical volume.

## Outputs

- A DAG design with explicit dependencies and idempotent tasks.
- Retry policies per task class and sensor configurations.
- SLA declarations with alert routing.
- A backfill procedure with concurrency controls.

## Key Rules

- Every edge is a real data dependency; convenience edges create false coupling.
- Tasks are idempotent or they are broken; retries and backfills assume it.
- Retries are for transient failures; logic errors fail fast with a clear message.
- Backfills run the same parameterized code as the live schedule — special backfill scripts drift.
- SLAs are declared on the tasks with business meaning, not on every box.
- Sensors have timeouts; an eternal wait is an outage wearing a green dot.
- Blast radius is designed: parallel branches fail independently.
- The DAG is reviewed monthly; dead tasks and silent gaps are defects.

## Examples

```python
"""A DAG model with dependencies, retries, and SLA tracking.

The orchestrator-agnostic core: tasks, edges, retry policy, and
the SLA evaluation that drives alerting.
"""

from dataclasses import dataclass, field


@dataclass
class Task:
    TaskId: str
    Retries: int = 3
    RetryBackoffSeconds: int = 60
    SlaMinutes: int = 0            # 0 means no SLA declared
    Owner: str = ""
    Idempotent: bool = True


class Dag:
    def __init__(self):
        self.Tasks: dict = {}
        self.Edges: list = []       # (upstream, downstream)

    def AddTask(self, task: Task) -> None:
        self.Tasks[task.TaskId] = task

    def AddDependency(self, upstream: str, downstream: str) -> None:
        if (upstream not in self.Tasks or downstream not in self.Tasks):
            raise KeyError("dependency references unknown task")
        self.Edges.append((upstream, downstream))

    def ReadyTasks(self, completed: set, failed: set) -> list:
        # Tasks whose upstreams all completed; failures isolate branches.
        ready = []
        for taskId in self.Tasks:
            if (taskId in completed or taskId in failed):
                continue
            upstreams = [u for u, d in self.Edges if (d == taskId)]
            if (all(u in completed for u in upstreams)):
                ready.append(taskId)
        return ready

    def BlastRadius(self, failedTask: str) -> list:
        # Downstream tasks blocked by one failure (transitive).
        blocked = set()
        frontier = [failedTask]
        while (frontier):
            current = frontier.pop()
            for upstream, downstream in self.Edges:
                if (upstream == current and downstream not in blocked):
                    blocked.add(downstream)
                    frontier.append(downstream)
        return sorted(blocked)

    def RetryPolicy(self, taskId: str, failureClass: str) -> dict:
        # Transient failures retry with backoff; logic errors do not.
        task = self.Tasks[taskId]
        if (failureClass == "transient"):
            return {"retry": True, "attempts": task.Retries, "backoff_seconds": task.RetryBackoffSeconds}
        return {"retry": False, "reason": "logic error: fail fast with message"}


def SlaBreached(task: Task, elapsedMinutes: float) -> dict:
    # SLA alerting for tasks that declared one.
    if (task.SlaMinutes <= 0):
        return {"task": task.TaskId, "sla": "none", "breached": False}
    breached = elapsedMinutes > task.SlaMinutes
    return {"task": task.TaskId, "sla_minutes": task.SlaMinutes,
            "elapsed_minutes": round(elapsedMinutes, 1),
            "breached": breached, "owner": task.Owner}
```
