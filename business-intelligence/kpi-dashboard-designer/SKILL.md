---
name: kpi-dashboard-designer
description: "Translate business goals into measurable KPIs and dashboard layouts with clear definitions, targets, and drill-down paths. Use this skill when asked to design a KPI dashboard, define metrics from business objectives, choose the right visualization per KPI, or restructure a cluttered executive dashboard."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [kpis, dashboards, metric-design, executive-reporting, drill-downs]
related: [business-intelligence/metric-definition-curator, data-storytelling/executive-dashboard-designer, business-intelligence/data-visualization-best-practices]
prerequisites: []
outputs: [markdown, yaml, python]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# KPI Dashboard Designer

## When To Use

- Leadership asks for a dashboard and the goals behind it are unclear.
- KPIs need definitions, owners, and targets — not just charts.
- An existing dashboard is cluttered and nobody trusts it.
- Metrics must ladder from strategic goals to team actions.
- Dashboard refresh and alerting expectations need defining.

## Workflow

1. Start from the decision: what action will someone take from this screen; no decision, no tile.
2. Ladder the goals: strategic objective, contributing outcomes, and the controllable inputs — KPIs attach to the levels.
3. Define every KPI in a metric contract: name, formula, source, owner, target, and cadence.
4. Choose the visual per KPI type: trend for time series, single number plus sparkline for status, distribution for composition.
5. Design the layout by attention: top-left carries the one number that matters; severity flows down and right.
6. Add targets and bands to every KPI: a number without a reference is trivia.
7. Design the drill path: tile, time period, segment, and finally the raw records — three clicks to truth.
8. Limit tiles to what fits one screen; overflow goes to a second audience or the bin.
9. Define alerts and refresh cadence per KPI class; operational KPIs page, strategic KPIs report weekly.
10. Review usage quarterly: tiles nobody clicks retire; questions people ask get tiles.

## Inputs

- The business objectives and the decisions they drive.
- The audience (executive, operational, or team) and their cadence.
- The data sources available and their freshness.
- Existing dashboards and their complaints.

## Outputs

- A KPI definition set (metric contracts) laddered to objectives.
- A dashboard layout with visual choices and attention ordering.
- Drill-down paths from tile to raw records.
- Refresh and alerting configuration per KPI class.

## Key Rules

- Every tile names the decision it serves; no decision, no tile.
- Every KPI has an owner, a formula, a source, and a target — missing any one makes it a number, not a KPI.
- Top-left is the number that matters; layout follows attention, not organizational charts.
- One screen per audience; overflow is a second dashboard, not a scroll.
- Numbers carry references: targets, bands, or prior periods — naked numbers are trivia.
- Three clicks from any tile to the raw records; deeper is a defect.
- Operational KPIs alert, strategic KPIs brief; confusing the two burns trust.
- Usage is reviewed quarterly; unused tiles retire with a ceremony.

## Examples

```yaml
# KPI dashboard specification (excerpt).
dashboard: revenue-operations-review
audience: "VP Revenue, weekly"
decision_served: "reallocate pipeline investment between segments weekly"
kpis:
  - id: net_new_arr
    display: "Net New ARR (weekly)"
    formula: "sum(new_arr) - sum(churned_arr) over ISO week"
    source: "warehouse.fct_arr_movements"
    owner: "revops-lead"
    target: ">= $250k/week (Q4 plan)"
    visual: "single number + 12-week sparkline"
    bands: {green: ">= 100% of target", yellow: "80-99%", red: "< 80%"}
    drill: ["segment breakdown", "rep-level movements", "raw movements"]
  - id: pipeline_coverage
    display: "Pipeline Coverage (next quarter)"
    formula: "open_pipeline / quota next quarter"
    source: "warehouse.fct_opportunities"
    owner: "sales-operations"
    target: "3.0x - 4.0x"
    visual: "gauge with target band"
    drill: ["stage distribution", "segment", "raw opportunities"]
layout:
  - row: [net_new_arr, pipeline_coverage]   # the two numbers that drive the decision
  - row: [segment_trend, rep_leaderboard]   # the breakdowns that answer "where"
alerts:
  net_new_arr: {condition: "red for 2 consecutive weeks", route: "vp-revenue, weekly brief"}
  pipeline_coverage: {condition: "< 2.5x", route: "revops channel, immediate"}
refresh:
  warehouse: "hourly"
  dashboard: "on load, cached 15 minutes"
```
