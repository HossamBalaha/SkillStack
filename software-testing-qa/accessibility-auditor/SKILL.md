---
name: accessibility-auditor
description: "Automatically scan web applications for WCAG compliance: contrast, semantic structure, ARIA correctness, and keyboard operability with prioritized remediation. Use this skill when asked to audit a site for accessibility, fix WCAG violations, check ARIA usage, verify keyboard navigation, or prepare for accessibility compliance."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [accessibility, wcag, aria, keyboard-navigation, contrast]
related: [frontend-ui-ux/accessibility-implementation, frontend-ui-ux/ui-ux-auditor, frontend-ui-ux/component-library-architect]
prerequisites: []
outputs: [python, markdown, json]
difficulty: intermediate
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Accessibility Auditor

## When To Use

- A web application must meet WCAG 2.2 AA.
- Automated accessibility scanning needs setup in CI.
- ARIA usage is inconsistent or incorrect.
- Keyboard operability must be verified systematically.
- A compliance deadline (procurement, legal) requires an audit report.

## Workflow

1. Run automated scans (axe-style rules) across the critical pages and views; automated catches roughly half of WCAG issues.
2. Audit the document structure: one h1, logical heading order, landmarks, and page language.
3. Audit color contrast programmatically: text, icons, and focus indicators against their backgrounds.
4. Audit ARIA correctness: roles match semantics, labels exist and are unique, and no ARIA duplicates native semantics.
5. Verify keyboard operability by hand: every interactive element reachable, operable, and visible in focus order.
6. Check dynamic content: live regions for updates, focus management for dialogs and route changes.
7. Test with a screen reader pass on the critical journeys; automated tools cannot judge experience.
8. Classify findings by WCAG criterion and severity, with the affected user population named.
9. Write remediation per finding: the exact change (markup, CSS, or ARIA) and the criterion it satisfies.
10. Wire the automated subset into CI so fixed issues stay fixed.

## Inputs

- The application's critical pages and user journeys.
- The conformance target (WCAG level).
- Automated scanning tooling.
- CI integration points.

## Outputs

- An audit report: findings by WCAG criterion with severity and affected users.
- Remediation guidance with exact markup/ARIA changes.
- A CI configuration for the automated rule subset.
- A screen-reader verification checklist for the critical journeys.

## Key Rules

- Automated scanning is the floor, not the audit: roughly half of WCAG issues need human verification.
- Every finding cites its WCAG criterion and the exact remediation.
- Keyboard operability is verified by hand; no tool replaces tabbing through the page.
- Native HTML semantics beat ARIA patches; ARIA that duplicates semantics is removed, not added.
- Focus is always visible; invisible focus indicators are automatic severity-high.
- Dynamic content has live regions and managed focus; silent updates are exclusions.
- Contrast is measured programmatically, including non-text contrast for icons and controls.
- The automated subset runs in CI; regressions block merge.

## Examples

```python
"""Accessibility rule checks: contrast, structure, and ARIA.

The checks are pure functions over a DOM model so they run in CI
and in the browser extension alike.
"""

from dataclasses import dataclass


def RelativeLuminance(rgb: tuple) -> float:
    # WCAG relative luminance with the standard sRGB transfer function.
    def Channel(value: float) -> float:
        return (value / 12.92) if (value <= 0.04045) else (((value + 0.055) / 1.055) ** 2.4)
    r, g, b = (Channel(c / 255.0) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ContrastRatio(foreground: tuple, background: tuple) -> float:
    # WCAG contrast ratio in [1, 21].
    lum1 = RelativeLuminance(foreground)
    lum2 = RelativeLuminance(background)
    lighter, darker = max(lum1, lum2), min(lum1, lum2)
    return (lighter + 0.05) / (darker + 0.05)


def ContrastVerdict(ratio: float, isLargeText: bool = False) -> dict:
    # AA: 4.5:1 normal text, 3:1 large text and non-text UI.
    threshold = 3.0 if (isLargeText) else 4.5
    return {"ratio": round(ratio, 2), "threshold": threshold,
            "passes": ratio >= threshold}


@dataclass
class ElementModel:
    Tag: str
    Role: str = ""
    AriaLabel: str = ""
    Text: str = ""


def HeadingOrderCheck(headings: list) -> list:
    # headings: [{"level": int, "text": str}] in document order.
    issues = []
    previous = 0
    for heading in headings:
        level = heading["level"]
        if (previous and level > previous + 1):
            issues.append({"issue": "skipped heading level",
                           "from": previous, "to": level, "text": heading["text"][:40]})
        previous = level
    return issues


def AriaChecks(elements: list) -> list:
    # ARIA that duplicates semantics or lacks labels.
    issues = []
    nativeButtons = {"button", "a", "select", "input"}
    for element in elements:
        if (element.Tag in nativeButtons and element.Role in {"button", "link"}):
            issues.append({"issue": "redundant role on native element",
                           "tag": element.Tag, "role": element.Role})
        if (element.Role == "img" and not (element.AriaLabel or element.Text)):
            issues.append({"issue": "img role without accessible name"})
    return issues


def FocusOrderCheck(interactives: list) -> list:
    # Every interactive element must be reachable and focus-visible.
    issues = []
    for element in interactives:
        if (element.get("tabindex") == -1 and not element.get("has_keydown_handler")):
            issues.append({"issue": "interactive element removed from tab order",
                           "tag": element["tag"]})
        if (not element.get("focus_visible")):
            issues.append({"issue": "focus indicator invisible", "tag": element["tag"]})
    return issues
```
