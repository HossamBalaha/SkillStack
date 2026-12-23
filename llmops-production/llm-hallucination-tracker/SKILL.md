---
name: llm-hallucination-tracker
description: "Log, categorize, and analyze hallucinated outputs in production to feed RAG knowledge-base fixes and model improvements. Use this skill when asked to track hallucinations, categorize factuality failures, build a feedback loop from production errors to the knowledge base, or report hallucination rates by category over time."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [hallucination, factuality, feedback-loop, error-taxonomy, production-monitoring]
related: [ai-output-judgement/hallucination-detector, ai-text/citation-hallucination-detector, llmops-production/llm-feedback-loop-builder]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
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

# LLM Hallucination Tracker

## When To Use

- Users report wrong answers and the team needs structured hallucination tracking.
- Hallucination patterns must be categorized to find systematic causes.
- A feedback loop from production failures to the RAG knowledge base is missing.
- Hallucination rates must be reported by category and trend.
- An evaluation needs ground truth on what production actually gets wrong.

## Workflow

1. Define the taxonomy: fabricated facts, unsupported claims, wrong citations, stale information, and conflated entities.
2. Capture reports from three sources: user feedback, automated factuality checks, and human review samples.
3. Log each incident with the full context: prompt, retrieved chunks, completion, and the correction.
4. Classify each incident into the taxonomy; one primary category per incident.
5. Analyze patterns: which queries, retrieval gaps, or content types dominate.
6. Trace each incident to its cause: missing content, bad retrieval, or model fabrication despite good context.
7. Feed fixes: missing content becomes new KB articles; retrieval failures become eval cases; fabrications become guardrail tests.
8. Measure the loop: time from incident to fix, and the hallucination rate per category over time.
9. Review monthly: top categories, fix rates, and emerging patterns.
10. Report the rate as incidents per thousand generations, per category — trends, not absolutes.

## Inputs

- Production logs with prompts, completions, and retrieved context.
- User feedback channels (thumbs down, corrections, reports).
- The factuality checking configuration for automated detection.
- Access to the knowledge base for the fix loop.

## Outputs

- A hallucination log schema with the category taxonomy.
- An incident analysis dashboard: categories, causes, and trends.
- A fix loop: KB updates, retrieval eval cases, and guardrail tests from incidents.
- A monthly report with rates per thousand generations per category.

## Key Rules

- Every incident keeps the full context (prompt, chunks, completion) — categories without context are unfixable.
- One primary category per incident; ambiguity is resolved by the root cause, not averaged.
- Fabrication-despite-good-context is separated from retrieval failure; their fixes differ.
- User reports are verified before counting; false reports are tracked separately.
- Every verified incident becomes at least one artifact: KB fix, eval case, or guardrail test.
- Rates are normalized per thousand generations and trended, never quoted as raw counts.
- The loop's speed (incident to fix) is a tracked metric with a target.
- Corrections feed the eval set — production errors are the best eval data that exists.

## Examples

```python
"""Hallucination incident taxonomy and trend analysis.

The tracker classifies incidents, aggregates by category, and computes
normalized rates for the monthly report.
"""

from collections import defaultdict
from dataclasses import dataclass


CATEGORIES = [
    "fabricated-fact",       # entity/number/event that does not exist
    "unsupported-claim",     # true-ish claim absent from the context
    "wrong-citation",        # citation points to the wrong source
    "stale-information",     # superseded fact presented as current
    "conflated-entities",    # two real entities merged into one claim
]


@dataclass
class Incident:
    IncidentId: str
    Prompt: str
    Completion: str
    RetrievedChunkIds: list
    PrimaryCategory: str
    RootCause: str          # "missing-content", "retrieval-failure", "model-fabrication"
    FixAction: str = ""


def ClassifyRootCause(hasGoldContent: bool, retrievedRelevant: bool) -> str:
    # Decide the fix path from what the context actually contained.
    if (not hasGoldContent):
        return "missing-content"
    if (hasGoldContent and not retrievedRelevant):
        return "retrieval-failure"
    return "model-fabrication"


def MonthlyTrend(incidents: list, generationsByMonth: dict) -> list:
    # Rate per thousand generations, by month and category.
    byMonth = defaultdict(lambda: defaultdict(int))
    for incident in incidents:
        month = incident.IncidentId[:7]  # "2026-12" prefix convention
        byMonth[month][incident.PrimaryCategory] += 1
    rows = []
    for month in sorted(byMonth):
        generations = max(generationsByMonth.get(month, 1), 1)
        for category, count in sorted(byMonth[month].items()):
            rows.append({
                "month": month,
                "category": category,
                "count": count,
                "rate_per_1k": round(count * 1000 / generations, 2),
            })
    return rows
```
