---
name: data-lakehouse-designer
description: "Architect unified storage combining data lake flexibility with warehouse performance: table formats, partitioning, compaction, and ACID transactions. Use this skill when asked to design a lakehouse, choose a table format (Delta, Iceberg, Hudi), plan partitioning and compaction, or unify batch and streaming on object storage."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [lakehouse, table-formats, delta-lake, iceberg, acid-transactions]
related: [cloud-data-architecture/data-mesh-architect, cloud-data-architecture/data-warehouse-performance-tuner, cloud-data-architecture/streaming-pipeline-builder]
prerequisites: []
outputs: [yaml, python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Data Lakehouse Designer

## When To Use

- A data platform needs lake economics with warehouse query speed.
- A table format (Delta, Iceberg, Hudi) must be chosen with reasoning.
- Partitioning, compaction, and file sizing need planning.
- Batch and streaming writes must converge on one table.
- Schema evolution and time travel are requirements.

## Workflow

1. Choose the table format against explicit criteria: ecosystem support, engine compatibility, and transaction semantics — document the reasoning.
2. Design the layout: partition columns from real query predicates, not from intuition; wrong partitions cost more than none.
3. Plan file sizes: writers target 128-512 MB files; small-file problems are designed away, not compacted later.
4. Configure compaction and maintenance: scheduled merges, snapshot expiry, and orphan-file cleanup.
5. Design the ingestion paths: batch bulk writes and streaming upserts converge with ACID semantics on the same table.
6. Plan schema evolution: additive changes flow automatically; incompatible changes follow the contract process.
7. Enable time travel with explicit retention: reproducibility needs days, debugging needs hours — set both deliberately.
8. Define the catalog strategy: one metastore, consistent naming, and access control at the catalog layer.
9. Benchmark the design: query latency on representative workloads before migrating anything.
10. Write the migration plan: table by table, with dual-running validation.

## Inputs

- Current storage and query workloads with their latency requirements.
- The engine ecosystem in use (Spark, Trino, Flink, warehouse engines).
- Data volumes, growth rates, and update patterns.
- Compliance requirements (retention, reproducibility).

## Outputs

- A lakehouse design: format choice with reasoning, layout, and maintenance jobs.
- Ingestion paths for batch and streaming convergence.
- Schema evolution and time-travel retention policies.
- Benchmark results and a table-by-table migration plan.

## Key Rules

- The format choice cites criteria and trade-offs; 'we know Delta' is not architecture.
- Partition columns come from measured query predicates; unpartitioned beats wrongly partitioned.
- Writers target proper file sizes; small files are a design failure, not a compaction job.
- Compaction, snapshot expiry, and orphan cleanup are scheduled from day one.
- Batch and streaming writes to one table are ACID; 'eventually consistent-ish' is a defect.
- Time-travel retention is explicit and justified per table class.
- One catalog with access control; data permissions live at the catalog, not in IAM soup.
- Benchmarks run on representative workloads before migration begins.

## Examples

```python
"""Lakehouse table maintenance planning: compaction and snapshot expiry.

The planner computes merge schedules from file statistics and sets
retention from the table's reproducibility class.
"""

from dataclasses import dataclass


@dataclass
class TableStats:
    TableName: str
    FileCount: int
    TotalSizeMb: float
    DailyWriteBatches: int
    SnapshotCount: int


def SmallFileProblem(stats: TableStats, targetFileMb: float = 256.0) -> dict:
    # Diagnose the small-file ratio that kills scan performance.
    averageMb = stats.TotalSizeMb / max(stats.FileCount, 1)
    ratio = stats.FileCount * targetFileMb / max(stats.TotalSizeMb, 1.0)
    return {
        "table": stats.TableName,
        "average_file_mb": round(averageMb, 1),
        "file_count_ratio_vs_target": round(ratio, 2),
        "compaction_recommended": ratio > 2.0,
    }


def CompactionSchedule(tables: list, windowHours: int = 2) -> list:
    # Merge small files nightly within the maintenance window.
    plan = []
    for stats in tables:
        diagnosis = SmallFileProblem(stats)
        if (not diagnosis["compaction_recommended"]):
            continue
        plan.append({
            "table": stats.TableName,
            "action": "compact",
            "trigger": "daily",
            "window": f"off-peak {windowHours}h",
            "target_file_mb": 256,
        })
    return plan


def SnapshotRetention(tableClass: str) -> int:
    # Reproducibility classes drive retention: financial > debug.
    retentionDays = {
        "financial_reproducibility": 365,
        "ml_training_lineage": 90,
        "operational_debug": 7,
        "scratch": 1,
    }
    return retentionDays.get(tableClass, 7)
```
