---
name: model-router-configurator
description: "Configure dynamic routing that sends queries to different LLMs based on complexity, cost, and latency with measured fallback paths. Use this skill when asked to build model routing, tier requests by complexity, route to cheaper models safely, or set up fallback chains when a provider degrades."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [model-routing, complexity-classification, fallbacks, cost-performance, traffic-management]
related: [llmops-production/llm-cost-optimizer, llmops-production/llm-evaluation-harness, agentic-workflows/agent-fallback-designer]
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

# Model Router Configurator

## When To Use

- Traffic mixes easy and hard queries and one model serves all of them expensively.
- Provider outages require automatic fallback to another model.
- A routing policy must be measured, not hardcoded by intuition.
- Latency-sensitive queries need a fast path.
- Cost targets require shifting a share of traffic to smaller models without quality loss.

## Workflow

1. Classify the traffic: build a labeled set of queries tagged with the minimal model class that answers them correctly.
2. Define model tiers with measured profiles: quality per class, latency, and cost per request.
3. Write the routing policy: rules or a classifier mapping query features to tiers.
4. Define fallback chains per tier: primary, same-class alternate, then a safe frontier model.
5. Shadow-test the router: run it on live traffic in observation mode; log where it would have routed.
6. Compare shadow results against the single-model baseline on the eval suite.
7. Roll out with a small traffic share, a kill switch, and quality guardrails per class.
8. Monitor misroutes: sampled queries where the small model failed are routed up and become training data.
9. Tune thresholds on measured distributions, then version the policy like code.
10. Re-evaluate the whole policy when any model tier changes its quality profile.

## Inputs

- Query traffic samples with difficulty labels (or the budget to label them).
- Available model tiers with their quality, latency, and cost profiles.
- Quality and latency requirements per product surface.
- Provider reliability data for fallback design.

## Outputs

- A routing policy configuration (rules or classifier) with versioned thresholds.
- Fallback chain definitions per tier with health-check triggers.
- A shadow-test report comparing routing versus the single-model baseline.
- Monitoring dashboards for tier mix, misroute rate, and cost per class.

## Key Rules

- No tier ships without a measured quality profile on the same eval set.
- The router has a kill switch that pins all traffic to one model in one action.
- Fallback order is quality-ranked, not latency-ranked; the safe model is the one that answers correctly.
- Misroutes are monitored, sampled, and fed back into the classifier's training set.
- Routing thresholds live in configuration, never in code.
- Every routing decision is logged with features, chosen tier, and outcome for audit.
- Class definitions are stable; a class rename is a policy version bump.
- When a provider degrades, the router fails toward more capable models, never toward cheaper failure.

## Examples

```python
"""A tiered model router with fallback chains and shadow logging.

ClassifyByFeatures is the policy seam; Route executes the chain with
health-aware fallback. Every decision is logged for audit.
"""


class ModelRouter:
    def __init__(self, tiers: dict, fallbackChains: dict):
        # tiers: {name: callable}; fallbackChains: {tier: [tier names]}
        self.Tiers = tiers
        self.FallbackChains = fallbackChains
        self.Health = {tier: True for tier in tiers}
        self.Log = []

    def Route(self, query: str, tier: str) -> dict:
        # Execute the fallback chain for the chosen tier.
        chain = [tier] + self.FallbackChains.get(tier, [])
        for candidate in chain:
            if (not self.Health.get(candidate, False)):
                self.Log.append({"query": query[:80], "tier": candidate, "outcome": "skipped-unhealthy"})
                continue
            try:
                response = self.Tiers[candidate](query)
                self.Log.append({"query": query[:80], "tier": candidate, "outcome": "ok"})
                return {"response": response, "served_by": candidate}
            except Exception as error:
                self.Health[candidate] = False
                self.Log.append({"query": query[:80], "tier": candidate, "outcome": f"error: {error}"})
        return {"response": None, "served_by": "none"}


def ClassifyByFeatures(features: dict, thresholds: dict) -> str:
    # Deterministic feature rules: length, reasoning depth, and tool needs.
    if (features.get("requires_reasoning", False) or features.get("token_count", 0) > thresholds["long_query"]):
        return "frontier"
    if (features.get("requires_tools", False)):
        return "mid"
    return "small"
```
