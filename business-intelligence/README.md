# 📊 Business Intelligence

> Metrics that drive decisions: KPI design, SQL optimization, cohort and funnel analysis, A/B statistics, forecasting, and root-cause investigation.
> This theme contains **15 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `business-intelligence/` theme holds 15 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`ab-testing-statistician`](ab-testing-statistician/SKILL.md) | Calculate required sample sizes, design valid experiments, and interpret A/B test results with correct statistics: power analysis, sequential testing guards, and effect-size honesty | advanced | `ab-testing`, `power-analysis`, `sequential-testing`, `effect-size` | `statistical-validation-rigour`, `funnel-analysis-designer` |
| 2 | [`anomaly-detection-analyst`](anomaly-detection-analyst/SKILL.md) | Apply statistical methods to flag unusual metric spikes and drops with seasonality-aware baselines, alert thresholds, and investigation workflows | advanced | `anomaly-detection`, `seasonality`, `alerting`, `metric-monitoring` | `data-quality-anomaly-detector`, `root-cause-analyzer` |
| 3 | [`business-requirement-translator`](business-requirement-translator/SKILL.md) | Convert stakeholder requests into precise data engineering tasks: requirement elicitation, acceptance criteria, and specification writing | beginner | `requirements`, `specifications`, `acceptance-criteria`, `stakeholder-management` | `kpi-dashboard-designer`, `metric-definition-curator` |
| 4 | [`cohort-analysis-builder`](cohort-analysis-builder/SKILL.md) | Track user retention, churn, and lifetime value across acquisition or behavior cohorts with proper cohort definitions and time windows | advanced | `cohorts`, `retention`, `churn`, `ltv` | `kpi-dashboard-designer`, `customer-segmentation-analyst` |
| 5 | [`customer-segmentation-analyst`](customer-segmentation-analyst/SKILL.md) | Use clustering and rule-based methods to group customers for targeted action: feature design, cluster validation, segment stability, and actionability requirements | advanced | `segmentation`, `clustering`, `rfm`, `cluster-validation` | `cohort-analysis-builder`, `hyperparameter-tuner` |
| 6 | [`data-storyteller`](data-storyteller/SKILL.md) | Convert analytical findings into narrative-driven business presentations: message hierarchy, evidence sequencing, and audience-calibrated language | intermediate | `data-storytelling`, `narrative`, `executive-communication`, `insights` | `narrative-arc-designer`, `kpi-dashboard-designer` |
| 7 | [`data-visualization-best-practices`](data-visualization-best-practices/SKILL.md) | Apply principles of color, layout, and chart selection to build honest, readable visualizations: chart-type matching, accessible palettes, and integrity rules | beginner | `visualization`, `chart-selection`, `color-theory`, `accessibility` | `color-palette-selector`, `publication-figure-maker` |
| 8 | [`forecasting-modeler`](forecasting-modeler/SKILL.md) | Build time-series forecasting models for demand and revenue planning with proper validation, uncertainty intervals, and baseline comparisons | advanced | `forecasting`, `time-series`, `uncertainty`, `validation` | `cohort-analysis-builder`, `hyperparameter-tuner` |
| 9 | [`funnel-analysis-designer`](funnel-analysis-designer/SKILL.md) | Identify drop-off points in user journeys with ordered funnel definitions, time windows, and segment comparisons that suggest improvements | intermediate | `funnel-analysis`, `conversion`, `drop-off`, `user-journeys` | `cohort-analysis-builder`, `kpi-dashboard-designer` |
| 10 | [`kpi-dashboard-designer`](kpi-dashboard-designer/SKILL.md) | Translate business goals into measurable KPIs and dashboard layouts with clear definitions, targets, and drill-down paths | intermediate | `kpis`, `dashboards`, `metric-design`, `executive-reporting` | `metric-definition-curator`, `executive-dashboard-designer` |
| 11 | [`metric-definition-curator`](metric-definition-curator/SKILL.md) | Maintain a single source of truth for business metric logic: governed definitions, versioned changes, and deprecation of duplicate metrics | advanced | `metric-governance`, `definitions`, `single-source-of-truth`, `versioning` | `kpi-dashboard-designer`, `metadata-catalog-curator` |
| 12 | [`roi-calculator`](roi-calculator/SKILL.md) | Quantify the financial impact of data and AI initiatives with transparent assumptions, cost models, and sensitivity analysis | intermediate | `roi`, `business-case`, `cost-modeling`, `sensitivity-analysis` | `data-storyteller`, `kpi-dashboard-designer` |
| 13 | [`root-cause-analyzer`](root-cause-analyzer/SKILL.md) | Systematically drill down into metric deviations to identify underlying causes: hypothesis trees, segment decomposition, and change attribution | advanced | `root-cause`, `metric-decomposition`, `change-attribution`, `hypothesis-trees` | `anomaly-detection-analyst`, `funnel-analysis-designer` |
| 14 | [`self-service-analytics-enabler`](self-service-analytics-enabler/SKILL.md) | Design governed data exploration tools for non-technical users: semantic layers, certified datasets, guardrails, and training that make self-service safe | intermediate | `self-service`, `semantic-layer`, `certified-datasets`, `governance` | `metric-definition-curator`, `metadata-catalog-curator` |
| 15 | [`sql-query-optimizer`](sql-query-optimizer/SKILL.md) | Rewrite complex SQL queries for better execution plans: predicate structure, join order, window functions, and index alignment with measured speedups | advanced | `sql-optimization`, `execution-plans`, `indexes`, `query-rewriting` | `data-warehouse-performance-tuner`, `kpi-dashboard-designer` |

## Difficulty Breakdown

Across **15** skills in this theme, the difficulty distribution is:

- **Beginner** — 2 skill(s)
- **Intermediate** — 5 skill(s)
- **Advanced** — 8 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`kpi-dashboard-designer` → `metric-definition-curator` → `anomaly-detection-analyst`**
- **`funnel-analysis-designer` → `ab-testing-statistician` → `root-cause-analyzer`**
- **`cohort-analysis-builder` → `forecasting-modeler` → `data-storyteller`**

## Back to Master

← [Back to SkillStack README](../README.md)
