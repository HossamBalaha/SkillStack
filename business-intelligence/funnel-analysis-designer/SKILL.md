---
name: funnel-analysis-designer
description: "Identify drop-off points in user journeys with ordered funnel definitions, time windows, and segment comparisons that suggest improvements. Use this skill when asked to analyze a conversion funnel, find where users drop off, compare funnels across segments, or quantify the impact of fixing a funnel step."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [funnel-analysis, conversion, drop-off, user-journeys, segmentation]
related: [business-intelligence/cohort-analysis-builder, business-intelligence/kpi-dashboard-designer, business-intelligence/root-cause-analyzer]
prerequisites: []
outputs: [sql, python, markdown]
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

# Funnel Analysis Designer

## When To Use

- A conversion funnel underperforms and the drop-off step is unknown.
- Funnel definitions need rigor: order, window, and attribution.
- Drop-off must be compared across segments to find the why.
- The impact of fixing a step needs quantifying before prioritization.
- An A/B test needs a funnel baseline to measure against.

## Workflow

1. Define the funnel steps as observable events, in required order; a step without an event is an opinion.
2. Set the conversion window: how long a user has to complete the funnel; state it on every chart.
3. Choose the counting unit: users or sessions; mixing them is the classic funnel bug.
4. Compute step conversion and cumulative conversion with confidence intervals on the rates.
5. Segment the funnel: device, acquisition source, and plan — the biggest drop-off may belong to one segment.
6. Analyze the biggest leak: what happens to users who leave — abandonment, retry loops, or exit to a competitor path.
7. Quantify the opportunity: moving step N's conversion to benchmark adds X completions; that number prioritizes.
8. Check for definitional traps: back-filling (steps out of order) and cross-device journeys splitting a user.
9. Baseline the funnel before any experiment so the A/B has something to compare against.
10. Monitor the funnel after shipping: the fix either moves the number or it did not.

## Inputs

- Event data covering the journey steps.
- The business definition of the conversion goal.
- Segment dimensions relevant to the product.
- Benchmark or historical conversion rates.

## Outputs

- A funnel definition: steps, order, window, and counting unit.
- Step and cumulative conversion with confidence intervals.
- Segment comparisons isolating the leaking populations.
- An opportunity quantification per fixable step.

## Key Rules

- Steps are observable events in required order; an unmeasurable step is not in the funnel.
- The conversion window is stated on every chart; windowless funnels are inkblots.
- One counting unit per funnel (users or sessions); mixing them double-counts or drops journeys.
- Rates carry confidence intervals; a 2-point drop on 80 users is weather, not signal.
- Segment before concluding; aggregate drop-offs hide the population with the actual problem.
- Back-filling and out-of-order steps are handled explicitly by the query, not by hope.
- Every fix candidate is quantified in completions gained, not percentage points alone.
- The funnel is baselined before experiments and monitored after fixes.

## Examples

```python
"""Funnel computation with ordering, windows, and opportunity sizing.

FunnelSteps validates ordered completion within the window;
ConversionRates computes per-step and cumulative; Opportunity
sizes the prize for fixing a step.
"""

from dataclasses import dataclass


@dataclass
class FunnelDefinition:
    Steps: list           # ordered event names
    WindowHours: int      # time allowed from first to last step
    Unit: str = "user"    # "user" or "session"


def OrderedCompletion(userEvents: list, funnel: FunnelDefinition) -> int:
    # The deepest step reached in order within the window.
    events = sorted(userEvents, key=lambda e: e["timestamp"])
    bestStep = 0
    stepIndex = 0
    windowStart = None
    for event in events:
        if (stepIndex < len(funnel.Steps) and event["name"] == funnel.Steps[stepIndex]):
            if (stepIndex == 0):
                windowStart = event["timestamp"]
            elif ((event["timestamp"] - windowStart).total_seconds() > funnel.WindowHours * 3600):
                continue          # outside the window: does not count
            stepIndex += 1
            bestStep = stepIndex
    return bestStep


def ConversionRates(stepCounts: dict, entrants: int) -> list:
    # Per-step conversion (from previous step) and cumulative.
    rows = []
    previous = entrants
    for index, (step, count) in enumerate(stepCounts.items(), 1):
        stepRate = count / max(previous, 1)
        rows.append({
            "step": step,
            "users": count,
            "step_conversion": round(stepRate, 4),
            "cumulative_conversion": round(count / max(entrants, 1), 4),
            "drop_off": previous - count,
        })
        previous = count
    return rows


def WilsonInterval(successes: int, trials: int, z: float = 1.96) -> tuple:
    # Confidence interval for a rate that respects small samples.
    if (trials == 0):
        return (0.0, 0.0)
    p = successes / trials
    denominator = 1 + z ** 2 / trials
    center = (p + z ** 2 / (2 * trials)) / denominator
    margin = z * ((p * (1 - p) / trials + z ** 2 / (4 * trials ** 2)) ** 0.5) / denominator
    return (round(max(0.0, center - margin), 4), round(min(1.0, center + margin), 4))


def Opportunity(stepDropOff: int, benchmarkRate: float, currentRate: float) -> dict:
    # Completions gained by moving one step to benchmark.
    gained = stepDropOff * (benchmarkRate - currentRate)
    return {"step_drop_off": stepDropOff, "current_rate": currentRate,
            "benchmark_rate": benchmarkRate, "completions_gained": round(max(gained, 0))}
```
