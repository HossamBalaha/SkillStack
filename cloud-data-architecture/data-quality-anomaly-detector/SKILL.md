---
name: data-quality-anomaly-detector
description: "Apply statistical methods that automatically flag data pipeline failures: expectation checks, distribution monitoring, and anomaly scoring with root-cause routing. Use this skill when asked to detect data quality issues automatically, build statistical checks for pipelines, flag anomalous batches, or route quality alerts to the right owner."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-quality, anomaly-detection, statistical-checks, expectations, root-cause]
related: [cloud-data-architecture/data-observability-setup, data-engineering/data-quality-validator, business-intelligence/anomaly-detection-analyst]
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

# Data Quality Anomaly Detector

## When To Use

- Bad data reaches consumers before anyone notices.
- Static thresholds miss subtle quality drift.
- Pipeline failures need automatic detection with root-cause routing.
- Anomalous batches need statistical flagging, not eyeballing.
- Quality alert fatigue needs tuning with measured precision.

## Workflow

1. Define the expectation layers: schema conformance, not-null and uniqueness invariants, referential integrity, and statistical bounds.
2. Compute the statistical fingerprint per batch: row counts, null rates, distinct counts, and numeric distributions per key column.
3. Baseline the fingerprints with seasonality: day-of-week and month patterns learned from history.
4. Score each batch against its seasonal baseline: z-scores per metric, combined into an anomaly score.
5. Route by fingerprint: schema violations to the producer, distribution shifts to the pipeline, volume anomalies to the source.
6. Alert with context: the metric, the baseline, the deviation, and the likely owner — an alert without a hypothesis is noise.
7. Quarantine on high severity: anomalous batches stop before downstream consumption.
8. Track precision: every alert gets feedback (real issue or false positive), and thresholds tune on the feedback.
9. Feed incidents back: confirmed anomalies become explicit expectation checks.
10. Review quarterly: which checks fire, which get ignored, and which new failure modes need coverage.

## Inputs

- Historical batch statistics for baselining.
- The pipeline topology for root-cause routing.
- Owners per pipeline stage.
- Severity thresholds and quarantine policy.

## Outputs

- An expectation suite per dataset (schema, invariants, statistical).
- Seasonal baselines with anomaly scoring per batch.
- Root-cause routing rules with owner alerts.
- A precision feedback loop tuning thresholds.

## Key Rules

- Baselines are seasonal; a flat threshold pages on every weekend.
- Alerts carry the metric, the baseline, the deviation, and the owner hypothesis.
- High-severity anomalies quarantine the batch before consumption.
- Precision is measured from feedback; noisy checks tune or retire.
- Schema and invariant failures are facts, not statistics — they alert unconditionally.
- Every confirmed anomaly becomes a permanent expectation check.
- Routing maps fingerprints to causes: schema to producer, distribution to pipeline, volume to source.
- Quarantined batches keep their payload and their anomaly report for diagnosis.

## Examples

```python
"""Statistical data-quality checks with seasonal baselines.

The fingerprint scores against day-of-week baselines; the router
maps failure classes to owners; quarantine gates consumption.
"""

import statistics
from dataclasses import dataclass


@dataclass
class BatchFingerprint:
    BatchId: str
    Dataset: str
    RowCount: int
    NullRates: dict          # column -> null rate
    DistinctCounts: dict     # column -> distinct count
    MeanNumeric: dict        # column -> mean


def SeasonalBaseline(history: list, dayOfWeek: int) -> dict:
    # Baseline from same-weekday history only.
    sameDay = [h for h in history if (h["day_of_week"] == dayOfWeek)]
    if (len(sameDay) < 4):
        return {}
    rows = [h["row_count"] for h in sameDay]
    return {"row_count_mean": statistics.mean(rows), "row_count_stdev": statistics.stdev(rows) or 1.0}


def AnomalyScore(fingerprint: BatchFingerprint, baseline: dict, sensitivity: float = 3.0) -> dict:
    # Z-scores against the seasonal baseline.
    if (not baseline):
        return {"batch": fingerprint.BatchId, "status": "insufficient_baseline"}
    z = (fingerprint.RowCount - baseline["row_count_mean"]) / baseline["row_count_stdev"]
    status = "anomaly" if (abs(z) > sensitivity) else "ok"
    return {"batch": fingerprint.BatchId, "dataset": fingerprint.Dataset,
            "row_count_z": round(z, 2), "status": status}


def RouteAnomaly(failureClass: str, routing: dict) -> dict:
    # Fingerprint class -> owner, with the alert context.
    route = routing.get(failureClass, {"owner": "data-platform", "hypothesis": "unknown failure class"})
    return {"failure_class": failureClass, "owner": route["owner"], "hypothesis": route["hypothesis"]}


def QuarantineDecision(anomaly: dict, schemaViolations: int) -> dict:
    # Schema violations quarantine unconditionally; statistical ones by severity.
    if (schemaViolations > 0):
        return {"quarantine": True, "reason": "schema violations are facts, not statistics"}
    if (anomaly.get("status") == "anomaly" and abs(anomaly.get("row_count_z", 0)) > 5):
        return {"quarantine": True, "reason": "extreme volume anomaly"}
    return {"quarantine": False, "reason": "within tolerance; alert only"}


def PrecisionFeedback(alerts: list) -> dict:
    # Every alert is reviewed: real issue or false positive.
    total = len(alerts)
    real = sum(1 for a in alerts if (a.get("feedback") == "real"))
    return {"alerts": total, "real": real, "precision": round(real / max(total, 1), 3)}
```
