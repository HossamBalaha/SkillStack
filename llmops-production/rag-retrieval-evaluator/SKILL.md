---
name: rag-retrieval-evaluator
description: "Measure recall, precision, and MRR of the retrieval component independently of generation, with labeled relevance sets and slicing by query type. Use this skill when asked to evaluate retrieval quality, debug why RAG answers are wrong, benchmark retrievers or rerankers, or build a labeled relevance set for a corpus."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [retrieval-evaluation, recall, mrr, relevance-sets, rag-debugging]
related: [llmops-production/rag-chunking-optimizer, llmops-production/llm-evaluation-harness, llmops-production/embedding-drift-monitor]
prerequisites: []
outputs: [python, markdown, json]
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

# RAG Retrieval Evaluator

## When To Use

- RAG answers are wrong and the retrieval stage is the suspect.
- A retriever, reranker, or embedding-model change needs evidence.
- Recall@k must be tracked over time as a health metric.
- A corpus needs a labeled relevance set for retrieval testing.
- Retrieval must be debugged per query type, not in aggregate.

## Workflow

1. Build the labeled set: questions with chunks marked relevant, partially relevant, and irrelevant.
2. Separate the retrieval interface from generation; evaluate retrieval with the generator disconnected.
3. Compute recall@k (did any gold chunk appear), MRR (how high), and precision@k (how much noise).
4. Slice by query type: keyword, semantic, multi-hop, and entity-specific — failure modes differ.
5. Analyze zero-recall cases: missing content, vocabulary mismatch, or ranking loss.
6. Analyze low-precision cases: noise chunks that crowd out gold in the context window.
7. Benchmark changes (reranker, embedding model, hybrid search) on the same labeled set.
8. Track the metrics in CI for retrieval-affecting changes.
9. Grow the labeled set from production failures — every hard query becomes a case.
10. Report with per-slice detail; aggregate-only retrieval numbers mislead.

## Inputs

- The retrieval service or index with a query interface.
- A labeled relevance set (or the budget to build one).
- Production query logs for realistic query-type mix.
- The k values that match the production context budget.

## Outputs

- A retrieval evaluation report: recall, MRR, precision by slice.
- A failure analysis separating missing content from ranking losses.
- A benchmark comparison for any proposed change.
- A growing labeled set versioned for reuse.

## Key Rules

- Retrieval is evaluated with the generator disconnected; end-to-end scores cannot attribute blame.
- Relevance labels distinguish relevant from partially relevant; grading nuance matters.
- Every metric is sliced by query type; aggregate-only numbers hide category collapse.
- Zero-recall cases get a named cause: missing content, vocabulary mismatch, or ranking.
- Benchmarks compare on the identical labeled set with identical settings.
- The labeled set grows from production failures; it is never a static artifact.
- k values in evaluation match the production context budget; k=10 results mean nothing if production uses k=4.
- A reranker win is re-verified for latency cost before adoption.

## Examples

```python
"""Retrieval metrics: recall@k, MRR, and precision@k, sliced.

All functions take ranked chunk-id lists against gold sets; the
slicer groups per query type for the failure analysis.
"""

def RecallAtK(ranked: list, gold: set, k: int) -> float:
    # Fraction of gold chunks retrieved in the top-k.
    if (not gold):
        return 0.0
    retrieved = set(ranked[:k])
    return len(retrieved & gold) / len(gold)


def Mrr(ranked: list, gold: set) -> float:
    # Reciprocal rank of the first gold chunk.
    for position, chunkId in enumerate(ranked, 1):
        if (chunkId in gold):
            return 1.0 / position
    return 0.0


def PrecisionAtK(ranked: list, gold: set, k: int) -> float:
    # Share of retrieved chunks that are gold (noise measurement).
    if (k <= 0):
        return 0.0
    retrieved = ranked[:k]
    return sum(1 for chunkId in retrieved if (chunkId in gold)) / k


def EvaluateSliced(cases: list, kValues: list) -> list:
    # cases: [{"query_type": str, "ranked": [...], "gold": set}]
    rows = []
    for queryType in sorted({case["query_type"] for case in cases}):
        sliceCases = [c for c in cases if (c["query_type"] == queryType)]
        row = {"query_type": queryType, "n": len(sliceCases)}
        for k in kValues:
            row[f"recall@{k}"] = round(sum(RecallAtK(c["ranked"], c["gold"], k) for c in sliceCases) / len(sliceCases), 3)
            row[f"precision@{k}"] = round(sum(PrecisionAtK(c["ranked"], c["gold"], k) for c in sliceCases) / len(sliceCases), 3)
        row["mrr"] = round(sum(Mrr(c["ranked"], c["gold"]) for c in sliceCases) / len(sliceCases), 3)
        rows.append(row)
    return rows
```
