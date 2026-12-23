---
name: vector-db-maintenance
description: "Manage vector database operations: index rebuilds, metadata filtering schemes, garbage collection of stale embeddings, and capacity planning. Use this skill when asked to maintain a vector store, design metadata schemas for filtered search, plan HNSW/IVF index rebuilds, or clean up orphaned embeddings after source deletes."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [vector-database, indexing, metadata-filtering, garbage-collection, hnsw]
related: [llmops-production/rag-chunking-optimizer, llmops-production/embedding-drift-monitor, data-engineering/incremental-loader]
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

# Vector Database Maintenance

## When To Use

- A vector store grows stale: deleted sources leave orphaned embeddings.
- Filtered search needs a metadata schema that the index can actually use.
- Recall degraded and an index rebuild must be planned without downtime.
- Capacity planning is needed as collection sizes grow past current RAM.
- Multiple embedding models coexist and versioned collections need governance.

## Workflow

1. Inventory the collections: sizes, embedding models and dimensions, index types, and last-rebuild dates.
2. Define the metadata schema: source id, tenant, ACL tags, freshness timestamp, and content hash.
3. Verify the index supports the intended filters (pre-filter vs post-filter) and fix the ones it cannot.
4. Build the reconciliation job: source of truth versus store; embed orphans in both directions.
5. Schedule garbage collection: embeddings whose source is gone or whose hash changed are deleted.
6. Plan index rebuilds: dual-collection swap (build new, validate, flip alias) for zero downtime.
7. Monitor recall and latency probes continuously; a recall drop is an index health incident.
8. Version collections per embedding model; never mix dimensions in one searchable space.
9. Document capacity: vectors, RAM estimate, and QPS headroom, with the next scaling trigger.
10. Run quarterly fire drills: rebuild and cutover in staging, timed and rehearsed.

## Inputs

- The vector store deployment (engine, collections, index configuration).
- The source-of-truth content store with change feeds.
- Recall and latency requirements per query class.
- Growth projections for collection sizes.

## Outputs

- A maintenance runbook: reconciliation, garbage collection, and rebuild procedures.
- A metadata schema with ACL and freshness fields wired into filters.
- A zero-downtime rebuild plan with validation gates and cutover steps.
- Capacity and recall monitoring configuration.

## Key Rules

- Never mix embedding models or dimensions in one collection; version them separately.
- Rebuilds use the dual-collection swap; in-place reindexing on the live collection is a last resort.
- Garbage collection is idempotent and logged; deletions carry the source id that justified them.
- Metadata filters must be verified against the index's filtering model before launch.
- A recall regression above the alert threshold blocks all other index changes until resolved.
- Every collection documents its embedding model, dimension, and distance metric at creation.
- Access-control tags are part of the metadata schema from day one; retrofitting ACLs is a rebuild.
- Capacity triggers are numeric and monitored, not quarterly surprises.

## Examples

```python
"""Reconciliation and lifecycle logic for vector store maintenance.

Reconcile diffs the store against the source of truth; PlanRebuild
computes the dual-collection cutover steps.
"""

from dataclasses import dataclass


@dataclass
class StoreEntry:
    SourceId: str
    ContentHash: str
    UpdatedAt: str


def Reconcile(storeEntries: list, sourceEntries: dict) -> dict:
    # Diff embeddings against the source of truth.
    plan = {"to_delete": [], "to_embed": [], "to_update": []}
    seenSources = set()
    for entry in storeEntries:
        seenSources.add(entry.SourceId)
        source = sourceEntries.get(entry.SourceId)
        if (source is None):
            plan["to_delete"].append(entry.SourceId)
        elif (source["ContentHash"] != entry.ContentHash):
            plan["to_update"].append(entry.SourceId)
    for sourceId in sourceEntries:
        if (sourceId not in seenSources):
            plan["to_embed"].append(sourceId)
    return plan


def PlanRebuild(collectionName: str, newName: str, batchSize: int, totalVectors: int) -> list:
    # Zero-downtime cutover as ordered steps with a validation gate.
    steps = [
        f"create {newName} with the same schema and index config as {collectionName}",
        f"backfill {newName} in batches of {batchSize} ({(totalVectors + batchSize - 1) // batchSize} batches)",
        "run recall probes against both collections; require parity within 1 point",
        "flip the alias to point at " + newName,
        "keep the old collection read-only for 7 days, then drop it",
    ]
    return steps


def GcCandidates(storeEntries: list, retiredSources: set) -> list:
    # Embeddings whose source was retired are safe to delete.
    return [entry.SourceId for entry in storeEntries if (entry.SourceId in retiredSources)]
```
