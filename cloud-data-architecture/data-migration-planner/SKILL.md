---
name: data-migration-planner
description: "Design zero-downtime migration strategies from legacy systems to the cloud: dual-write cutover, backfill sequencing, validation, and rollback plans. Use this skill when asked to migrate a database to the cloud, plan a zero-downtime cutover, sequence a data backfill, or validate migration completeness with rollback safety."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-migration, zero-downtime, cutover, backfill, validation]
related: [cloud-data-architecture/cdc-pipeline-architect, cloud-data-architecture/data-lakehouse-designer, devops/disaster-recovery-planner]
prerequisites: []
outputs: [markdown, yaml, python]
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

# Data Migration Planner

## When To Use

- A legacy database or warehouse must move to the cloud without downtime.
- A cutover plan with backfill and validation is needed.
- Rollback safety must be designed before the migration starts.
- Dual-write consistency needs verification.
- Migration completeness needs automated validation.

## Workflow

1. Inventory the source: schemas, volumes, dependencies, write patterns, and the quiet hours.
2. Choose the strategy by downtime tolerance: dual-write with CDC for zero downtime, snapshot-and-catch-up for minutes, freeze-and-copy for maintenance windows.
3. Backfill first: bulk-copy history while the legacy system serves traffic, checkpointed and resumable.
4. Set up CDC from legacy to target: changes during and after backfill stream continuously.
5. Reconcile: row counts, checksums per table, and per-key spot verification; discrepancy budgets defined in advance.
6. Validate application behavior against the target with shadow reads: compare responses, not just data.
7. Plan the cutover as steps with a go/no-go gate each: writes flip, reads flip, legacy goes read-only.
8. Keep the reverse path warm: CDC from target back to legacy during the bake period, so rollback is a flip, not a rebuild.
9. Run the game day: rehearse the entire cutover including a rollback in staging.
10. After cutover: monitor discrepancy metrics during the bake period before decommissioning anything.

## Inputs

- The legacy system: schema, volume, write patterns, and constraints.
- The target platform and its capabilities.
- Downtime tolerance and rollback requirements.
- Validation tooling and time budget.

## Outputs

- A migration strategy with phased backfill and CDC catch-up.
- Reconciliation and validation procedures with discrepancy budgets.
- A stepped cutover plan with go/no-go gates.
- A warm rollback path with a rehearsed game day.

## Key Rules

- Backfill before cutover, CDC during both; the order is not negotiable.
- Reconciliation is automated: counts, checksums, and per-key spot checks with a defined discrepancy budget.
- Shadow reads validate application behavior, not just row equality.
- Cutover is steps with gates, not one big switch.
- The reverse CDC path stays warm through the bake period; rollback without it is theater.
- Game day rehearses cutover AND rollback; an unrehearsed rollback is a hope.
- Nothing decommissions until the bake-period metrics hold green.
- Quiet hours are used for the heavy phases; migrations respect the business clock.

## Examples

```python
"""Migration reconciliation and cutover gating.

ReconcileTable compares source and target with a discrepancy
budget; CutoverGate evaluates the go/no-go checklist.
"""

from dataclasses import dataclass


@dataclass
class TableReconciliation:
    Table: str
    SourceCount: int
    TargetCount: int
    SourceChecksum: str
    TargetChecksum: str
    SampleMismatches: int


def ReconcileTable(recon: TableReconciliation, budget: float = 0.001) -> dict:
    # Count delta within budget, checksums equal, sample clean.
    countDelta = abs(recon.SourceCount - recon.TargetCount)
    countRate = countDelta / max(recon.SourceCount, 1)
    checks = {
        "count_within_budget": countRate <= budget,
        "checksums_match": recon.SourceChecksum == recon.TargetChecksum,
        "sample_clean": recon.SampleMismatches == 0,
    }
    return {
        "table": recon.Table,
        "checks": checks,
        "ready": all(checks.values()),
        "count_delta": countDelta,
    }


def CutoverGate(readiness: dict, approvals: dict) -> dict:
    # Every precondition must be green with its named approver.
    conditions = {
        "backfill_complete": readiness.get("backfill_complete", False),
        "cdc_lag_under_slo": readiness.get("cdc_lag_under_slo", False),
        "reconciliation_green": readiness.get("reconciliation_green", False),
        "shadow_reads_matching": readiness.get("shadow_reads_matching", False),
        "rollback_warm": readiness.get("rollback_warm", False),
        "approvals_present": all(approvals.values()),
    }
    return {
        "go": all(conditions.values()),
        "conditions": conditions,
        "blocking": [name for name, ok in conditions.items() if (not ok)],
    }


def BakePeriodMetrics(dailyDiscrepancies: list, threshold: float = 0.0) -> dict:
    # Green streak before decommissioning the legacy system.
    greenDays = 0
    for day in reversed(dailyDiscrepancies):
        if (day > threshold):
            break
        greenDays += 1
    return {"green_days": greenDays, "decommission_ready": greenDays >= 14}
```
