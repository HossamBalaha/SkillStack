---
name: explainable-credit-scoring-modeler
description: "Build credit scoring models with regulatory-grade explainability: adverse action reasons, monotonic constraints, disparate impact testing, and scorecard formats. Use this skill when asked to build a credit risk model, generate adverse action reason codes, enforce monotonic feature behavior, test a scoring model for fairness, or document a model for credit regulation."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: fintech-ai-security
tags: [credit-scoring, adverse-action, monotonic-constraints, scorecards, fair-lending]
related: [ai-security-compliance/ai-bias-fairness-auditor, ml-engineering/model-explainer, fintech-ai-security/fraud-detection-pipeline-designer]
prerequisites: []
outputs: [python, markdown]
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

# Explainable Credit Scoring Modeler

## When To Use

- A credit scoring model must be built with explainability by design.
- Adverse action reason codes are legally required and must be accurate.
- Feature behavior must be monotonic (more debt should never help).
- The model needs disparate impact testing for fair lending.
- A regulator or model risk team requires documentation.

## Workflow

1. Start from the regulatory frame: the model must support adverse action notices, fair lending review, and model risk management documentation.
2. Engineer transparent features: bureau tradelines, utilization, delinquencies — features a consumer can recognize in their own report.
3. Enforce monotonicity constraints: the relationship between a feature and risk must move in one direction (higher utilization never lowers predicted risk); constraints are declared, not hoped for.
4. Choose the model class for the context: scorecards and logistic regression for maximum transparency; gradient boosting with constraints when performance justifies the explainability work.
5. Calibrate to probabilities: risk tiers and cutoffs need real probabilities; calibration is verified on holdout windows.
6. Generate adverse action reason codes that match the decision: rank the features that most contributed to THIS applicant's adverse outcome, expressed in consumer-legible language.
7. Test for disparate impact: proxy analysis, standardized mean differences, and adverse impact ratios by protected class where data permits; findings go to compliance.
8. Validate out-of-time: train on older windows, test on recent ones; credit data drifts with the economy.
9. Document the model risk file: development data, alternatives considered, constraints, validation results, and monitoring plan.
10. Monitor in production: score drift, feature drift, calibration decay, and outcome analysis by segment — with retraining triggers.

## Inputs

- Credit application and bureau data with their features.
- Historical performance labels (default, delinquency).
- The regulatory context and adverse action requirements.
- Protected-class data availability for testing (or proxy approach).

## Outputs

- A scoring model with monotonic constraints and verified calibration.
- Accurate adverse action reason codes ranked per decision.
- Disparate impact test results with compliance handoff.
- A model risk file and production monitoring plan.

## Key Rules

- Monotonicity is enforced by the model, not observed afterward; non-monotone credit behavior cannot ship.
- Adverse action reasons match the individual decision and use consumer-legible language; generic reasons are compliance defects.
- Probabilities are calibrated and the calibration is verified on out-of-time data.
- Disparate impact testing runs before deployment and on every retrain; results route to compliance.
- Features are recognizable to the consumer from their own report; opaque features complicate adverse action to the point of exclusion.
- Out-of-time validation is mandatory; random splits flatter credit models into production incidents.
- The model risk file documents alternatives considered and why this model won.
- Monitoring covers score drift, calibration decay, and segment outcomes, with defined retraining triggers.

## Examples

```python
"""Credit scoring with monotonic features and adverse action reasons.

MonotonicDirection declares the enforced relationship; the reason
codes rank per-decision feature contributions in consumer language.
"""

from dataclasses import dataclass


# Enforced monotonicity: sign of the feature-risk relationship.
MONOTONIC_FEATURES = {
    "utilization_ratio": +1,      # higher utilization -> higher risk
    "delinquencies_24m": +1,      # more delinquencies -> higher risk
    "months_on_file": -1,         # longer history -> lower risk
    "inquiries_6m": +1,           # more inquiries -> higher risk
}


def ValidateMonotonicity(partialDependence: dict) -> list:
    # The constraint is verified on the fitted model, not assumed.
    violations = []
    for feature, direction in MONOTONIC_FEATURES.items():
        curve = partialDependence.get(feature, [])
        for i in range(1, len(curve)):
            delta = curve[i] - curve[i - 1]
            if (direction * delta < -1e-6):
                violations.append({"feature": feature, "position": i,
                                   "moved": round(delta, 6)})
    return violations


CONSUMER_LANGUAGE = {
    "utilization_ratio": "The balances on your revolving accounts are high relative to your credit limits",
    "delinquencies_24m": "There are recent delinquent payments on your credit report",
    "inquiries_6m": "There have been multiple recent inquiries on your credit report",
    "months_on_file": "Your credit history is relatively short",
}


def AdverseActionReasons(contributions: dict, topN: int = 4) -> list:
    # Rank THIS decision's negative contributions; translate for the notice.
    negative = {feature: weight for feature, weight in contributions.items()
                if (weight > 0)}
    ranked = sorted(negative, key=lambda f: -negative[f])[:topN]
    return [CONSUMER_LANGUAGE.get(f, f"The factor: {f}") for f in ranked]


def AdverseImpactRatio(approvalByGroup: dict) -> dict:
    # Four-fifths rule screening per group (statistical screen, not a verdict).
    rates = {g: approved / max(total, 1) for g, (approved, total) in approvalByGroup.items()}
    if (not rates):
        return {}
    best = max(rates.values())
    return {group: {"rate": round(rate, 4),
                    "ratio_vs_best": round(rate / best, 3) if (best) else None,
                    "screens_adverse": (rate / best) < 0.8 if (best) else False}
            for group, rate in rates.items()}


def CalibrationCheck(scoredBins: list) -> dict:
    # Predicted versus observed default rate per score decile.
    rows = []
    for bin_ in scoredBins:
        rows.append({"bin": bin_["label"],
                     "predicted": round(bin_["mean_predicted"], 4),
                     "observed": round(bin_["observed_rate"], 4),
                     "abs_gap": round(abs(bin_["mean_predicted"] - bin_["observed_rate"]), 4)})
    worst = max(rows, key=lambda r: r["abs_gap"]) if (rows) else None
    return {"deciles": rows, "worst_gap": worst}
```
