---
name: real-time-feature-engineer
description: "Build low-latency feature computation pipelines for online inference: streaming aggregations, online stores, point-in-time correctness, and freshness SLOs. Use this skill when asked to compute features in real time for serving, build streaming aggregates for ML, keep online and offline features consistent, or enforce feature freshness at inference time."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [real-time-features, streaming-aggregation, online-store, point-in-time, freshness]
related: [data-engineering/feature-store-recipe, cloud-data-architecture/streaming-pipeline-builder, ml-engineering/reproducible-experiment-runner]
prerequisites: []
outputs: [python, yaml, markdown]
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

# Real-Time Feature Engineer

## When To Use

- Models need features computed in milliseconds at inference time.
- Streaming aggregates (rolling windows) feed online inference.
- Online and offline feature values disagree and must not.
- Feature freshness must be guaranteed and monitored.
- Training-serving skew must be prevented at the feature layer.

## Workflow

1. Catalog the features: definitions, windows, sources, and their serving latency requirements.
2. Implement streaming aggregations with event-time windows: tumbling, sliding, and session windows as the definition requires.
3. Enforce point-in-time correctness: online features carry their computation timestamp; inference logs record feature versions used.
4. Guarantee training-serving consistency: the same transformation code serves online and builds offline, one definition, two runtimes.
5. Design the online store: keyed by entity, TTL per feature class, and read latency in single-digit milliseconds.
6. Set freshness SLOs per feature class: a feature staler than its SLO is withheld, not served wrong.
7. Handle late and out-of-order events: corrections update the aggregate and emit a feature-refresh event.
8. Monitor skew continuously: sample online versus recomputed-offline values and alert on divergence.
9. Backfill offline history with the same definitions: replayed events produce the training matrix.
10. Load-test the serving path: feature reads at peak inference QPS with the latency budget measured.

## Inputs

- Feature definitions with their windows and sources.
- Event streams and their latency characteristics.
- Inference QPS and feature-read latency budgets.
- Training data requirements (historical depth).

## Outputs

- Streaming aggregation implementations with event-time windows.
- An online store schema with TTL and freshness SLOs per class.
- A training-serving consistency check with skew monitoring.
- Load-test evidence for the serving path.

## Key Rules

- One feature definition, two runtimes: online serving and offline training run the same transformation code.
- Every online feature carries its computation timestamp; stale features are withheld, not served.
- Point-in-time correctness at training: no feature value computed after the label's event time enters the matrix.
- Late events correct aggregates and emit refresh events; silent drops poison the windows.
- Skew between online and offline is monitored with sampled recomputation.
- The online store read path is load-tested at peak QPS before launch.
- Window types match the definition: a sliding average served as tumbling is a wrong feature with a fast read.
- Backfills replay events through the same aggregations — never a parallel historical implementation.

## Examples

```python
"""Streaming feature aggregation with freshness and skew checks.

The aggregator maintains event-time windows; the freshness gate
withholds stale features; the skew check samples online versus
offline recomputation.
"""

from collections import deque
from dataclasses import dataclass
import time


@dataclass
class FeatureEvent:
    EntityId: str
    Value: float
    EventTime: float


class SlidingWindowAggregator:
    def __init__(self, windowSeconds: float):
        self.Window = windowSeconds
        self.Buffers: dict = {}   # entityId -> deque of (eventTime, value)

    def Ingest(self, event: FeatureEvent) -> dict:
        # Event-time ingestion: expired values fall out of the window.
        buffer = self.Buffers.setdefault(event.EntityId, deque())
        buffer.append((event.EventTime, event.Value))
        while (buffer and buffer[0][0] < event.EventTime - self.Window):
            buffer.popleft()
        values = [v for _, v in buffer]
        return {
            "entity": event.EntityId,
            "count": len(values),
            "mean": round(sum(values) / max(len(values), 1), 6),
            "max": max(values) if (values) else None,
            "computed_at": time.time(),
        }


def FreshnessGate(features: dict, freshnessSloSeconds: dict, now: float) -> dict:
    # Withhold features older than their SLO; serving stale is wrong.
    served, withheld = {}, {}
    for name, feature in features.items():
        age = now - feature["computed_at"]
        if (age <= freshnessSloSeconds.get(name, 300)):
            served[name] = feature
        else:
            withheld[name] = {"age_seconds": round(age, 1)}
    return {"served": served, "withheld": withheld}


def SkewCheck(onlineValues: dict, offlineRecomputed: dict, tolerance: float = 1e-6) -> dict:
    # Sampled comparison between serving and recomputation.
    divergences = []
    for name, online in onlineValues.items():
        offline = offlineRecomputed.get(name)
        if (offline is None):
            divergences.append({"feature": name, "issue": "missing offline"})
        elif (abs(online - offline) > tolerance):
            divergences.append({"feature": name, "online": online, "offline": offline})
    return {"compared": len(onlineValues), "divergent": divergences,
            "consistent": not divergences}
```
