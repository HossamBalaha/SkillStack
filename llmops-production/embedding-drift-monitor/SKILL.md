---
name: embedding-drift-monitor
description: "Track cosine-similarity shifts in embedding spaces to detect corpus, query, and model drift in RAG and retrieval systems. Use this skill when asked to monitor embedding drift, detect when incoming queries drift from the indexed corpus, catch a changed embedding model silently breaking search, or alert on semantic shift in production."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [drift, embeddings, monitoring, rag-health, distribution-shift]
related: [llmops-production/vector-db-maintenance, data-engineering/data-drift-monitor, llmops-production/rag-retrieval-evaluator]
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

# Embedding Drift Monitor

## When To Use

- Retrieval quality degraded and the corpus or queries may have shifted.
- An embedding-model version bump might have silently changed the space.
- Query mix drift needs detection before users complain.
- A RAG system needs health monitoring beyond latency and error rates.
- Seasonal or topical shifts in content must be surfaced to operations.

## Workflow

1. Define the reference distribution: a statistically stable embedding sample from the corpus, versioned and hashed.
2. Compute drift metrics daily: mean cosine distance between new queries and the reference, plus centroid shift.
3. Track per-topic drift, not just global: a global average hides one drifting topic.
4. Monitor the query-versus-corpus alignment: queries landing far from every indexed chunk signal coverage gaps.
5. Pin the embedding model by hash; any change triggers a full re-embedding and baseline reset.
6. Set alert thresholds from historical variance; alert on sustained drift, not single-day noise.
7. Correlate drift with retrieval metrics (hit rate, no-result rate) to confirm impact.
8. When drift confirms: re-index new content, expand the corpus, or retrain — each has a defined trigger.
9. Dashboard the drift alongside retrieval health so operators see cause and effect.
10. Re-baseline after intentional changes (corpus expansion, model upgrade) with a recorded reason.

## Inputs

- Access to the embedding pipeline and a sample of production queries and corpus chunks.
- Historical retrieval metrics for correlation.
- The embedding model version pin.
- Alert routing and operational playbooks.

## Outputs

- A drift monitoring job with reference distributions and daily metrics.
- Per-topic and global drift dashboards with alert thresholds.
- A re-baselining procedure with recorded triggers.
- Correlation reports linking drift to retrieval metric changes.

## Key Rules

- Reference distributions are versioned and hashed; a silent baseline change invalidates all history.
- The embedding model is pinned by content hash, not version string.
- Drift is judged on sustained trends with historical variance, not single-point spikes.
- Global drift is always accompanied by per-topic breakdown.
- Query-corpus alignment is monitored as its own metric; distance means unanswered queries.
- Every alert links to a playbook: re-index, expand coverage, or investigate.
- Re-baselining requires a recorded reason and resets the history with an annotation.
- Drift metrics are stored, not just alerted on; forensic work needs the series.

## Examples

```python
"""Embedding drift metrics: centroid shift and query-corpus alignment.

The functions operate on plain vector lists; the monitor wires them to
the daily job and alert thresholds.
"""

import math


def Centroid(vectors: list) -> list:
    # Element-wise mean of the embedding set.
    if (not vectors):
        return []
    dimensions = len(vectors[0])
    return [sum(v[i] for v in vectors) / len(vectors) for i in range(dimensions)]


def Cosine(a: list, b: list) -> float:
    # Cosine similarity for equal-length dense vectors.
    dot = sum(x * y for x, y in zip(a, b))
    normA = math.sqrt(sum(x * x for x in a))
    normB = math.sqrt(sum(y * y for y in b))
    if (normA == 0 or normB == 0):
        return 0.0
    return dot / (normA * normB)


def CentroidShift(referenceVectors: list, newVectors: list) -> float:
    # Distance between centroids: 1 - cosine(centroidRef, centroidNew).
    refCentroid = Centroid(referenceVectors)
    newCentroid = Centroid(newVectors)
    if (not refCentroid or not newCentroid):
        return 0.0
    return 1.0 - Cosine(refCentroid, newCentroid)


def QueryCorpusAlignment(queryVectors: list, corpusSampleVectors: list) -> dict:
    # Per-query best similarity against the corpus sample.
    bestSimilarities = []
    for query in queryVectors:
        best = max((Cosine(query, chunk) for chunk in corpusSampleVectors), default=0.0)
        bestSimilarities.append(best)
    if (not bestSimilarities):
        return {"mean_best_similarity": 0.0, "unanswerable_rate": 0.0}
    unanswerable = sum(1 for s in bestSimilarities if (s < 0.35)) / len(bestSimilarities)
    return {
        "mean_best_similarity": round(sum(bestSimilarities) / len(bestSimilarities), 4),
        "unanswerable_rate": round(unanswerable, 4),
    }


def SustainedDrift(series: list, threshold: float, window: int = 5) -> bool:
    # True when the metric exceeds the threshold for the whole window.
    if (len(series) < window):
        return False
    return all(value > threshold for value in series[-window:])
```
