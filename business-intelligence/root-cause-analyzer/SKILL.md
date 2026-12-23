---
name: root-cause-analyzer
description: "Systematically drill down into metric deviations to identify underlying causes: hypothesis trees, segment decomposition, and change attribution. Use this skill when asked to find why a metric moved, debug a KPI change, attribute a metric shift to its drivers, or run a structured root-cause investigation on business data."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [root-cause, metric-decomposition, change-attribution, hypothesis-trees, investigation]
related: [business-intelligence/anomaly-detection-analyst, business-intelligence/funnel-analysis-designer, data-engineering/data-lineage-tracker]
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

# Root Cause Analyzer

## When To Use

- A KPI moved and the explanation is contested.
- A metric drop needs a structured investigation, not guesswork.
- A change must be attributed to its drivers (mix, rate, volume).
- Hypotheses need organizing and eliminating systematically.
- The same investigation keeps happening without a reusable method.

## Workflow

1. Verify the number first: data issues, tracking changes, and pipeline gaps explain a large share of 'business problems'.
2. Frame the deviation precisely: which metric, which window, which population, and how big versus expectation.
3. Build the hypothesis tree: data, internal changes (releases, campaigns, pricing), external events, and mix effects.
4. Decompose the metric: volume versus rate, and mix versus within-segment — a shift is one of these or a combination.
5. Test hypotheses by segment analysis: does the deviation concentrate in one platform, region, plan, or channel?
6. Quantify each candidate cause's contribution; the story must add up to the observed delta.
7. Eliminate systematically: each closed hypothesis is recorded with the evidence that killed it.
8. Name the root cause with confidence and its evidence chain; distinguish cause from correlation explicitly.
9. Write the post-incident summary: timeline, cause, contributing factors, and the preventive action.
10. Add the signature to monitoring: this deviation pattern gets an alert next time.

## Inputs

- The metric deviation: metric, window, magnitude, and expectation baseline.
- Change logs (releases, campaigns, pricing) for the window.
- Segmented data access.
- The stakeholders waiting for the answer.

## Outputs

- A hypothesis tree with tested and eliminated branches.
- A decomposition quantifying volume, rate, and mix contributions.
- The root cause with its evidence chain and confidence.
- A post-incident summary with preventive actions.

## Key Rules

- Data integrity is verified before business hypotheses open their mouths.
- The story must add up: quantified contributions reconcile to the observed delta, or the analysis is incomplete.
- Mix versus within-segment is always separated; blended aggregates hide both.
- Every eliminated hypothesis is recorded with its killing evidence — no rerunning settled questions.
- Cause is distinguished from correlation in writing; the confidence level is stated.
- Investigations end in preventive actions with owners, not just answers.
- The deviation signature joins the monitoring so history stops repeating.
- Segments are chosen from the business structure, not from whatever dimension is easiest to query.

## Examples

```python
"""Metric decomposition: mix versus rate, and contribution accounting.

DecomposeChange splits a metric shift into volume, mix, and rate
effects; Contributions must reconcile to the observed delta.
"""

from dataclasses import dataclass


@dataclass
class SegmentPeriod:
    Segment: str
    UsersBefore: float
    UsersAfter: float
    RateBefore: float      # metric per user
    RateAfter: float


def DecomposeChange(segments: list) -> dict:
    # A metric M = sum(users_s * rate_s). Change splits into volume,
    # mix, and rate effects that reconcile to the total.
    totalBefore = sum(s.UsersBefore * s.RateBefore for s in segments)
    totalAfter = sum(s.UsersAfter * s.RateAfter for s in segments)
    volumeEffect = 0.0
    rateEffect = 0.0
    for segment in segments:
        usersDelta = segment.UsersAfter - segment.UsersBefore
        mixRate = (segment.RateBefore + segment.RateAfter) / 2
        volumeEffect += usersDelta * mixRate
        rateEffect += ((segment.RateAfter - segment.RateBefore)
                       * (segment.UsersBefore + segment.UsersAfter) / 2)
    totalDelta = totalAfter - totalBefore
    residual = totalDelta - (volumeEffect + rateEffect)
    return {
        "observed_delta": round(totalDelta, 2),
        "volume_effect": round(volumeEffect, 2),
        "rate_effect": round(rateEffect, 2),
        "interaction_residual": round(residual, 2),
        "reconciles": abs(residual) <= max(abs(totalDelta) * 0.05, 1e-6),
    }


def SegmentConcentration(segments: list) -> list:
    # Which segment carries the deviation; concentration guides the drill.
    rows = []
    for segment in segments:
        before = segment.UsersBefore * segment.RateBefore
        after = segment.UsersAfter * segment.RateAfter
        rows.append({"segment": segment.Segment, "delta": round(after - before, 2)})
    return sorted(rows, key=lambda r: -abs(r["delta"]))


@dataclass
class Hypothesis:
    Statement: str
    Status: str = "open"     # open | confirmed | eliminated
    Evidence: str = ""


def InvestigationLedger(hypotheses: list) -> dict:
    # Every hypothesis is closed with evidence; nothing dangles.
    return {
        "open": [h.Statement for h in hypotheses if (h.Status == "open")],
        "confirmed": [{"hypothesis": h.Statement, "evidence": h.Evidence}
                      for h in hypotheses if (h.Status == "confirmed")],
        "eliminated": [{"hypothesis": h.Statement, "killed_by": h.Evidence}
                       for h in hypotheses if (h.Status == "eliminated")],
        "complete": all(h.Status != "open" for h in hypotheses),
    }
```
