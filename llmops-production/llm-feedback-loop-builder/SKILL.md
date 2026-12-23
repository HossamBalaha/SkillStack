---
name: llm-feedback-loop-builder
description: "Design flows that capture explicit ratings and implicit signals from users and route them into evaluation sets, prompt improvements, and fine-tuning data. Use this skill when asked to build a user feedback loop for an LLM product, collect preference data for RLHF, turn thumbs-down into eval cases, or prioritize feedback-driven improvements."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [feedback-loops, user-signals, preference-data, rlhf, product-improvement]
related: [llmops-production/llm-hallucination-tracker, llmops-production/llm-evaluation-harness, llmops-production/llm-fine-tuning-pipeline]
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

# LLM Feedback Loop Builder

## When To Use

- A product has no way to learn from user dissatisfaction.
- Preference data is needed for RLHF or DPO fine-tuning.
- Thumbs-down reports pile up without turning into fixes.
- Implicit signals (regenerations, abandons, edits) go unused.
- Improvement priorities must be driven by evidence, not anecdotes.

## Workflow

1. Map the explicit channels: ratings, reports, corrections, and preference picks between alternatives.
2. Map the implicit channels: regeneration, copy-without-use, session abandon, and user edits to outputs.
3. Define the capture schema: context id, signal type, value, and the full generation record reference.
4. Instrument the product surfaces; every generation is reachable from its feedback and vice versa.
5. Route signals: quality issues to the eval set, factuality to the hallucination tracker, preference pairs to the training pool.
6. Deduplicate and weight: power users and rage-clicks get bounded influence.
7. Review weekly: top negative patterns by frequency and by cost.
8. Convert patterns into work: prompt fixes, KB additions, retrieval cases, or training data — each with an owner.
9. Measure loop health: capture rate, time from signal to shipped fix, and rating trend.
10. Close the loop visibly: users who report issues see the fix notes; capture rates rise when feedback visibly matters.

## Inputs

- The product surfaces and their interaction events.
- The telemetry pipeline and its storage.
- Privacy constraints on using interaction data for training.
- The improvement workflow that consumes the signals.

## Outputs

- A feedback capture design: channels, schema, and instrumentation plan.
- Routing rules from signals to eval sets, trackers, and training pools.
- A weekly review dashboard: top patterns, owners, and fix status.
- Loop-health metrics: capture rate, fix latency, rating trend.

## Key Rules

- Every signal links to its full generation record; context-free feedback is unactionable.
- Implicit signals are labeled as such; a regeneration is not a rating.
- Training use of interaction data follows the privacy policy and is documented per pool.
- Feedback influence is bounded per user; capture systems can be gamed.
- Preference pairs require the user actually chose between the alternatives — inferred preferences are labeled inferred.
- Weekly reviews end with owners, or they are status theater.
- Loop latency (signal to shipped fix) is a tracked metric with a target.
- The capture rate is monitored; a silent feedback widget is a defect.

## Examples

```python
"""Feedback capture schema and signal routing.

Signals carry the generation reference and route by type; the router
separates quality, factuality, and preference flows.
"""

from dataclasses import dataclass


@dataclass
class FeedbackSignal:
    SignalId: str
    GenerationTraceId: str
    Channel: str          # "rating", "report", "regeneration", "edit", "preference"
    Value: str            # "down", "regenerated", "edited", "preferred-a", ...
    UserId: str
    Timestamp: str


ROUTING = {
    "rating": "quality-eval-pool",
    "report": "hallucination-tracker",
    "regeneration": "quality-eval-pool",
    "edit": "training-pool",
    "preference": "preference-pair-pool",
}


def Route(signal: FeedbackSignal) -> dict:
    # Map the signal to its destination pool with provenance.
    destination = ROUTING.get(signal.Channel, "unrouted")
    return {
        "signal": signal.SignalId,
        "generation": signal.GenerationTraceId,
        "destination": destination,
        "provenance": {"channel": signal.Channel, "value": signal.Value},
    }


def DeduplicateByUser(signals: list, maxPerUser: int = 20) -> list:
    # Bound any single user's influence on the pools.
    counts: dict = {}
    kept = []
    for signal in signals:
        if (counts.get(signal.UserId, 0) >= maxPerUser):
            continue
        counts[signal.UserId] = counts.get(signal.UserId, 0) + 1
        kept.append(signal)
    return kept


def LoopHealth(signals: list, fixesShipped: int) -> dict:
    # Capture rate proxy and fix ratio for the weekly review.
    negative = [s for s in signals if (s.Value in {"down", "regenerated", "report"})]
    return {
        "total_signals": len(signals),
        "negative_signals": len(negative),
        "fixes_shipped": fixesShipped,
        "fix_ratio": round(fixesShipped / max(len(negative), 1), 3),
    }
```
