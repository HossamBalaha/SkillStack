---
name: cdc-pipeline-architect
description: "Implement Change Data Capture for real-time database synchronization: log-based replication, Debezium-style connectors, ordering guarantees, and schema evolution. Use this skill when asked to sync databases in real time, build a CDC pipeline, replicate changes to a warehouse or search index, or handle ordering and idempotency in replication."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [change-data-capture, debezium, replication, ordering, log-based-cdc]
related: [cloud-data-architecture/streaming-pipeline-builder, data-engineering/incremental-loader, cloud-data-architecture/data-contract-enforcer]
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

# CDC Pipeline Architect

## When To Use

- Downstream systems need database changes within seconds.
- Nightly batch loads are too stale for the use case.
- A CDC tool (Debezium or cloud-native) must be configured correctly.
- Ordering, idempotency, and at-least-once delivery need handling.
- Source schema changes must not break the replication.

## Workflow

1. Choose the capture method: log-based CDC (transaction log) over query-based polling — it is complete, low-load, and captures deletes.
2. Inventory the source: table list, primary keys, transaction volume, and retention of the transaction log.
3. Configure the connector: snapshot mode (initial, none, or incremental) and the snapshot consistency point.
4. Design the event flow: source topic per table, keyed by primary key for per-row ordering.
5. Handle ordering explicitly: per-key order from a single partition; cross-key ordering is not guaranteed and must not be assumed.
6. Make downstream application idempotent: upsert by primary key plus a monotonically increasing sequence (LSN or offset).
7. Plan schema evolution: new columns flow as nullable; renames and type changes follow the data contract process.
8. Handle the tombstones: deletes propagate as delete events plus tombstones; consumers must honor both.
9. Monitor replication lag end to end: source commit to downstream visibility, with an SLO.
10. Rehearse re-synchronization: when the pipeline breaks beyond the log window, the incremental snapshot rebuilds without a full reload.

## Inputs

- The source database: engine, transaction volume, log retention, and primary keys.
- The downstream targets (warehouse, search index, cache) and their upsert support.
- Latency requirements per target.
- Schema change frequency and process.

## Outputs

- A CDC configuration: capture method, snapshot mode, and topic layout.
- Ordering and idempotency guarantees documented per target.
- Schema evolution handling tied to the contract process.
- Lag monitoring with SLOs and a re-synchronization runbook.

## Key Rules

- Log-based capture beats polling; query-based CDC is a fallback with documented gaps (deletes, load).
- Ordering is per primary key; anything assuming cross-key ordering is wrong by construction.
- Downstream writes are idempotent upserts keyed by primary key and offset.
- Deletes and tombstones are honored everywhere; a delete that does not propagate is a silent corruption.
- Snapshot mode is chosen deliberately; 'initial' on a huge table is a planned operation, not a default.
- Replication lag has an SLO and an alert; stale sync is an incident, not a Tuesday.
- Schema evolution flows through the contract process; surprise DDL is an outage.
- Re-sync is rehearsed; the log window will eventually be exceeded by an outage.

## Examples

```python
"""CDC event handling: ordering, idempotency, and upserts.

The applier converts change events into idempotent upserts using
the sequence number; out-of-order events are detected and logged.
"""

from dataclasses import dataclass


@dataclass
class ChangeEvent:
    Table: str
    PrimaryKey: str
    Operation: str        # "c" create, "u" update, "d" delete, "r" snapshot read
    Before: dict
    After: dict
    SourceLsn: int        # log sequence number, monotonic per source
    Timestamp: str


class IdempotentApplier:
    def __init__(self):
        # Last applied LSN per primary key, for ordering checks.
        self.LastLsnByKey: dict = {}

    def Apply(self, event: ChangeEvent) -> dict:
        # Upsert keyed by primary key; LSN guards ordering and replays.
        if (event.Operation == "d"):
            self.LastLsnByKey.pop(event.PrimaryKey, None)
            return {"key": event.PrimaryKey, "action": "delete"}
        lastLsn = self.LastLsnByKey.get(event.PrimaryKey)
        if (lastLsn is not None and event.SourceLsn <= lastLsn):
            return {"key": event.PrimaryKey, "action": "stale_or_replay_ignored"}
        self.LastLsnByKey[event.PrimaryKey] = event.SourceLsn
        return {"key": event.PrimaryKey, "action": "upsert", "lsn": event.SourceLsn}


def PartitionKey(event: ChangeEvent) -> str:
    # Key by primary key so one partition preserves per-row order.
    return event.PrimaryKey


def LagSeconds(sourceTimestamp: str, nowTimestamp: str) -> float:
    # Source commit to downstream visibility, in seconds.
    from datetime import datetime
    source = datetime.fromisoformat(sourceTimestamp)
    now = datetime.fromisoformat(nowTimestamp)
    return (now - source).total_seconds()
```
