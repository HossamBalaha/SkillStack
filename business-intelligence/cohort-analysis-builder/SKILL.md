---
name: cohort-analysis-builder
description: "Track user retention, churn, and lifetime value across acquisition or behavior cohorts with proper cohort definitions and time windows. Use this skill when asked to build a retention or churn analysis, define cohorts for a product, compute LTV by cohort, or interpret cohort curves and their pitfalls."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [cohorts, retention, churn, ltv, survival-analysis]
related: [business-intelligence/kpi-dashboard-designer, business-intelligence/customer-segmentation-analyst, business-intelligence/anomaly-detection-analyst]
prerequisites: []
outputs: [sql, python, markdown]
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

# Cohort Analysis Builder

## When To Use

- Retention must be measured across signup or behavior cohorts.
- Churn definitions need rigor: who counts as churned, and when.
- LTV by cohort needs computing with honest accounting.
- Cohort curves need interpretation, including survivorship bias.
- Product changes must be evaluated against cohort behavior.

## Workflow

1. Define the cohort axis: acquisition date, first-action, or a behavior trigger — the axis defines the story.
2. Define the event of interest precisely: active, converted, or paid; vague events poison every downstream number.
3. Define the time windows: period length (day, week, month) and the maximum horizon; state them on every chart.
4. Build the cohort matrix: cohort, period index, users at start, and users active — the triangle every retention chart draws from.
5. Compute retention as a share of the cohort's initial size; late periods shrink as cohorts age — incomplete cohorts are marked.
6. Define churn operationally: absence for N consecutive periods, cancellation, or both; the definition changes the numbers more than the data does.
7. Compute LTV with the accounting stated: revenue window, margin basis, and discounting; unspoken assumptions make LTV a rumor.
8. Check for survivorship and selection effects: the cohorts you can measure are the ones that survived to be measured.
9. Segment the curves: one aggregate curve hides the segments that churn differently.
10. Present with the definitions attached: a retention chart without its definitions is a Rorschach test.

## Inputs

- Event or subscription data with user identifiers and timestamps.
- The product's activation and churn semantics.
- Revenue data for LTV computations.
- The time horizon that matters for decisions.

## Outputs

- A cohort definition set: axis, event, window, and horizon.
- Retention curves and the cohort matrix behind them.
- Churn and LTV computations with their accounting stated.
- Segmented views and their interpretation with pitfalls flagged.

## Key Rules

- Cohort, event, and window definitions are printed with the analysis; unstated definitions are unfalsifiable.
- Incomplete cohorts (young periods) are marked, never averaged in as if complete.
- Churn is operational, not emotional: N periods of absence or a cancellation event, decided in advance.
- LTV states its accounting: window, margin basis, discounting — every hidden assumption halves the number's meaning.
- Aggregate curves are always shown with at least one segmentation; blended curves lie politely.
- Survivorship bias is checked: the cohorts you measure are the ones that survived.
- Retention is computed against the cohort's initial size, not the shrinking survivors.
- Curves compare like periods: a 6-month-old cohort and a 2-month-old cohort share no row.

## Examples

```python
"""Cohort retention, churn, and LTV computations.

BuildMatrix computes the cohort triangle; RetentionCurve normalizes
against initial sizes; Churn applies the operational definition.
"""

from collections import defaultdict


def BuildMatrix(events: list, periodDays: int, maxPeriods: int) -> dict:
    # events: [{"user_id": str, "cohort_start": date, "active_date": date}]
    # Matrix[cohort][periodIndex] = set of active users.
    matrix = defaultdict(lambda: defaultdict(set))
    cohortSizes = defaultdict(set)
    for event in events:
        cohortKey = event["cohort_start"].isoformat()
        cohortSizes[cohortKey].add(event["user_id"])
        offsetDays = (event["active_date"] - event["cohort_start"]).days
        periodIndex = offsetDays // periodDays
        if (0 <= periodIndex <= maxPeriods):
            matrix[cohortKey][periodIndex].add(event["user_id"])
    return {"matrix": {c: {p: len(users) for p, users in periods.items()}
                       for c, periods in matrix.items()},
            "cohort_sizes": {c: len(users) for c, users in cohortSizes.items()}}


def RetentionCurve(matrix: dict, cohortKey: str) -> list:
    # Retention = active users / cohort's initial size, by period.
    sizes = matrix["cohort_sizes"]
    initial = sizes.get(cohortKey, 0)
    if (not initial):
        return []
    periods = matrix["matrix"].get(cohortKey, {})
    return [{"period": p, "retention": round(periods.get(p, 0) / initial, 4)} for p in range(8)]


def ChurnedByDefinition(activityByPeriod: dict, inactiveThreshold: int) -> bool:
    # Operational churn: absence for N consecutive periods.
    consecutive = 0
    for period in sorted(activityByPeriod):
        if (not activityByPeriod[period]):
            consecutive += 1
            if (consecutive >= inactiveThreshold):
                return True
        else:
            consecutive = 0
    return False


def LifetimeValue(revenuesByPeriod: dict, marginRate: float,
                  discountRateAnnual: float, horizonMonths: int) -> dict:
    # LTV with the accounting stated: margin basis and discounting.
    monthlyDiscount = (1 + discountRateAnnual) ** (1 / 12) - 1
    ltv = 0.0
    for month in range(1, horizonMonths + 1):
        revenue = revenuesByPeriod.get(month, 0.0)
        discounted = revenue * marginRate / ((1 + monthlyDiscount) ** month)
        ltv += discounted
    return {"ltv": round(ltv, 2), "margin_rate": marginRate,
            "discount_annual": discountRateAnnual, "horizon_months": horizonMonths}
```
