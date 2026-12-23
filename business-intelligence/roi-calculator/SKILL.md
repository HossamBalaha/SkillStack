---
name: roi-calculator
description: "Quantify the financial impact of data and AI initiatives with transparent assumptions, cost models, and sensitivity analysis. Use this skill when asked to calculate ROI for a data project, build a business case for AI investment, model costs and benefits with sensitivity ranges, or present financial impact to a finance committee."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [roi, business-case, cost-modeling, sensitivity-analysis, investment-justification]
related: [business-intelligence/data-storyteller, business-intelligence/kpi-dashboard-designer, llmops-production/llm-cost-optimizer]
prerequisites: []
outputs: [python, markdown]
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

# ROI Calculator

## When To Use

- A data or AI initiative needs a business case.
- ROI must be computed with transparent, challengeable assumptions.
- Costs (build and run) must be modeled fully.
- Benefits need ranges and sensitivity analysis, not single points.
- A finance review requires defensible numbers.

## Workflow

1. Model the full costs: build (people, licenses) and run (compute, maintenance, support) over the investment horizon.
2. Categorize the benefits honestly: hard savings (measurable cost reductions), revenue enablement (measurable lifts), and soft benefits (labeled as such, never summed with hard ones).
3. Write every assumption as a row: value, source, and confidence — an assumption without a source is a wish.
4. Compute the base case: annualized benefit, total cost, payback period, and NPV at the company's discount rate.
5. Run the sensitivity analysis: vary each major assumption to its low and high; identify which assumptions the decision actually hinges on.
6. Compute the break-even: the minimum benefit at which the project pays for itself; show how plausible that minimum is.
7. Include the do-nothing cost: the status quo has a price; inaction is an investment too.
8. Stress-test with a skeptic pass: the strongest challenge to each assumption, answered in the model.
9. Present with ranges and the pivotal assumptions named; point estimates pretend certainty finance will not respect.
10. Track realized versus promised post-launch; the organization's next case is judged by this one's honesty.

## Inputs

- The initiative's scope, timeline, and resource needs.
- Cost data: licenses, compute, and people rates.
- Benefit estimates with their sources.
- The company's discount rate and investment horizon.

## Outputs

- A cost model covering build and run over the horizon.
- A benefit model with categorized hard and soft effects.
- Base-case ROI, payback, and NPV with sensitivity analysis.
- Break-even and do-nothing cost analysis.

## Key Rules

- Every assumption carries a source and a confidence rating; unsourced assumptions are labeled wishes.
- Hard benefits, revenue enablement, and soft benefits are never summed into one number; the categories are reported separately.
- Sensitivity analysis names the pivotal assumptions the decision hinges on.
- The do-nothing cost is modeled; the status quo is not free.
- Point estimates are replaced by ranges; false precision dies in the finance review anyway.
- Build costs AND run costs are included; maintenance-free projects exist only in slides.
- Break-even plausibility is argued, not just computed.
- Realized versus promised is tracked post-launch; the next business case inherits this one's credibility.

## Examples

```python
"""ROI computation with sensitivity analysis and honest categories.

Costs cover build and run; benefits stay categorized; the
sensitivity pass names the assumptions the decision hinges on.
"""

from dataclasses import dataclass


@dataclass
class Assumption:
    Name: str
    Value: float
    Low: float
    High: float
    Source: str
    Confidence: str      # "measured", "estimated", "wished"


def AnnualCosts(buildOneTime: float, runMonthly: float, horizonYears: float = 3) -> dict:
    # Full cost over the horizon: build once, run forever.
    runTotal = runMonthly * 12 * horizonYears
    return {"build": round(buildOneTime, 2),
            "run": round(runTotal, 2),
            "total": round(buildOneTime + runTotal, 2)}


def Benefits(hardSavingsAnnual: float, revenueLiftAnnual: float,
             horizonYears: float = 3) -> dict:
    # Categories reported separately; soft benefits never join the sum.
    hard = hardSavingsAnnual * horizonYears
    revenue = revenueLiftAnnual * horizonYears
    return {"hard_savings": round(hard, 2),
            "revenue_enablement": round(revenue, 2),
            "hard_total": round(hard + revenue, 2),
            "note": "soft benefits (time saved, morale) listed narratively, never summed"}


def Roi(benefitTotal: float, costTotal: float, discountRate: float = 0.10,
        horizonYears: float = 3) -> dict:
    # ROI, payback, and NPV at the company's rate.
    netBenefit = benefitTotal - costTotal
    # Simple NPV: benefits spread evenly, costs paid up front.
    annualBenefit = benefitTotal / horizonYears
    npv = -costTotal + sum(annualBenefit / ((1 + discountRate) ** (year + 1))
                           for year in range(int(horizonYears)))
    return {"roi_percent": round(100 * netBenefit / max(costTotal, 1e-9), 1),
            "payback_months": round(12 * costTotal / max(annualBenefit, 1e-9), 1) if (annualBenefit > 0) else None,
            "npv": round(npv, 2)}


def Sensitivity(assumptions: list, evaluate) -> list:
    # Which assumptions move the answer: low/base/high per assumption.
    rows = []
    for assumption in assumptions:
        outcomes = {}
        for label, value in (("low", assumption.Low), ("base", assumption.Value), ("high", assumption.High)):
            outcomes[label] = round(evaluate({assumption.Name: value}), 1)
        swing = abs(outcomes["high"] - outcomes["low"])
        rows.append({"assumption": assumption.Name, "confidence": assumption.Confidence,
                     "outcomes": outcomes, "swing": round(swing, 1)})
    return sorted(rows, key=lambda r: -r["swing"])


def BreakEven(benefitAnnual: float, costTotal: float) -> dict:
    # The minimum benefit that pays for the project.
    return {"cost_total": round(costTotal, 2),
            "breakeven_benefit_annual": round(costTotal / 3, 2),
            "current_estimate": round(benefitAnnual, 2),
            "cushion_ratio": round(benefitAnnual / max(costTotal / 3, 1e-9), 2)}
```
