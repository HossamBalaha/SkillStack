---
name: publication-figure-maker-lite
description: Produce journal-ready matplotlib figures sized to exact column widths in millimeters. Triggers on "Nature 7pt", "PRL 8pt", "column width", "300 DPI", "vector PDF output", "constrained_layout".
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: visualization

lite: true
full_version: publication-figure-maker/SKILL.md
language: en
---

# Publication Figure Maker (Lite)

> Condensed version. Load `publication-figure-maker/SKILL.md` for the full workflow.

Sizes figures to the journal's real column width, sets fonts to the journal minimum, and saves vector (PDF/EPS)
line art plus 300-600 DPI raster images — never LaTeX-side resizing.

## Top 3 Workflow Steps

1. Read the journal's column width in millimeters and convert with `ONE_MM = 1 / 25.4`; pick the journal font
   minimum (Nature 7pt, PRL 8pt).
2. Build the figure with `plt.subplots(figsize=..., constrained_layout=True)`, register the Chinese font plus
   DejaVu Sans fallback, and place legends outside the axes with `bbox_to_anchor`.
3. Save vector (PDF/EPS) for line art and PNG at 300-600 DPI for raster content; verify LaTeX never resizes the
   file downstream.

## Top 3 Key Rules

1. **Size in matplotlib, never in LaTeX** — `\includegraphics[width=\textwidth]` corrupts fonts and sizes; one
   figure file per figure.
2. **Always `constrained_layout=True`** — and never call `plt.tight_layout()` afterwards.
3. **Vector for lines, raster for images** — PDF/EPS for line plots; PNG 300-600 DPI for heatmaps and photographs.
