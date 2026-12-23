---
name: data-visualization-best-practices
description: "Apply principles of color, layout, and chart selection to build honest, readable visualizations: chart-type matching, accessible palettes, and integrity rules. Use this skill when asked to design charts, choose the right visualization for data, build accessible dashboards, or audit visualizations for misleading design."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [visualization, chart-selection, color-theory, accessibility, chart-integrity]
related: [visualization/color-palette-selector, visualization/publication-figure-maker, frontend-ui-ux/accessibility-implementation]
prerequisites: []
outputs: [python, markdown]
difficulty: beginner
estimated_tokens: 1500
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Data Visualization Best Practices

## When To Use

- Charts must communicate clearly, not just render.
- Chart type selection needs principles, not habit.
- Palettes must be colorblind-safe and print-safe.
- Visualizations must not mislead (truncated axes, cherry-picked windows).
- A visualization style guide is being written.

## Workflow

1. Start from the question: comparison, distribution, composition, relationship, or trend — the question selects the chart family.
2. Match chart to data: bars for categorical comparison, lines for time, scatter for relationships, histograms for distributions.
3. Ban the pie above three slices: composition with more parts becomes a stacked bar or a table.
4. Choose the accessible palette: colorblind-safe, distinguishable in grayscale, and consistent semantic meaning across the product.
5. Enforce integrity rules: honest axes (zero-baseline for bars), no dual axes without labels, and no cherry-picked windows.
6. Declutter: remove gridline noise, redundant labels, and 3D effects; ink serves the message.
7. Order data meaningfully: by value or by logic, never by alphabet unless the alphabet IS the logic.
8. Annotate the takeaway: titles state the finding, not the variable ('Churn doubled after pricing change', not 'Churn by month').
9. Test in grayscale and at thumbnail size; a chart that needs full-screen color fails the dashboard.
10. Codify in a style guide: chart families, palettes, and integrity rules as a living document with examples.

## Inputs

- The data and the question it must answer.
- The viewing context (dashboard, print, presentation).
- Brand constraints on color.
- Existing charts for audit if applicable.

## Outputs

- Chart-type decisions matched to questions.
- An accessible, semantically consistent palette.
- Integrity rules applied (axes, windows, dual axes).
- A visualization style guide with good and bad examples.

## Key Rules

- The question picks the chart family; convenience picks nothing.
- Bars start at zero; a truncated bar axis manufactures a trend.
- Pies cap at three slices; beyond that, the chart is a puzzle.
- Palettes survive colorblindness and grayscale; red-green as the only encoding is banned.
- Titles state findings; a title naming only variables is a missed sentence.
- Color carries consistent meaning across every chart in the product.
- Dual axes are labeled and justified; unlabeled dual axes mislead by design.
- Every chart passes the thumbnail test: the message survives at 200 pixels.

## Examples

````markdown
## Chart selection decision table

| Question you are asking | Chart family | Rules |
|---|---|---|
| Compare categories | Horizontal bar | Sort by value; zero baseline; labels on bars |
| Trend over time | Line | Time flows left-to-right; annotate events |
| Composition (2-3 parts) | Stacked bar | Order parts consistently; label directly |
| Composition (4+ parts) | 100% bar or table | Pies banned beyond three slices |
| Distribution | Histogram or box plot | State the binning; outliers visible |
| Relationship | Scatter | Alpha for density; trend line only when honest |
| Single KPI status | Number + sparkline | Comparison anchor (target or prior) mandatory |

## Integrity checklist (audit any chart against this)

- [ ] Bar axes start at zero (line charts may zoom, with the window stated)
- [ ] No cherry-picked time window: the window is stated and defensible
- [ ] Dual axes (if any) are labeled, related, and justified in a note
- [ ] Color encoding survives grayscale printing (test it)
- [ ] The same entity has the same color in every chart on the page
- [ ] The title states the finding, not the variable names
- [ ] Sample size / data date stated where the number could mislead
- [ ] The chart survives the thumbnail test: message readable at small size

## Palette semantics (consistent product-wide)

- Neutral grays: context and reference series
- One accent hue: the message series
- Semantic red/amber/green ONLY for status (bad/warn/good), never decoration
- Categorical scales: colorblind-safe, max 6 classes, then facet instead
````
