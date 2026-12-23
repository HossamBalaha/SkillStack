---
name: fraud-detection-pipeline-designer
description: "Design fraud detection pipelines with real-time scoring, rules plus ML hybrid architectures, label lag handling, and precision-recall economics. Use this skill when asked to build fraud detection, combine rules with ML scoring, handle delayed fraud labels, tune the review queue economics, or reduce false positives that harass good customers."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: fintech-ai-security
tags: [fraud-detection, real-time-scoring, hybrid-architecture, label-lag, precision-recall]
related: [fintech-ai-security/explainable-credit-scoring-modeler, cloud-data-architecture/real-time-feature-engineer, business-intelligence/anomaly-detection-analyst]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Fraud Detection Pipeline Designer

## When To Use

- Fraud must be detected in real time at transaction time.
- Rules and ML must combine into one decision.
- Fraud labels arrive days later and training must cope.
- False positives cost customer trust and must be tuned deliberately.
- A review queue's economics must be optimized.

## Workflow

1. Model the decision context: latency budget (milliseconds), the action space (approve, challenge, decline), and the cost matrix of each error type.
2. Design the hybrid architecture: deterministic rules for known patterns and compliance, ML for the gray zone; rules fire first, ML scores the rest.
3. Build the real-time feature pipeline: velocity features (attempts per hour), graph features (device sharing), and history features, computed at decision time.
4. Handle label lag explicitly: chargebacks arrive in 30-90 days; train on matured labels and measure model freshness against the lag.
5. Calibrate probabilities, not rankings: the threshold decision needs real probabilities; recalibrate on rolling windows.
6. Tune the thresholds by economics: the cost of a false decline (customer lifetime, support) versus fraud loss; the optimum sits where marginal costs equalize.
7. Design the review queue: capacity-constrained, precision-sorted, with analyst feedback flowing back as labels.
8. Detect drift and adversarial adaptation: fraudsters probe; score distributions and rule hit rates are monitored for shifts.
9. Close the loop: analyst dispositions become training labels; confirmed fraud patterns become candidate rules.
10. Test the whole path at production latency: a model that scores in 800ms when the budget is 100ms is a design, not a system.

## Inputs

- Transaction streams and their latency budgets.
- Historical labels (chargebacks, confirmed fraud) with their lag distribution.
- The cost matrix for errors (fraud loss versus false-decline cost).
- Analyst review capacity.

## Outputs

- A hybrid rules-plus-ML decision architecture.
- A real-time feature pipeline with velocity and graph features.
- Economically tuned thresholds with calibration.
- A label-lag training strategy and drift monitoring.

## Key Rules

- The cost matrix is explicit and signed off by the business; every threshold decision traces to it.
- Rules handle the known and the compliant; ML handles the gray zone — neither does the other's job.
- Label lag is respected: training uses matured labels only, and the freshness-versus-lag trade-off is measured.
- Probabilities are calibrated on rolling windows; rankings without calibration cannot be thresholded economically.
- False declines carry a customer-lifetime cost, not just a support ticket count; the tuning sees it.
- The review queue is capacity-aware and precision-sorted; overflow behavior is designed, not discovered.
- Fraudsters adapt: score-distribution and rule-hit drift are monitored with alerting.
- Analyst dispositions flow back into training; the loop closing is a requirement, not a nicety.

## Examples

```python
"""Hybrid fraud decisioning with economics-tuned thresholds.

Rules fire first; ML scores the gray zone; the threshold optimizes
the explicit cost matrix; label lag shapes the training set.
"""

from dataclasses import dataclass


@dataclass
class CostMatrix:
    FraudLossPerMiss: float = 200.0        # average fraud loss
    FalseDeclineCost: float = 75.0         # customer lifetime + support
    ReviewCostPerCase: float = 4.0


def RuleDecision(transaction: dict, rules: list) -> str:
    # Deterministic rules fire first: known patterns and compliance.
    for rule in rules:
        if (rule["matches"](transaction)):
            return rule["action"]           # "decline" or "approve"
    return "score"                          # gray zone goes to ML


def ScoreThreshold(maturedLabels: list, costs: CostMatrix) -> dict:
    # Sweep thresholds on matured labels; pick the economic optimum.
    best = {"threshold": None, "expected_cost": float("inf")}
    for threshold in [i / 100 for i in range(5, 96, 5)]:
        fraudMissed = 0
        goodDeclined = 0
        for case in maturedLabels:
            flagged = case["score"] >= threshold
            if (case["label"] == "fraud" and not flagged):
                fraudMissed += 1
            if (case["label"] == "good" and flagged):
                goodDeclined += 1
        expectedCost = (fraudMissed * costs.FraudLossPerMiss
                        + goodDeclined * costs.FalseDeclineCost)
        if (expectedCost < best["expected_cost"]):
            best = {"threshold": threshold, "expected_cost": expectedCost,
                    "fraud_missed": fraudMissed, "good_declined": goodDeclined}
    return best


def BuildTrainingSet(transactions: list, chargebacks: set,
                     lagDays: int, asOf: str) -> list:
    # Label lag: only transactions old enough to have matured labels.
    from datetime import datetime, timedelta
    cutoff = (datetime.fromisoformat(asOf) - timedelta(days=lagDays)).date()
    matured = [t for t in transactions if (datetime.fromisoformat(t["timestamp"]).date() <= cutoff)]
    return [{**t, "label": "fraud" if (t["id"] in chargebacks) else "good"}
            for t in matured]


def QueuePrioritization(scored: list, analystCapacity: int) -> dict:
    # Capacity-aware, precision-sorted; overflow is designed.
    ranked = sorted(scored, key=lambda t: -t["score"])
    return {
        "queued": ranked[:analystCapacity],
        "overflow_action": "approve-with-delay" if (len(ranked) > analystCapacity) else "none",
        "note": "analyst dispositions flow back as training labels",
    }
```
