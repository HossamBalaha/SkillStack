---
name: llm-latency-profiler
description: "Profile end-to-end latency in LLM and RAG pipelines, break time into retrieval, queueing, prefill, and decode stages, and drive optimization. Use this skill when asked why an LLM app is slow, to profile time-to-first-token and inter-token latency, optimize a RAG pipeline's latency budget, or set latency SLOs."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [latency, profiling, time-to-first-token, performance, slo]
related: [llmops-production/gpu-resource-allocator, llmops-production/llm-caching-strategizer, devops/health-endpoint-designer]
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

# LLM Latency Profiler

## When To Use

- Users report the assistant is slow and nobody knows which stage dominates.
- Time-to-first-token or streaming smoothness misses its SLO.
- A RAG pipeline's latency budget must be allocated across stages.
- Capacity changes (batching, hardware, concurrency) need before/after evidence.
- Latency percentiles are needed for an SLA commitment.

## Workflow

1. Instrument every stage with spans: request received, auth, retrieval, embedding, model queue, prefill, decode, post-processing.
2. Record percentiles (p50, p95, p99), not averages; averages hide tail disasters.
3. Separate queueing time from service time; a busy queue is a capacity problem, not a model problem.
4. Measure time-to-first-token and inter-token latency separately for streaming endpoints.
5. Profile retrieval: embedding call, index query, and reranking each get their own span.
6. Compute the latency budget: total target split across stages with explicit allocations.
7. Attack the dominant stage: prompt trimming for prefill, batching for throughput, reranker pruning for retrieval.
8. Re-measure after each change; attribute improvements to the stage, not the aggregate.
9. Define SLOs per endpoint class and alert on SLO burn rate, not raw latency spikes.
10. Archive profiles per release; latency regressions are found by diffing.

## Inputs

- Access to pipeline instrumentation or the ability to add spans.
- Representative production traffic patterns (or a replay set).
- Current SLOs or the targets being proposed.
- Deployment topology (model server, retrieval service, gateway).

## Outputs

- A stage-by-stage latency profile with percentiles per endpoint class.
- A latency budget allocation with owners per stage.
- An optimization plan ranked by latency recovered per effort.
- SLO and burn-rate alert definitions.

## Key Rules

- Percentiles or it did not happen; averages never close an SLO debate.
- Queue time and service time are reported separately in every profile.
- Every span carries the request id so traces can be pulled for any slow request.
- One change at a time, re-measured; stacked changes cannot be attributed.
- The tail matters: p99 improvements are judged on p99, not p50.
- Latency wins are never claimed without the matching quality eval.
- Budgets allocate slack where variance lives (retrieval fan-out), not evenly by default.
- Profiles are stored per release and diffed — regression detection is historical, not memory-based.

## Examples

```python
"""Latency span aggregation and budget analysis.

Percentiles aggregates stage durations; BudgetCheck flags stages that
overspend their allocation.
"""

import math


def Percentiles(values: list, points=(50, 90, 95, 99)) -> dict:
    # Percentile computation without external dependencies.
    if (not values):
        return {}
    ordered = sorted(values)
    result = {}
    for point in points:
        index = min(len(ordered) - 1, math.ceil(point / 100 * len(ordered)) - 1)
        result[f"p{point}"] = ordered[max(index, 0)]
    return result


def StageBreakdown(spans: list) -> dict:
    # spans: [{"request_id": str, "stage": str, "ms": float}]
    byStage = {}
    for span in spans:
        byStage.setdefault(span["stage"], []).append(span["ms"])
    return {stage: Percentiles(durations) for stage, durations in byStage.items()}


def DominantStage(stageBreakdown: dict, metric: str = "p95") -> str:
    # The stage owning the largest share of the p95 budget.
    return max(stageBreakdown, key=lambda stage: stageBreakdown[stage].get(metric, 0))


def BudgetCheck(stageBreakdown: dict, budgetMs: dict, metric: str = "p95") -> list:
    # Flag stages spending beyond their allocation.
    breaches = []
    for stage, allocation in budgetMs.items():
        actual = stageBreakdown.get(stage, {}).get(metric)
        if (actual is not None and actual > allocation):
            breaches.append({
                "stage": stage,
                "budget_ms": allocation,
                "actual_ms": actual,
                "overspend_ms": round(actual - allocation, 1),
            })
    return sorted(breaches, key=lambda b: -b["overspend_ms"])
```
