---
name: anomaly-detection-analyst
description: "Apply statistical methods to flag unusual metric spikes and drops with seasonality-aware baselines, alert thresholds, and investigation workflows. Use this skill when asked to detect anomalies in business metrics, set up metric alerting that respects seasonality, investigate a metric spike, or reduce false-positive alert noise."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [anomaly-detection, seasonality, alerting, metric-monitoring, investigation]
related: [cloud-data-architecture/data-quality-anomaly-detector, business-intelligence/root-cause-analyzer, business-intelligence/kpi-dashboard-designer]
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

# Anomaly Detection Analyst

## When To Use

- Business metrics spike or drop and nobody noticed until customers complained.
- Alert thresholds are static and page on every weekend dip.
- A metric anomaly needs investigation with a structured workflow.
- Alert noise has trained everyone to ignore the channel.
- Seasonality (hourly, weekly, holiday) must inform what counts as anomalous.

## Workflow

1. Profile the metric's structure: trend, weekly seasonality, daily pattern, and holiday behavior.
2. Build the baseline from seasonal decomposition or seasonal-naive: this hour versus the same hour last week and the week before.
3. Choose the anomaly model by complexity budget: seasonal-naive with robust bands beats an LSTM nobody can debug.
4. Set thresholds on historically achieved precision; an alert that fires daily is a muted channel.
5. Classify anomalies on detection: spike, drop, level shift, or variance change — the class directs the investigation.
6. Route by metric tier: revenue metrics page, operational metrics ticket, exploratory metrics just log.
7. Investigate with a checklist: data issue first (pipeline, tracking), then business cause (campaign, incident, season).
8. Record the verdict: every anomaly gets a cause or an explicit 'unexplained' with a follow-up.
9. Feed the labeled anomalies back: known causes become expected patterns; the baseline learns.
10. Review precision monthly: alert noise is a defect with an owner.

## Inputs

- Historical metric series with enough history for seasonality.
- Known business events (campaigns, launches, holidays) for labeling.
- Alert routing and on-call structure.
- Metric tier definitions.

## Outputs

- Seasonality-aware baselines per metric with anomaly classification.
- Alert thresholds tuned to measured precision.
- Tiered routing with paging only for revenue metrics.
- A labeled anomaly log feeding the baseline.

## Key Rules

- Data issues are ruled out before business causes; half of all anomalies are pipelines.
- Seasonal-naive with robust bands is the default; complexity must earn its maintenance cost.
- Thresholds are set by precision targets, not statistical convention alone.
- Paging is reserved for revenue-tier metrics; everything else tickets.
- Every anomaly gets a verdict — cause or explicit unexplained — or the log is a diary.
- Anomaly class (spike, drop, shift, variance) directs the investigation path.
- Labeled anomalies retrain the baseline; yesterday's incident is today's expected pattern.
- Alert precision is reviewed monthly; a noisy channel is everyone's ignored channel.

## Examples

```python
"""Seasonality-aware anomaly detection for business metrics.

SeasonalNaiveBaseline predicts from same-hour-last-week; robust
bands set thresholds; ClassifyAnomaly directs the investigation.
"""

import statistics
from dataclasses import dataclass


@dataclass
class SeriesPoint:
    Timestamp: str
    Value: float


def SeasonalNaive(history: list, seasonPeriod: int = 168) -> dict:
    # history: hourly points in order. Baseline from the same period
    # one and two seasons back, with a robust spread.
    if (len(history) < seasonPeriod * 2):
        return {"ready": False, "reason": f"need >= {seasonPeriod * 2} points"}
    values = [p.Value for p in history]
    recent = values[-seasonPeriod * 2:]
    preds, spreads = [], []
    for i in range(seasonPeriod):
        week1 = recent[i]
        week2 = recent[i + seasonPeriod]
        preds.append((week1 + week2) / 2)
        spreads.append(abs(week1 - week2))
    medianSpread = statistics.median(spreads) or 1.0
    return {"ready": True, "predictions": preds, "robust_spread": medianSpread}


def AnomalyVerdict(observed: float, predicted: float, spread: float,
                   sensitivity: float = 4.0) -> dict:
    # Robust z-score against the seasonal prediction.
    zScore = (observed - predicted) / max(spread, 1e-9)
    return {
        "observed": observed, "expected": round(predicted, 2),
        "robust_z": round(zScore, 2),
        "anomalous": abs(zScore) > sensitivity,
        "direction": "spike" if (zScore > 0) else "drop",
    }


def ClassifyAnomaly(recentVerdicts: list) -> str:
    # Sustained one-direction z-scores are level shifts, not spikes.
    if (len(recentVerdicts) < 6):
        return "transient"
    sustained = all(v["robust_z"] > 2 for v in recentVerdicts[-6:]) or \
               all(v["robust_z"] < -2 for v in recentVerdicts[-6:])
    if (sustained):
        return "level-shift"
    if (any(abs(v["robust_z"]) > 6 for v in recentVerdicts)):
        return "extreme-transient"
    return "transient"


INVESTIGATION_CHECKLIST = [
    "1. data issue: pipeline freshness, event tracking, duplicate events",
    "2. deploy correlation: releases in the anomaly window",
    "3. business cause: campaigns, incidents, holidays, press",
    "4. segment isolation: one region/plan/platform or broad",
    "5. verdict: cause recorded or explicit unexplained with follow-up owner",
]


def RouteByTier(metricTier: str) -> str:
    # Paging is reserved for revenue-tier metrics.
    return {"revenue": "page", "operational": "ticket", "exploratory": "log"}.get(metricTier, "log")
```
