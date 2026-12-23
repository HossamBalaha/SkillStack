---
name: llm-caching-strategizer
description: "Design exact and semantic caching layers for LLM responses: cache keys, TTL policies, invalidation, and hit-rate measurement. Use this skill when asked to add caching to an LLM application, implement semantic cache matching, set TTLs for generated content, or measure and improve cache hit rates."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [caching, semantic-cache, invalidation, hit-rate, cost-reduction]
related: [llmops-production/llm-cost-optimizer, llmops-production/llm-observability-setup, llmops-production/model-router-configurator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Caching Strategizer

## When To Use

- Repeated queries burn tokens and a cache could serve them.
- Semantic duplicates (rephrased questions) miss exact-match caches.
- Cache invalidation after prompt or model changes needs a policy.
- Hit rates must be measured and improved systematically.
- Stale answers from cache have caused incidents.

## Workflow

1. Measure the opportunity: duplicate and near-duplicate query rates from production logs.
2. Design the exact cache first: hash of (model, model version, prompt version, normalized input).
3. Add the semantic layer only where the duplicate analysis justifies it: embedding similarity above a measured threshold.
4. Set TTLs per content class: factual answers can outlive time-sensitive ones; state it per class.
5. Version the cache key with prompt and model versions; a version bump is an implicit invalidation.
6. Define bypass rules: personalized, time-sensitive, and tool-dependent queries skip the cache.
7. Instrument hit rate, latency saved, and staleness incidents as first-class metrics.
8. Set the semantic threshold from a labeled sample; too low serves wrong answers, too high serves nothing.
9. Review weekly: hit-rate trend, top misses, and any staleness reports.
10. Purge and re-baseline after model changes; old entries are wrong answers waiting to serve.

## Inputs

- Production query logs for duplicate analysis.
- The content classes and their freshness requirements.
- Model and prompt versioning scheme (for cache keys).
- The embedding model if semantic caching is in scope.

## Outputs

- A cache design: layers, keys, TTLs, and bypass rules.
- A semantic-threshold decision backed by labeled-sample evidence.
- Instrumentation: hit rate, savings, and staleness metrics.
- An invalidation policy tied to prompt and model versions.

## Key Rules

- Cache keys include model version and prompt version; a model change invalidates by construction.
- Personalized and tool-dependent queries never hit the cache.
- The semantic threshold is chosen from a labeled sample, with the false-match rate reported.
- Hit rate is measured per layer; a semantic cache nobody hits is complexity without savings.
- Staleness incidents are tracked and drive TTL changes.
- Exact-match caching lands before semantic caching; it is simpler and usually most of the win.
- Every cache entry knows its TTL and its version scope.
- Cache serves must be logged as cache hits, so cost accounting stays honest.

## Examples

```python
"""Exact and semantic cache layers with versioned keys.

SemanticKey returns a cache key for near-duplicate matching;
WithinTtl guards freshness; the bypass rules run before either layer.
"""

import hashlib
import math


def ExactKey(modelVersion: str, promptVersion: str, normalizedInput: str) -> str:
    # Full invalidation on any version bump: the hash changes.
    material = f"{modelVersion}|{promptVersion}|{normalizedInput}"
    return hashlib.sha256(material.encode("utf-8")).hexdigest()


def Normalize(text: str) -> str:
    # Lowercase, collapse whitespace, strip punctuation for exact keys.
    import re
    return " ".join(re.findall(r"[a-z0-9']+", text.lower()))


def ShouldBypass(query: dict) -> bool:
    # Personalized, time-sensitive, and tool-dependent queries skip caching.
    return bool(query.get("user_context") or query.get("time_sensitive")
                or query.get("requires_tools"))


def SemanticMatch(queryEmbedding: list, cachedEmbedding: list, threshold: float) -> bool:
    # Cosine similarity above the measured threshold counts as a hit.
    dot = sum(a * b for a, b in zip(queryEmbedding, cachedEmbedding))
    normA = math.sqrt(sum(a * a for a in queryEmbedding))
    normB = math.sqrt(sum(b * b for b in cachedEmbedding))
    if (normA == 0 or normB == 0):
        return False
    return (dot / (normA * normB)) >= threshold


def WithinTtl(cachedAt: float, now: float, ttlSeconds: int) -> bool:
    # Freshness guard applied after any match.
    return (now - cachedAt) <= ttlSeconds
```
