---
name: responsive-design-enforcer
description: "Ensure layouts adapt flawlessly across device viewports: fluid grids, container queries, breakpoints, and viewport testing matrices. Use this skill when asked to make a layout responsive, fix mobile layout breakage, design a breakpoint system, or verify a UI across devices."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [responsive-design, breakpoints, fluid-layouts, container-queries, viewport-testing]
related: [frontend-ui-ux/component-library-architect, frontend-ui-ux/cross-browser-compatibility-fixer, frontend-ui-ux/web-performance-optimizer]
prerequisites: []
outputs: [css, html, markdown]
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

# Responsive Design Enforcer

## When To Use

- A layout breaks on phones, tablets, or large monitors.
- A breakpoint system needs defining instead of ad-hoc media queries.
- Fluid typography and spacing need implementing.
- Container queries fit better than viewport breakpoints.
- A viewport testing matrix needs establishing.

## Workflow

1. Design mobile-first: the base styles target the smallest supported viewport; enhancements layer up.
2. Choose breakpoints from content, not devices: where the layout breaks defines the breakpoint, not a phone model.
3. Prefer fluid mechanics: clamp() for typography and spacing, percentages and grid fractions for layout — fewer breakpoints to maintain.
4. Adopt container queries for component-level adaptation: a card adapts to its slot, not the viewport.
5. Handle the extremes deliberately: very small (320px) and very wide (2560px) both get designed, not defaulted.
6. Test the matrix: real viewport sizes, zoom to 200 percent, and landscape rotation — the trio that finds the breakage.
7. Verify touch ergonomics at small sizes: target sizes, spacing, and scroll behavior on real touch devices.
8. Check content reflow: no horizontal scroll, no clipped text, and no overflow traps at any matrix point.
9. Codify the system: tokens for spacing scale and the breakpoint map shared across the codebase.
10. Wire the matrix into visual regression so responsive breakage is caught in CI.

## Inputs

- The designs (or existing implementation) and their target devices.
- Traffic analytics for the viewport distribution.
- The component architecture (for container-query fit).
- Testing infrastructure.

## Outputs

- A breakpoint system defined by content with fluid mechanics.
- Container-query adoption where components adapt to slots.
- Extreme-viewport handling (320px and 2560px designed).
- A viewport testing matrix wired into CI.

## Key Rules

- Mobile-first base styles; desktop is an enhancement, not the default.
- Breakpoints come from where the content breaks, never from device names.
- Fluid values (clamp, grid fractions) before new breakpoints; every breakpoint is maintenance debt.
- Components adapt to their container when the container is what varies; viewport queries are page-level.
- 320px and 2560px are designed, not survived.
- No horizontal scroll at any matrix point; one pixel of sideways scroll is a defect.
- 200 percent zoom reflows instead of clipping — this is also an accessibility requirement.
- The testing matrix runs in CI; responsive regressions are caught before review.

## Examples

```css
/* Responsive system: fluid mechanics first, breakpoints rarely. */

/* Fluid type and spacing: clamp() replaces three breakpoints. */
:root {
  --space-1: clamp(0.5rem, 0.4rem + 0.5vw, 0.75rem);
  --space-2: clamp(1rem, 0.8rem + 1vw, 1.5rem);
  --text-body: clamp(1rem, 0.95rem + 0.3vw, 1.125rem);
  --text-title: clamp(1.5rem, 1.2rem + 1.5vw, 2.5rem);
}

/* Intrinsic grid: no breakpoints needed until content demands them. */
.layout {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(18rem, 100%), 1fr));
  gap: var(--space-2);
}

/* Container query: the card adapts to its slot, not the viewport. */
.card-slot {
  container-type: inline-size;
}
.card {
  display: grid;
  gap: var(--space-1);
}
@container (min-width: 28rem) {
  .card {
    grid-template-columns: 8rem 1fr;   /* side-by-side when room exists */
  }
}

/* The rare content breakpoint — commented with the reason. */
/* Breaks because the nav exceeds 44rem of content, not because 'tablet'. */
@media (min-width: 44rem) {
  .nav {
    flex-direction: row;
  }
}

/* Extreme viewports are designed: */
@supports (width: 320px) {
  /* single-column guarantee below 22rem; no horizontal scroll, ever */
}
```
