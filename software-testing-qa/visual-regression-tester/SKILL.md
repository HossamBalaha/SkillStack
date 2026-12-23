---
name: visual-regression-tester
description: "Detect unintended UI changes by comparing screenshot diffs across breakpoints with baseline management and review workflows. Use this skill when asked to set up visual regression testing, catch unintended UI changes, manage screenshot baselines, handle dynamic content in visual tests, or review visual diffs in CI."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [visual-regression, screenshot-diffing, baselines, ui-testing, breakpoints]
related: [software-testing-qa/e2e-test-orchestrator, frontend-ui-ux/cross-browser-compatibility-fixer, frontend-ui-ux/responsive-design-enforcer]
prerequisites: []
outputs: [python, yaml, markdown]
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

# Visual Regression Tester

## When To Use

- CSS or layout changes break pages in ways unit tests cannot see.
- Screenshot diffing needs setup with baseline management.
- Dynamic content (dates, avatars, animations) breaks visual comparisons.
- Visual diffs need a review workflow in pull requests.
- Responsive layouts need verification across breakpoints.

## Workflow

1. Choose the pages and states worth visual coverage: templates, components, and critical journeys.
2. Define the breakpoint matrix from analytics: the viewport sizes people actually use.
3. Stabilize the environment: fixed fonts, disabled animations, frozen dates, and seeded dynamic data.
4. Capture baselines deliberately: a baseline is a reviewed decision, not the first screenshot taken.
5. Compare with perceptual diffing: pixel-exact comparison fails on antialiasing; tolerance is set per component.
6. Mask dynamic regions explicitly: countdowns and avatars get masks, not global tolerance increases.
7. Route diffs to review: the PR shows the visual change beside the code change, and reviewers approve both together.
8. Update baselines through review, never automatically: a baseline bump is a visual decision.
9. Run the suite on the same rendering stack every time: different GPUs produce different pixels.
10. Track the flake rate of visual tests: unstable comparisons get masks or fixes, not retries.

## Inputs

- The pages, components, and states to cover.
- The breakpoint matrix from traffic analytics.
- The CI rendering environment.
- Review workflow integration points.

## Outputs

- A visual test suite with a breakpoint matrix and stabilized captures.
- Perceptual diffing with per-component tolerance and explicit masks.
- A PR review workflow pairing visual diffs with code changes.
- Baseline management with reviewed updates only.

## Key Rules

- Baselines change only through review; automatic baseline updates defeat the purpose.
- Dynamic content is masked explicitly; raising global tolerance hides real regressions.
- The rendering stack is pinned; cross-GPU pixel differences are noise, not findings.
- Animations are disabled and clocks are frozen for capture; motion is tested separately.
- Diffs appear in the pull request beside the code; visual changes are reviewed as changes.
- Perceptual tolerance is set per component; pixel-exact is for icons, tolerant is for photos.
- Coverage follows the template and component structure, not every URL.
- Visual flake is treated like test flake: masks and fixes, never retries.

## Examples

```python
"""Perceptual diffing with masking and baseline management.

PixelDelta computes a normalized difference; DiffWithMasks skips
dynamic regions; the baseline update path requires a review record.
"""

from dataclasses import dataclass, field


def PixelDelta(baseline: list, current: list) -> float:
    # Mean absolute difference normalized to [0, 1]; rows of RGB tuples.
    if (not baseline or len(baseline) != len(current)):
        return 1.0
    totalDelta = 0
    pixels = 0
    for baseRow, curRow in zip(baseline, current):
        if (len(baseRow) != len(curRow)):
            return 1.0
        for (br, bg, bb), (cr, cg, cb) in zip(baseRow, curRow):
            totalDelta += (abs(br - cr) + abs(bg - cg) + abs(bb - cb)) / 3
            pixels += 1
    return totalDelta / max(pixels * 255, 1)


@dataclass
class Region:
    X: int
    Y: int
    Width: int
    Height: int


@dataclass
class ComponentVisual:
    Name: str
    Baseline: list
    Tolerance: float = 0.02
    Masks: list = field(default_factory=list)


def InMasks(x: int, y: int, masks: list) -> bool:
    return any(m.X <= x < m.X + m.Width and m.Y <= y < m.Y + m.Height for m in masks)


def DiffWithMasks(component: ComponentVisual, current: list) -> dict:
    # Skip masked regions, compare the rest, apply per-component tolerance.
    totalDelta = 0
    pixels = 0
    for y, (baseRow, curRow) in enumerate(zip(component.Baseline, current)):
        for x, (basePixel, curPixel) in enumerate(zip(baseRow, curRow)):
            if (InMasks(x, y, component.Masks)):
                continue
            totalDelta += sum(abs(b - c) for b, c in zip(basePixel, curPixel)) / 3
            pixels += 1
    normalized = totalDelta / max(pixels * 255, 1)
    return {
        "component": component.Name,
        "delta": round(normalized, 5),
        "tolerance": component.Tolerance,
        "changed": normalized > component.Tolerance,
    }


@dataclass
class BaselineUpdate:
    Component: str
    Reason: str
    Reviewer: str
    PullRequest: str


def UpdateBaseline(component: ComponentVisual, newCapture: list, update: BaselineUpdate) -> dict:
    # Baselines move through review; there is no automatic path.
    if (not (update.Reason and update.Reviewer)):
        return {"updated": False, "reason": "baseline updates require a reason and a reviewer"}
    component.Baseline = newCapture
    return {"updated": True, "by": update.Reviewer, "pr": update.PullRequest}
```
