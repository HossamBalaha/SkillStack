---
name: data-observability-setup
description: "Monitor data freshness, volume, schema changes, and lineage across pipelines with anomaly alerts that fire before consumers notice. Use this skill when asked to set up data observability, monitor pipeline freshness and volumes, detect schema drift automatically, or build data quality alerting that reduces incident response time."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-observability, freshness, volume-anomalies, schema-drift, alerting]
related: [cloud-data-architecture/data-quality-anomaly-detector, data-engineering/data-drift-monitor, devops/observability-stack-builder]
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

# Data Observability Setup

## When To Use

- Consumers discover broken data before the pipeline team does.
- Freshness, volume, and schema need monitoring like services monitor uptime.
- Data incidents need detection in minutes, not days.
- Lineage must identify blast radius when a pipeline breaks.
- Alert fatigue from noisy quality checks needs fixing.

## Workflow

1. Instrument the five pillars per dataset: freshness, volume, schema, distribution, and lineage.
2. Set freshness SLOs per dataset class: real-time tables in minutes, daily tables before business hours.
3. Baseline volumes with seasonality: daily and weekly patterns; alert on deviations beyond learned bands.
4. Detect schema drift by diffing the observed schema against the contract on every batch.
5. Track distribution stats on critical columns: null rates, distinct counts, and range violations.
6. Wire lineage: every dataset knows its upstreams and downstreams; blast radius is a query, not a meeting.
7. Route alerts to owners with severity tiers: page for consumer-facing, ticket for internal.
8. Tune anomaly thresholds on historical data; measure precision so the alerts stay trusted.
9. Build the data health dashboard: the five pillars per critical dataset on one screen.
10. Run incident reviews from the telemetry: every data incident improves at least one check.

## Inputs

- The pipeline inventory and their datasets.
- Freshness and quality expectations per dataset class.
- Historical statistics for baselining (or a warm-up period).
- Alert routing and on-call structure.

## Outputs

- Observability instrumentation across the five pillars per dataset.
- Freshness SLOs and seasonality-aware volume alerts.
- Schema drift detection wired to the data contracts.
- A lineage-backed blast-radius query and data health dashboard.

## Key Rules

- Consumers never discover what observability should have; detection precedes consumption.
- Volume alerts respect seasonality; a flat threshold pages every Monday for a weekend dip.
- Schema drift checks run against the contract, not against yesterday's schema.
- Lineage is queryable: blast radius answers in seconds during incidents.
- Alerts have owners and severity tiers; unowned alerts are deleted.
- Alert precision is measured; noisy checks get tuned or retired.
- The five pillars are instrumented per critical dataset, in that order.
- Every data incident leaves a check behind — the suite grows with each outage.

## Examples

```python
"""Data observability checks: freshness, volume, and schema drift.

The checks are statistical with seasonality awareness; alerts carry
the owner and severity from the dataset's tier.
"""

from dataclasses import dataclass
import statistics


@dataclass
class DatasetTier:
    Name: str
    Owner: str
    FreshnessSloMinutes: int
    Severity: str


def FreshnessCheck(lastUpdatedMinutesAgo: float, tier: DatasetTier) -> dict:
    # Freshness against the dataset's SLO.
    breached = lastUpdatedMinutesAgo > tier.FreshnessSloMinutes
    return {
        "check": "freshness",
        "dataset": tier.Name,
        "slo_minutes": tier.FreshnessSloMinutes,
        "actual_minutes": round(lastUpdatedMinutesAgo, 1),
        "status": "alert" if (breached) else "ok",
        "owner": tier.Owner,
        "severity": tier.Severity,
    }


def VolumeCheck(history: list, observed: float, sensitivity: float = 3.0) -> dict:
    # Seasonality-aware: compare against same-weekday history.
    if (len(history) < 4):
        return {"check": "volume", "status": "insufficient-history"}
    mean = statistics.mean(history)
    stdev = statistics.stdev(history) or 1.0
    zScore = (observed - mean) / stdev
    return {
        "check": "volume",
        "observed": observed,
        "expected": round(mean, 1),
        "z_score": round(zScore, 2),
        "status": "alert" if (abs(zScore) > sensitivity) else "ok",
    }


def SchemaDriftCheck(expected: dict, observed: dict) -> dict:
    # Diff the observed schema against the contract.
    added = [f for f in observed if (f not in expected)]
    removed = [f for f in expected if (f not in observed)]
    typeChanges = [f for f in observed if (f in expected and observed[f] != expected[f])]
    drifted = bool(added or removed or typeChanges)
    return {
        "check": "schema",
        "status": "alert" if (drifted) else "ok",
        "fields_added": added,
        "fields_removed": removed,
        "type_changes": typeChanges,
    }


def BlastRadius(lineage: dict, brokenDataset: str) -> list:
    # Downstream datasets affected by an upstream failure.
    affected = set()
    frontier = [brokenDataset]
    while (frontier):
        current = frontier.pop()
        for downstream in lineage.get(current, []):
            if (downstream not in affected):
                affected.add(downstream)
                frontier.append(downstream)
    return sorted(affected)
```
