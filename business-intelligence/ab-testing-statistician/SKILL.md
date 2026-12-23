---
name: ab-testing-statistician
description: "Calculate required sample sizes, design valid experiments, and interpret A/B test results with correct statistics: power analysis, sequential testing guards, and effect-size honesty. Use this skill when asked to design an A/B test, compute sample size and power, analyze test results, avoid peeking and p-hacking, or decide when a test has enough evidence to ship."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [ab-testing, power-analysis, sequential-testing, effect-size, statistics]
related: [ml-engineering/statistical-validation-rigour, business-intelligence/funnel-analysis-designer, business-intelligence/metric-definition-curator]
prerequisites: []
outputs: [python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# A/B Testing Statistician

## When To Use

- An A/B test must be designed with a valid sample size.
- Results must be interpreted without peeking or p-hacking.
- Sequential testing needs its false-positive cost accounted.
- Effect sizes and confidence intervals need honest reporting.
- A shipping decision needs statistical rigor behind it.

## Workflow

1. Define the hypothesis and primary metric before any traffic flows; the primary metric is one number, chosen in advance.
2. Compute the minimum detectable effect: the smallest change worth shipping, decided by the business, not the data.
3. Run the power analysis: sample size per arm from baseline rate, MDE, significance level, and power (0.8 standard).
4. Choose the unit of randomization and analysis consistently: user-randomized means user-analyzed; mismatching them breaks the statistics.
5. Guard against peeking: fix the sample size and analyze once, or use a sequential method with adjusted thresholds — never repeated t-tests.
6. Check the assumptions before the test: split integrity (SRM check), metric variance, and novelty effects.
7. Analyze with effect size and confidence interval, not just significance: a tiny significant effect is still tiny.
8. Report honestly: no significant difference is a valid result, not a failed test.
9. Compute the cost of the test duration: traffic spent experimenting is traffic not shipping; the trade-off is explicit.
10. Archive every test — including nulls — with its design and results; the archive is the org's learning curve.

## Inputs

- The primary metric and its baseline value and variance.
- The minimum detectable effect that matters to the business.
- Traffic volumes and test-duration tolerance.
- Significance and power conventions in use.

## Outputs

- A test design: hypothesis, primary metric, MDE, and sample size per arm.
- A power analysis with its assumptions stated.
- Analysis with effect sizes, confidence intervals, and decision rules.
- A test archive including null results.

## Key Rules

- One primary metric, chosen before the test; metric shopping after data collection is p-hacking.
- Sample size comes from power analysis, not patience; underpowered tests mostly measure noise.
- Peeking is guarded: fixed horizons or proper sequential adjustments, never repeated peek-and-stop.
- SRM checks run before analysis; a broken split invalidates everything downstream.
- Effect sizes and confidence intervals accompany every p-value; significance without size is a category error.
- No-difference is a result and is archived, not buried.
- Randomization unit equals analysis unit; mixing them manufactures or destroys significance.
- Test costs (traffic, time) are stated next to the design; experimentation is not free.

## Examples

```python
"""A/B test statistics: power, sequential guards, and honest reporting.

SampleSizePerArm computes the design; SequentialBounds applies
always-valid inference; EffectReport refuses significance-only
conclusions.
"""

import math


def SampleSizePerArm(baselineRate: float, mdeRelative: float,
                     alpha: float = 0.05, power: float = 0.8) -> dict:
    # Two-proportion test sample size per arm.
    p1 = baselineRate
    p2 = baselineRate * (1 + mdeRelative)
    pBar = (p1 + p2) / 2
    zAlpha = 1.959964            # two-sided 95%
    zBeta = 0.8416212            # power 0.8
    numerator = (zAlpha * math.sqrt(2 * pBar * (1 - pBar))
                 + zBeta * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    denominator = (p2 - p1) ** 2
    n = math.ceil(numerator / denominator)
    return {"sample_per_arm": n, "baseline": p1, "expected": p2,
            "mde_relative": mdeRelative, "power": power}


def SequentialBounds(alpha: float, numberOfPeeks: int) -> list:
    # Pocock-style adjusted per-peek alpha for always-valid inference.
    if (numberOfPeeks < 2):
        return [alpha]
    adjusted = alpha / (2 * (1 - (1 - alpha) ** (1 / numberOfPeeks))) / 2
    return [round(adjusted, 4)] * numberOfPeeks


def SrmCheck(assignedA: int, assignedB: int, expectedShare: float = 0.5) -> dict:
    # Sample ratio mismatch: a broken split invalidates the test.
    total = assignedA + assignedB
    if (total == 0):
        return {"ok": False, "reason": "no traffic"}
    observed = assignedA / total
    z = (observed - expectedShare) / math.sqrt(expectedShare * (1 - expectedShare) / total)
    return {"observed_share_a": round(observed, 4), "z": round(z, 2),
            "ok": abs(z) < 3, "note": "z beyond 3 signals a broken randomization"}


def EffectReport(conversionsA: int, usersA: int, conversionsB: int, usersB: int) -> dict:
    # Lift with a confidence interval; significance without size is rejected.
    pA = conversionsA / max(usersA, 1)
    pB = conversionsB / max(usersB, 1)
    se = math.sqrt(pA * (1 - pA) / max(usersA, 1) + pB * (1 - pB) / max(usersB, 1))
    lift = pB - pA
    zStat = lift / se if (se > 0) else 0.0
    return {
        "control": round(pA, 4), "treatment": round(pB, 4),
        "absolute_lift": round(lift, 4),
        "relative_lift": round(lift / pA, 4) if (pA > 0) else None,
        "ci_95": (round(lift - 1.96 * se, 4), round(lift + 1.96 * se, 4)),
        "z": round(zStat, 2),
        "significant_at_95": abs(zStat) > 1.96,
        "decision_note": "judge the interval's practical size, not just significance",
    }
```
