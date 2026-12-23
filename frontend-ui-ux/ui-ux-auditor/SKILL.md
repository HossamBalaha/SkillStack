---
name: ui-ux-auditor
description: "Evaluate interfaces against heuristic principles — visibility, consistency, error handling, cognitive load — and produce prioritized, actionable improvements. Use this skill when asked to audit a UI, review an app against usability heuristics, prioritize UX problems, or run an expert review before user testing."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [usability-audit, heuristics, ux-review, cognitive-load, prioritization]
related: [frontend-ui-ux/accessibility-implementation, software-testing-qa/accessibility-auditor, business-intelligence/data-storyteller]
prerequisites: []
outputs: [markdown, yaml]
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

# UI/UX Auditor

## When To Use

- An interface needs a systematic UX review.
- Before user testing, an expert pass should catch the obvious.
- UX problems need prioritization by severity, not opinion.
- A redesign needs a documented baseline of current problems.
- Stakeholders disagree about what is wrong and need evidence.

## Workflow

1. Define the audit scope: the key user journeys and their contexts (device, urgency, expertise).
2. Walk each journey as the target user would: complete the real task end to end, noting friction at every step.
3. Apply the heuristics systematically: visibility of system status, match with the real world, user control, consistency, error prevention, recognition over recall, flexibility, aesthetics.
4. Evaluate the error paths deliberately: empty states, validation, failure recovery, and the forgiveness of destructive actions.
5. Measure cognitive load where visible: choices per screen, required memory, jargon density, and interruption points.
6. Check consistency across surfaces: terminology, component usage, spacing, and interaction patterns — inconsistency reads as unreliability.
7. Score each finding: severity (blocker, major, minor) by impact x frequency, with the heuristic it violates cited.
8. Photograph every finding: the exact screen and state, annotated — vague findings do not get fixed.
9. Prioritize the fixes: severity x effort, with quick wins separated from structural work.
10. Hand off with testable recommendations: each finding proposes the change and how success is measured.

## Inputs

- The interface and access to its states (including error and empty states).
- The target users and their contexts.
- The journeys that matter to the business.
- Prior research or analytics if available.

## Outputs

- A heuristic evaluation per journey with severity scores.
- Annotated findings with screens, states, and violated heuristics.
- A prioritized fix list: severity x effort with quick wins.
- Testable recommendations per finding.

## Key Rules

- Findings cite the heuristic they violate; taste is not a finding.
- Severity is impact x frequency with the reasoning shown — a blocker that hits one user in ten thousand is not a blocker.
- Error and empty states are audited on purpose; happy paths flatter every interface.
- Every finding carries the exact screen and state; unfindable findings are unfixed findings.
- Recommendations are testable: the proposed change and its success measure travel together.
- Expert review complements user testing, never replaces it; the audit says where to point the cameras.
- Consistency findings are aggregated: fifty small inconsistencies are one systemic finding, not fifty tickets.
- The audit ends prioritized; an unprioritized problem list is a complaint archive.

## Examples

````markdown
## UX audit findings (excerpt, prioritized)

### BLOCKER — checkout error recovery loses the cart
- **Journey:** purchase, step 3 (payment)
- **Heuristic violated:** error recovery, user control
- **Evidence:** payment failure returns the user to an empty cart;
  reproduced 3/3 attempts with a declined card.
- **Impact x frequency:** all failed payments (4.1% of checkouts).
- **Recommendation:** preserve cart state across payment failure;
  retry without re-entering data. **Measure:** failed-payment
  recovery rate (target >= 60% complete within 24h).

### MAJOR — destructive action with no undo
- **Journey:** project settings, delete project
- **Heuristic violated:** error prevention
- **Evidence:** single click deletes; no confirmation, no undo.
- **Impact x frequency:** rare but irreversible when it happens.
- **Recommendation:** confirmation naming the project + soft delete
  with 7-day undo. **Measure:** support tickets labeled
  'accidental deletion' (target: zero).

### MINOR — inconsistent terminology for the same object
- **Journey:** all settings screens
- **Heuristic violated:** consistency and standards
- **Evidence:** 'workspace', 'team space', and 'project group' all
  refer to the same entity across 4 screens (aggregate finding,
  23 instances).
- **Recommendation:** adopt the term used in onboarding ('workspace');
  one terminology pass + lint rule in the copy source.
````
