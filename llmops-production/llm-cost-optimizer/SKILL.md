---
name: llm-cost-optimizer
description: "Analyze token usage, prompt bloat, and model routing to cut LLM spending without hurting quality. Use this skill when asked to reduce LLM costs, find where tokens are wasted, compare model routing strategies, right-size context windows, or project monthly spend under growth scenarios."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [cost-optimization, token-usage, model-routing, caching, spend-analysis]
related: [llmops-production/model-router-configurator, llmops-production/llm-caching-strategizer, llmops-production/prompt-versioning-manager]
prerequisites: []
outputs: [python, markdown, json]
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

# LLM Cost Optimizer

## When To Use

- The LLM bill grows faster than usage and nobody knows where tokens go.
- A budget requires cutting spend by a stated percentage with a quality floor.
- Model choice per request type must be justified (frontier vs mid vs small).
- Prompt bloat is suspected: system prompts or context stuffed with rarely used content.
- Growth scenarios need a spend projection before the next pricing negotiation.

## Workflow

1. Instrument token accounting: prompt, completion, and cached tokens per request, by endpoint and customer tier.
2. Attribute cost to drivers: feature, prompt template, retrieval size, and model tier.
3. Hunt structural waste: duplicated context, stale caches, over-long system prompts, verbose output formats.
4. Measure the quality floor: run the eval suite to know what degradation costs before cutting anything.
5. Apply prompt compression: trim system prompt boilerplate, cap retrieval, and switch to terse output schemas.
6. Route by task class: simple classification to small models, hard reasoning to frontier — measured by the router's own evals.
7. Enable semantic and exact caching for repeated queries; measure the hit rate weekly.
8. Set budgets and alerts per feature and per customer tier; spikes page a human.
9. Re-run the eval suite after each change; savings that break quality are rolled back.
10. Project spend under growth scenarios with the per-request cost model.

## Inputs

- Token-usage logs with per-request metadata (endpoint, template, model, tier).
- Current pricing per model tier.
- The eval suite defining the quality floor.
- Growth projections and budget constraints.

## Outputs

- A cost attribution report: spend by feature, template, and model tier.
- A prioritized savings plan with quality-floor evidence per change.
- A routing policy draft with per-class model assignments.
- Budget alerts configuration and a spend projection model.

## Key Rules

- No optimization ships without an eval run on the same change.
- Savings are reported per month at current volume, with the assumption stated.
- Quality floor is quantified before cuts, not discovered after complaints.
- Cached-token savings are separated from real savings; providers price them differently.
- Routing decisions cite per-class accuracy numbers, not vibes about model capability.
- Every budget alert has an owner and a response playbook.
- The cost model is re-based when prices change; projections carry their pricing date.
- Cutting context means cutting retrieval noise, not dropping fields the task needs.

## Examples

```python
"""Token accounting and cost attribution for LLM spend.

CostBreakdown attributes spend per driver; ProjectSpend extrapolates
the per-request cost model under growth scenarios.
"""


PRICES_PER_MTOKEN = {
    "frontier": {"input": 3.0, "output": 15.0},
    "mid": {"input": 0.5, "output": 1.5},
    "small": {"input": 0.15, "output": 0.6},
}


def RequestCost(modelTier: str, inputTokens: int, outputTokens: int, cachedTokens: int = 0) -> float:
    # Cached input is billed at 10 percent on most providers.
    prices = PRICES_PER_MTOKEN.get(modelTier, PRICES_PER_MTOKEN["mid"])
    billableInput = inputTokens - cachedTokens
    inputCost = (billableInput / 1e6) * prices["input"]
    cachedCost = (cachedTokens / 1e6) * prices["input"] * 0.10
    outputCost = (outputTokens / 1e6) * prices["output"]
    return inputCost + cachedCost + outputCost


def CostBreakdown(requests: list) -> dict:
    # requests: [{"tier": str, "feature": str, "input": int, "output": int, "cached": int}]
    byFeature = {}
    for request in requests:
        cost = RequestCost(request["tier"], request["input"], request["output"], request.get("cached", 0))
        bucket = byFeature.setdefault(request["feature"], {"cost": 0.0, "requests": 0, "tokens": 0})
        bucket["cost"] += cost
        bucket["requests"] += 1
        bucket["tokens"] += request["input"] + request["output"]
    return byFeature


def ProjectSpend(monthlyRequests: int, avgCostPerRequest: float, growthRates: list) -> list:
    # Spend projection across growth scenarios, in months from now.
    projections = []
    for monthlyGrowth in growthRates:
        monthly = {"scenario": f"+{int(monthlyGrowth * 100)}%/mo", "months": []}
        requestVolume = monthlyRequests
        for month in range(1, 7):
            requestVolume *= (1 + monthlyGrowth)
            monthly["months"].append(round(requestVolume * avgCostPerRequest, 2))
        projections.append(monthly)
    return projections
```
