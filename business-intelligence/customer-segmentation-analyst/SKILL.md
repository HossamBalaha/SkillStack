---
name: customer-segmentation-analyst
description: "Use clustering and rule-based methods to group customers for targeted action: feature design, cluster validation, segment stability, and actionability requirements. Use this skill when asked to segment customers, run clustering for marketing or product, build RFM-style segments, or validate that segments are stable and actionable."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [segmentation, clustering, rfm, cluster-validation, actionability]
related: [business-intelligence/cohort-analysis-builder, ml-engineering/hyperparameter-tuner, business-intelligence/data-storyteller]
prerequisites: []
outputs: [python, markdown]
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

# Customer Segmentation Analyst

## When To Use

- Customers must be grouped for targeting, pricing, or lifecycle messaging.
- Clustering results need validation beyond silhouette scores.
- Segments must be stable across time, not artifacts of the run.
- RFM-style rule segments need designing or comparing to clustering.
- Segments must map to actions, not just descriptions.

## Workflow

1. Define the segmentation purpose first: targeting, pricing, or lifecycle — the purpose chooses the features.
2. Design features from behavioral and value signals: recency, frequency, monetary, engagement breadth, and product mix.
3. Scale and transform deliberately: log transforms for spend skew; clustering sees scale as importance.
4. Choose the method honestly: RFM rules for explainability, k-means for structure, or hierarchical for nested segments.
5. Select k with evidence: silhouette, gap statistic, and business interpretability — a statistically optimal k nobody can act on is k wrong.
6. Validate the clusters: size balance, separation, and whether the profiles survive interpretation.
7. Test stability: re-cluster on a different time window; unstable segments are noise shaped like clusters.
8. Name segments by their action: 'high-value at-risk' beats 'cluster 3'; the name is the strategy.
9. Attach actions and owners: each segment maps to a play with an owner and a measurable outcome.
10. Monitor drift: segments shift as customers change; quarterly re-validation keeps the map honest.

## Inputs

- Customer-level behavioral and transactional data.
- The segmentation purpose and downstream actions.
- Time windows for feature computation.
- Business constraints on segment count and size.

## Outputs

- A feature set designed for the segmentation purpose.
- Validated clusters with sizes, separation, and profiles.
- Stability tests across time windows.
- Actionable segment definitions with owners and plays.

## Key Rules

- Purpose precedes features: targeting segments and lifecycle segments are different products.
- Skewed monetary features get log transforms; untransformed spend makes clustering measure wealth only.
- k is chosen with statistics AND interpretability; an unusable optimum is wrong.
- Stability across time windows is mandatory; single-run clusters are Rorschach plots.
- Segments are named for the action they trigger; 'cluster 2' is not a strategy.
- Every segment has an owner, a play, and a metric — description without action is taxonomy.
- Segment sizes are checked against play capacity; a segment of 3 customers is a list, not a segment.
- Drift is monitored quarterly; yesterday's segments describe yesterday's customers.

## Examples

```python
"""Segmentation: RFM rules, k-means, and stability validation.

RfmRules builds explainable segments; KMeansFit clusters with a
suggested k; StabilityCheck compares segment assignments across
time windows.
"""

import math
import statistics


def RfmScores(customers: list, quantiles: int = 5) -> list:
    # customers: [{"id": str, "recency_days": int, "frequency": int, "monetary": float}]
    # Score each RFM dimension 1..quantiles (5 = best).
    def ScoreDimension(values, invert: bool) -> list:
        thresholds = statistics.quantiles(values, n=quantiles)
        scores = []
        for value in values:
            rank = sum(1 for t in thresholds if (value > t))
            scores.append(quantiles - rank if (invert) else rank + 1)
        return scores

    recency = [c["recency_days"] for c in customers]
    frequency = [c["frequency"] for c in customers]
    monetary = [math.log1p(c["monetary"]) for c in customers]   # log tames spend skew
    rScores = ScoreDimension(recency, invert=True)              # recent = high score
    fScores = ScoreDimension(frequency, invert=False)
    mScores = ScoreDimension(monetary, invert=False)
    return [{"id": c["id"], "r": r, "f": f, "m": m}
            for c, r, f, m in zip(customers, rScores, fScores, mScores)]


def RfmSegment(scores: dict) -> str:
    # Rules that name the action, not the cluster number.
    if (scores["r"] >= 4 and scores["f"] >= 4 and scores["m"] >= 4):
        return "champions"
    if (scores["r"] <= 2 and scores["f"] >= 4):
        return "high-value-at-risk"
    if (scores["r"] >= 4 and scores["f"] <= 2):
        return "new-promising"
    if (scores["r"] <= 2 and scores["f"] <= 2):
        return "dormant"
    return "core"


def KMeansFit(points: list, k: int, iterations: int = 25, seed: int = 7) -> dict:
    # Minimal k-means with deterministic seeding.
    import random
    rng = random.Random(seed)
    centroids = rng.sample(points, k)
    for _ in range(iterations):
        assignments = [min(range(k), key=lambda i: sum((p - c) ** 2 for p, c in zip(point, centroids[i])))
                       for point in points]
        for clusterIndex in range(k):
            members = [p for p, a in zip(points, assignments) if (a == clusterIndex)]
            if (members):
                centroids[clusterIndex] = [statistics.mean(dim) for dim in zip(*members)]
    return {"centroids": centroids, "assignments": assignments}


def StabilityCheck(assignmentsA: list, assignmentsB: list) -> dict:
    # Share of customers keeping their segment across windows.
    if (len(assignmentsA) != len(assignmentsB) or not assignmentsA):
        return {"stable_share": None, "reason": "mismatched or empty inputs"}
    same = sum(1 for a, b in zip(assignmentsA, assignmentsB) if (a == b))
    share = same / len(assignmentsA)
    return {"stable_share": round(share, 3),
            "verdict": "stable" if (share >= 0.8) else "unstable-rerun-or-refeature"}
```
