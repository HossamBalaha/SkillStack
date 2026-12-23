---
name: cloud-cost-optimizer
description: "Analyze cloud billing data and recommend rightsizing, storage tiering, and commitment purchases with measured savings estimates. Use this skill when asked to reduce cloud costs, analyze a cloud bill, rightsize instances, plan savings plans or reserved capacity, or find wasted spend in a data platform."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [cost-optimization, rightsizing, storage-tiering, commitments, finops]
related: [cloud-data-architecture/data-archival-strategist, llmops-production/gpu-resource-allocator, devops/capacity-planner]
prerequisites: []
outputs: [python, markdown, json]
difficulty: intermediate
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

# Cloud Cost Optimizer

## When To Use

- The cloud bill grows faster than the workload.
- Rightsizing candidates need evidence, not guesses.
- Storage costs need tiering and lifecycle policies.
- Commitment purchases (savings plans, reserved instances) need a plan.
- A FinOps review needs a structured waste report.

## Workflow

1. Ingest the billing export: costs by service, resource, tag, and time.
2. Attribute spend: map untagged resources and charge costs to teams or products.
3. Hunt idle resources: unattached volumes, stopped-but-billed instances, and empty load balancers.
4. Rightsize from utilization metrics: CPU, memory, and I/O percentiles over 30 days; a resource at p95 under 40 percent is a candidate.
5. Tier storage by access patterns: hot, infrequent, and archive tiers with lifecycle transitions.
6. Model commitment purchases: stable baseline spend gets reserved; variable gets savings plans; the coverage ratio is planned.
7. Estimate savings per recommendation with the assumptions stated.
8. Prioritize by savings over effort; the top ten actions usually carry most of the value.
9. Implement with guardrails: each change verifies no performance regression.
10. Track realized savings monthly against the estimates; estimation accuracy improves from the feedback.

## Inputs

- Cloud billing exports (CSV or API access) with tags.
- Utilization metrics for rightsizing (CPU, memory, I/O).
- Storage access patterns or age statistics.
- Performance requirements per workload.

## Outputs

- A cost attribution report by team and service.
- A prioritized recommendation list with savings estimates and assumptions.
- A commitment purchase plan with coverage targets.
- A realized-savings tracker comparing estimates to actuals.

## Key Rules

- Every recommendation cites utilization evidence and states its assumptions.
- Idle resources are removed or parked first; they are savings without risk.
- Rightsizing targets p95 utilization, never peaks or averages alone.
- Commitments cover stable baselines only; variable load stays on-demand.
- Storage tiering follows access patterns measured, not guessed.
- Savings estimates are labeled estimates; realized savings are tracked separately.
- Performance regressions roll back the change; savings never trade away the SLO.
- Untagged spend is a finding with a deadline; attribution debt compounds.

## Examples

```python
"""Billing analysis: idle detection, rightsizing, and commitment math.

The functions work on exported billing rows and utilization
percentiles; recommendations carry their assumptions.
"""

from dataclasses import dataclass


@dataclass
class ResourceUtilization:
    ResourceId: str
    CpuP95: float
    MemoryP95: float
    MonthlyCost: float
    HoursRunningLast30d: float


def IdleCandidates(resources: list, maxHours: float = 5.0) -> list:
    # Running rarely (or never) but billed anyway.
    return [r for r in resources if (r.HoursRunningLast30d <= maxHours)]


def RightsizingCandidates(resources: list, cpuCeiling: float = 0.4, memoryCeiling: float = 0.5) -> list:
    # Sustained low utilization at p95 means a smaller size fits.
    return [r for r in resources if (r.CpuP95 <= cpuCeiling and r.MemoryP95 <= memoryCeiling)]


def StorageTierSavings(objects: list, tierPrices: dict) -> dict:
    # objects: [{"age_days": int, "accessed_last_30d": int, "size_gb": float}]
    savings = 0.0
    moved = {"infrequent_gb": 0.0, "archive_gb": 0.0}
    for obj in objects:
        if (obj["accessed_last_30d"] == 0 and obj["age_days"] > 90):
            savings += obj["size_gb"] * (tierPrices["standard"] - tierPrices["archive"])
            moved["archive_gb"] += obj["size_gb"]
        elif (obj["accessed_last_30d"] <= 1 and obj["age_days"] > 30):
            savings += obj["size_gb"] * (tierPrices["standard"] - tierPrices["infrequent"])
            moved["infrequent_gb"] += obj["size_gb"]
    return {"monthly_savings_usd": round(savings, 2), **moved}


def CommitmentPlan(monthlySpend: list, onDemandRate: float, reservedRate: float) -> dict:
    # Cover the stable baseline with commitments; keep the variable tail on-demand.
    stableBaseline = min(monthlySpend)
    variableTail = max(monthlySpend) - stableBaseline
    reservedSpend = stableBaseline * (reservedRate / onDemandRate)
    return {
        "commit_monthly_usd": round(stableBaseline, 2),
        "committed_cost_usd": round(reservedSpend, 2),
        "monthly_savings_usd": round(stableBaseline - reservedSpend, 2),
        "on_demand_tail_usd": round(variableTail, 2),
        "coverage_ratio": round(stableBaseline / max(max(monthlySpend), 1), 3),
    }
```
