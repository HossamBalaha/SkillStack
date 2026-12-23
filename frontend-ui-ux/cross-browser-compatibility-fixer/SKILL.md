---
name: cross-browser-compatibility-fixer
description: "Resolve rendering and behavior inconsistencies across browsers: feature detection, progressive enhancement, polyfill strategy, and testing matrices. Use this skill when asked to fix browser-specific bugs, handle Safari or Firefox differences, set up cross-browser testing, or decide between polyfills and graceful degradation."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [cross-browser, feature-detection, polyfills, progressive-enhancement, browser-quirks]
related: [frontend-ui-ux/responsive-design-enforcer, software-testing-qa/visual-regression-tester, frontend-ui-ux/web-performance-optimizer]
prerequisites: []
outputs: [javascript, css, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Cross-Browser Compatibility Fixer

## When To Use

- A feature works in Chrome but breaks in Safari or Firefox.
- Browser-specific bugs need a systematic approach.
- A polyfill versus progressive-enhancement decision is needed.
- A cross-browser testing matrix must be established.
- Baseline browser support must be defined.

## Workflow

1. Define the support baseline from analytics: which browsers carry real traffic; the long tail gets graceful degradation, not guarantees.
2. Reproduce in the real browser: emulators lie; the actual Safari reproduces the actual bug.
3. Diagnose the mechanism: missing API, different default styling, parsing difference, or timing — each has a different fix.
4. Feature-detect, never browser-sniff: '@supports' and 'in' checks age well; user-agent checks rot immediately.
5. Choose the fallback strategy: progressive enhancement (base works, feature upgrades) over polyfills where feasible; polyfill only for missing APIs with no enhancement path.
6. Fix styling differences with explicit values: never rely on browser defaults; reset and specify.
7. Handle the notorious gaps explicitly: date parsing, flex gap history, sticky behavior, and 100vh on mobile Safari get tested on purpose.
8. Set up the matrix in CI: the baseline browsers run the E2E suite and visual diffs.
9. Document the quirks log: each fixed difference is recorded with the mechanism — the log prevents re-diagnosis.
10. Re-check the baseline quarterly: browser usage shifts, and support is a budget, not a vow.

## Inputs

- Browser analytics for the actual audience.
- The bug reports or differences to fix.
- CI testing infrastructure.
- The tolerance for degradation on old browsers.

## Outputs

- A support baseline from traffic data with degradation tiers.
- Feature-detection-based fixes with documented mechanisms.
- A polyfill strategy limited to APIs without enhancement paths.
- A cross-browser CI matrix and a quirks log.

## Key Rules

- The baseline comes from analytics, not from developer browsers.
- Feature detection over user-agent sniffing, always; UA strings are lies with a version number.
- Progressive enhancement beats polyfills when the base can work; a polyfill is a debt with a maintainers list.
- Explicit styles over defaults: two browsers agreeing on a default is coincidence, not a contract.
- The real browser reproduces the real bug; emulators and screenshots are leads, not proof.
- The notorious gaps (dates, vh units, sticky) are tested proactively, not rediscovered quarterly.
- The quirks log records mechanism per fix; re-diagnosing a known quirk is wasted engineering.
- Support is re-budgeted quarterly against traffic; infinite support is infinite cost.

## Examples

```javascript
// Cross-browser fixes: detect, enhance, and record the mechanism.

// 1. Feature detection — never user-agent sniffing.
const supportsContainerQueries = CSS.supports("container-type: inline-size");

// 2. Progressive enhancement: the base works, the feature upgrades.
if (supportsContainerQueries) {
  document.documentElement.classList.add("cq");       // enhanced layout
} else {
  // Base layout (media queries) already works; no polyfill debt.
}

// 3. Polyfill only for APIs without an enhancement path — and load
//    it on demand, not in the baseline bundle.
async function ensureScheduler() {
  if ("postTask" in window.scheduler) { return; }
  await import("/polyfills/scheduler.js");            // lazy, costed
}

// 4. The notorious gaps, handled explicitly:

// Safari date parsing: ISO or nothing.
function parseDateSafe(value) {
  const iso = /^\d{4}-\d{2}-\d{2}(T[\d:.]+Z?)?$/;
  if (!iso.test(value)) { return null; }
  const parsed = new Date(value);
  return isNaN(parsed.getTime()) ? null : parsed;
}

// Mobile 100vh: dvh with a vh fallback, in that order.
//   .full { height: 100vh; height: 100dvh; }

// Flexbox gap fallback: space utilities for the oldest baseline.
//   @supports not (gap: 1rem) { .row > * + * { margin-inline-start: 1rem; } }

// 5. Quirks log entry (kept with the fix):
//   Q-2026-11-07: Safari 17 date parsing rejects "2026/11/07".
//   Mechanism: non-ISO formats are implementation-defined.
//   Fix: parseDateSafe + input normalization at the form layer.
```
