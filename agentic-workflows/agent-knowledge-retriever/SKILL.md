---
name: agent-knowledge-retriever
description: "Optimize hybrid search — dense vectors, keyword BM25, and metadata filters — for agents querying large internal knowledge bases. Use this skill when asked to improve an agent's knowledge search, implement hybrid retrieval with reranking, tune the fusion of keyword and semantic search, or make agent queries hit the right documents."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [hybrid-search, bm25, reranking, knowledge-retrieval, fusion]
related: [llmops-production/rag-retrieval-evaluator, agentic-workflows/agent-memory-manager, llmops-production/rag-chunking-optimizer]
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

# Agent Knowledge Retriever

## When To Use

- An agent queries a large knowledge base and misses obvious documents.
- Pure semantic search fails on exact ids, names, and codes.
- Keyword and vector results need fusing with evidence, not a magic constant.
- Retrieval latency matters for interactive agents.
- Metadata filters (tenant, date, doc type) must apply before ranking.

## Workflow

1. Analyze the query mix: exact-identifier lookups, semantic questions, and hybrid cases need different weights.
2. Run both retrievers: BM25 for lexical precision and dense vectors for semantic coverage.
3. Fuse with reciprocal rank fusion (RRF) as the baseline; it is robust and tune-free.
4. Add a reranker on the fused top-N; cross-encoders pay their latency where precision matters.
5. Apply metadata filters before ranking, never after; post-filtering drops gold documents.
6. Tune per query class: identifiers boost BM25, paraphrases boost dense — measured on the labeled set.
7. Cache aggressively: embedding calls and index queries for repeated queries.
8. Measure latency per stage; the reranker's budget is explicit.
9. Evaluate on the labeled retrieval set after every tuning change.
10. Log zero-result queries; they drive corpus expansion, not parameter fiddling.

## Inputs

- The knowledge base with metadata and an index interface.
- A labeled retrieval evaluation set (or the budget to build one).
- Latency budget for the retrieval stage.
- The query mix from production logs.

## Outputs

- A hybrid retrieval configuration with per-class fusion weights.
- A reranking stage with an explicit latency budget.
- Pre-ranking metadata filter integration.
- Evaluation results on the labeled set for every tuning change.

## Key Rules

- Filters apply before ranking; post-filtering is a correctness bug.
- RRF is the fusion baseline; exotic weights must beat it on the labeled set to ship.
- Exact-identifier queries route to keyword search first; vectors are for meaning, not ids.
- The reranker's latency budget is explicit and monitored.
- Zero-result queries are corpus signals, not tuning opportunities.
- Every tuning change re-runs the labeled evaluation.
- Embedding calls are cached; identical queries never pay twice.
- Per-class weights are versioned configuration, tuned on evidence.

## Examples

```python
"""Hybrid retrieval with reciprocal rank fusion and class-aware boosting.

Both retrievers run in parallel; RRF fuses; the query class tilts
the weights where evidence supports it.
"""

def ReciprocalRankFusion(rankings: dict, k: int = 60) -> list:
    # rankings: {retriever_name: [docId, ...] in rank order}
    scores: dict = {}
    for _, ranked in rankings.items():
        for rank, docId in enumerate(ranked, 1):
            scores[docId] = scores.get(docId, 0.0) + 1.0 / (k + rank)
    return [docId for docId, _ in sorted(scores.items(), key=lambda pair: -pair[1])]


def QueryClass(query: str) -> str:
    # Route by shape: ids and codes go lexical, prose goes semantic.
    import re
    if (re.search(r"\b[A-Z]{2,}[-_]?\d{2,}\b|\b0x[0-9a-f]+\b", query)):
        return "identifier"
    if (len(query.split()) <= 3):
        return "short-keyword"
    return "semantic"


def HybridRetrieve(query: str, lexicalSearch, vectorSearch, classWeights: dict, topN: int = 20) -> list:
    # Parallel retrieval, class-weighted fusion.
    queryClass = QueryClass(query)
    lexical = lexicalSearch(query, topN=topN * 2)
    semantic = vectorSearch(query, topN=topN * 2)
    weights = classWeights.get(queryClass, {"lexical": 1.0, "semantic": 1.0})
    rankings = {
        "lexical": lexical,
        "semantic": semantic,
    }
    fused = ReciprocalRankFusion(rankings)
    # Weighted truncation: the weaker retriever contributes fewer slots.
    lexicalShare = int(topN * weights["lexical"] / (weights["lexical"] + weights["semantic"]))
    picked = [docId for docId in fused if (docId in set(lexical))][:lexicalShare]
    picked += [docId for docId in fused if (docId in set(semantic)) and (docId not in set(picked))][:topN - len(picked)]
    return picked
```
