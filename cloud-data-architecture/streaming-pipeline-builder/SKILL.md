---
name: streaming-pipeline-builder
description: "Build real-time data ingestion and processing pipelines with Kafka and Flink: topic design, exactly-once semantics, watermarking, and backpressure handling. Use this skill when asked to build a streaming pipeline, design Kafka topics, implement Flink jobs, handle late data, or choose between streaming and batch."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [streaming, kafka, flink, exactly-once, watermarks]
related: [cloud-data-architecture/cdc-pipeline-architect, cloud-data-architecture/data-pipeline-orchestrator, cloud-data-architecture/data-quality-anomaly-detector]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Streaming Pipeline Builder

## When To Use

- Data must be processed within seconds or minutes of arrival, not nightly.
- Kafka topics need partitioning, keying, and retention design.
- Flink jobs need event-time semantics, watermarks, and late-data handling.
- Exactly-once or at-least-once semantics must be chosen deliberately.
- Streaming pipelines must survive rebalances, deploys, and backpressure.

## Workflow

1. Determine the latency requirement honestly; batch is simpler and often enough.
2. Design the topic layout: one topic per event type, keyed by the entity id for ordering, partitioned for throughput.
3. Set retention and compaction per topic based on replay needs and consumer lag tolerance.
4. Choose delivery semantics: exactly-once where duplicates corrupt (aggregations), at-least-once plus idempotent sinks elsewhere.
5. Implement event-time processing: timestamps from the event, watermarks from observed lag, and allowed lateness per use case.
6. Route late events explicitly: update results, side-output to correction streams, or drop with a metric — never silently.
7. Handle backpressure: bounded operator buffers, load shedding policies, and lag alerts.
8. Make deployments stateful-safe: checkpointed state, savepoints for upgrades, and schema-compatible serialization.
9. Test with replay: produce recorded traffic and compare outputs; streaming bugs hide until rebalances.
10. Monitor the pipeline end to end: consumer lag, watermark progress, checkpoint duration, and output freshness.

## Inputs

- Event sources, volumes, and burst patterns.
- Latency and delivery-semantics requirements.
- The stream processor (Flink, Spark Structured Streaming, or Kafka Streams).
- Sink systems and their idempotency support.

## Outputs

- A topic design: partitioning, keying, retention, and compaction.
- A stream job with event-time semantics and explicit late-data policy.
- Checkpoint and savepoint configuration for safe deploys.
- Monitoring: lag, watermarks, checkpoints, and freshness.

## Key Rules

- Streaming is justified by a latency requirement; without one, batch wins on cost and simplicity.
- Topic keys guarantee per-entity ordering; unkeyed topics surrender ordering.
- Late events have an explicit policy — silent drops are data loss with a straight face.
- Exactly-once spans the whole path: the sink must be transactional or idempotent, or the guarantee ends at the job boundary.
- Serialization schemas are registered and compatible; a breaking schema change is an outage.
- Watermarks come from measured lag, not hope; idle sources get periodic watermarks.
- Backpressure is designed for: bounded buffers, shedding policy, and lag alerts.
- Deploys use savepoints; stateless restarts are for stateless jobs only.

## Examples

```python
"""Streaming job logic: watermarks, late data, and idempotent sinks.

The functions model event-time handling with side outputs for late
arrivals and transactional sink writes for exactly-once semantics.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Event:
    Key: str
    EventTime: float
    Value: float
    EventId: str


class WatermarkGenerator:
    def __init__(self, maxOutOfOrdernessSeconds: float = 5.0):
        self.MaxOutOfOrderness = maxOutOfOrdernessSeconds
        self.MaxTimestamp: Optional[float] = None

    def Observe(self, eventTime: float) -> float:
        # Advance the watermark by the observed lag bound.
        if (self.MaxTimestamp is None or eventTime > self.MaxTimestamp):
            self.MaxTimestamp = eventTime
        return self.MaxTimestamp - self.MaxOutOfOrderness

    def OnIdle(self, periodicSeconds: float = 1.0) -> float:
        # Idle sources still advance time so windows close.
        if (self.MaxTimestamp is None):
            return 0.0
        return self.MaxTimestamp - self.MaxOutOfOrderness


def RouteEvent(event: Event, watermark: float, allowedLatenessSeconds: float) -> str:
    # Late-data policy: on-time, correctable, or dropped-with-metric.
    if (event.EventTime >= watermark):
        return "on_time"
    if (event.EventTime >= watermark - allowedLatenessSeconds):
        return "side_output_corrections"
    return "drop_with_metric"


class IdempotentSink:
    def __init__(self):
        self.WrittenEventIds: set = set()

    def Write(self, event: Event) -> dict:
        # At-least-once delivery plus idempotent writes equals effectively-once.
        if (event.EventId in self.WrittenEventIds):
            return {"event_id": event.EventId, "outcome": "duplicate_ignored"}
        self.WrittenEventIds.add(event.EventId)
        return {"event_id": event.EventId, "outcome": "written"}


def PartitionForKey(key: str, partitionCount: int) -> int:
    # Deterministic key-to-partition mapping preserves per-entity order.
    return hash(key) % partitionCount
```
