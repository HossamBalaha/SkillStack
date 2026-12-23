---
name: metric-definition-curator
description: "Maintain a single source of truth for business metric logic: governed definitions, versioned changes, and deprecation of duplicate metrics. Use this skill when asked to standardize metric definitions, build a metrics catalog, resolve conflicting metric numbers between teams, or govern metric changes across an organization."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [metric-governance, definitions, single-source-of-truth, versioning, semantic-layer]
related: [business-intelligence/kpi-dashboard-designer, cloud-data-architecture/metadata-catalog-curator, cloud-data-architecture/data-contract-enforcer]
prerequisites: []
outputs: [yaml, python, markdown]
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

# Metric Definition Curator

## When To Use

- Two dashboards show different numbers for the same metric.
- Metric definitions live in scattered SQL and tribal memory.
- A semantic layer or metrics catalog needs governing.
- Metric changes need versioning and communication.
- Duplicate metrics need consolidation and deprecation.

## Workflow

1. Inventory the metric sprawl: every name, formula, and owner across dashboards, reports, and headless SQL.
2. Cluster the duplicates: same intent, different formulas — the cluster becomes one governed metric.
3. Write the canonical definition per metric: formula, dimensions, filters, grain, owner, and refresh source.
4. Implement the definition once in a semantic layer or shared model; dashboards reference it, never rewrite it.
5. Version every change: what changed, why, who approved, and when it took effect.
6. Communicate breaking changes: affected dashboards get migration notes before the change lands.
7. Deprecate duplicates loudly: old names redirect with a warning for one quarter, then die.
8. Certify the governed set: a metric without an owner and a definition is provisional, labeled as such.
9. Audit usage: which governed metrics are consumed, by whom — unused definitions are candidates for retirement.
10. Run a metrics review board: new definitions and changes get lightweight approval, weekly cadence.

## Inputs

- The existing metric landscape: dashboards, reports, and SQL.
- The semantic layer or modeling platform in use.
- Metric owners and the governance structure.
- Affected downstream consumers.

## Outputs

- A governed metric catalog with canonical definitions.
- A single implementation in the semantic layer.
- A versioning and change-communication process.
- A deprecation path for duplicate metrics.

## Key Rules

- One metric, one definition, one implementation; everything else is a view.
- Every definition carries an owner, a formula, a grain, and a refresh source — provisional metrics are labeled provisional.
- Changes are versioned with approvals; silent formula edits are how trust dies.
- Breaking changes reach affected dashboards before they land, with migration notes.
- Duplicates deprecate loudly: redirect, warn for a quarter, then remove.
- Usage is audited; an ungoverned metric nobody consumes is retired, not maintained.
- The certification label is earned: owner plus definition plus tests, or it stays provisional.
- The review board is lightweight and weekly; heavyweight governance produces shadow metrics.

## Examples

```yaml
# Governed metric definition (canonical, versioned).
metric_id: net_new_arr
name: "Net New ARR"
status: certified            # certified | provisional | deprecated
owner: revops-lead
definition:
  formula: "sum(new_arr) - sum(churned_arr)"
  grain: "weekly, ISO week"
  filters: "all customer segments; excludes internal test accounts"
  dimensions: [segment, region, plan]
  source_model: "warehouse.fct_arr_movements"
  refresh: "hourly from the ARR movements fact"
implementation:
  layer: "semantic-layer/metrics/arr.yml@v14"
  tests:
    - "weekly sum reconciles with finance close within 0.5%"
    - "no negative weekly values without a linked churn event"
history:
  - version: 3
    date: "2026-11-02"
    change: "excluded internal test accounts from the filter"
    approved_by: "metrics-review-board"
    migration: "dashboards reading raw fct_arr_movements must adopt the filter"
  - version: 2
    date: "2026-07-14"
    change: "grain moved from calendar month to ISO week"
    approved_by: "metrics-review-board"
deprecated_aliases:
  - name: "new_arr_net"
    deprecated_on: "2026-08-01"
    redirects_until: "2026-11-01"
consumers:
  dashboards: ["revenue-operations-review", "board-pack"]
  alerts: ["weekly-arr-brief"]
```
