---
name: frontend-testing-strategist
description: "Define the right mix of unit, component, integration, and E2E tests for frontend applications: what to test at each level, testing library principles, and CI wiring. Use this skill when asked to design a frontend test strategy, choose what to test and where, implement component tests with Testing Library, or balance frontend test coverage."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [frontend-testing, testing-strategy, testing-library, component-tests, test-mix]
related: [software-testing-qa/qa-automation-architect, frontend-ui-ux/state-management-designer, software-testing-qa/test-coverage-analyzer]
prerequisites: []
outputs: [typescript, markdown, yaml]
difficulty: advanced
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

# Frontend Testing Strategist

## When To Use

- A frontend needs a test strategy, not random test files.
- The team debates component versus E2E coverage.
- Component tests need Testing Library principles applied.
- User-facing behavior must be tested as the user experiences it.
- Frontend CI needs the right test mix wired in.

## Workflow

1. Map the levels to purposes: unit for pure logic (reducers, utils), component for rendered behavior, integration for data-connected flows, E2E for the few critical journeys.
2. Test as the user: queries by role and label, assertions on visible output — Testing Library's contract, not implementation details.
3. Place each test at the cheapest level that verifies the behavior; a component test beats an E2E test for the same confidence at a tenth of the runtime.
4. Test state logic as pure functions where the architecture allows; reducers tested without rendering run in milliseconds.
5. Mock the network at the boundary: component tests mock fetch handlers; integration tests run against the real backend contract.
6. Write the critical-journey E2E set: login, core action, payment — three to ten flows, never fifty.
7. Test accessibility in the component tests: axe per component catches what manual passes forget.
8. Wire CI by level: unit and component on every PR, integration on merge, E2E nightly and pre-release.
9. Measure the mix and the time: suites over 10 minutes in PR context get rebalanced.
10. Review the strategy quarterly: the mix drifts as the app grows; rebalancing is routine maintenance.

## Inputs

- The frontend architecture and framework.
- The critical user journeys.
- CI time budgets.
- Existing tests and their runtimes.

## Outputs

- A level-by-level test strategy with placement rules.
- Component tests following Testing Library principles.
- A critical-journey E2E set, deliberately small.
- CI wiring per level with time budgets.

## Key Rules

- Tests verify behavior as the user meets it: roles, labels, and visible text — not component internals.
- The cheapest sufficient level wins; E2E for what component tests prove is bought slowness.
- Implementation details are never asserted; tests that break on refactors without behavior change are defects.
- State logic is pure and unit-tested where the architecture allows.
- The network is mocked at one boundary only; double-mocking hides contract drift.
- E2E covers the revenue-critical journeys — a small, defended list.
- Accessibility assertions ride along in component tests; axe there is nearly free.
- The mix and runtime are reviewed quarterly; slow suites rot into being skipped.

## Examples

```typescript
// Component testing by user behavior, not implementation.

import { render, screen, within } from "@testing-library/dom";
import userEvent from "@testing-library/user-event";

// GOOD: query by role + accessible name; assert what the user sees.
test("shows validation error when the confirmation name mismatches", async function () {
  render(DeleteDeploymentDialog({ deploymentName: "prod-api" }));

  const input = screen.getByRole("textbox", { name: "Deployment name" });
  await userEvent.type(input, "prod-apis");          // one char off

  const error = await screen.findByRole("alert");
  expect(error.textContent).toMatch(/does not match/i);

  // The destructive action stays disabled until the match is exact.
  const confirm = screen.getByRole("button", { name: "Delete" });
  expect(confirm).toBeDisabled();
});

// GOOD: the list is verified through its accessible structure.
test("orders render with their status", function () {
  render(OrderList({ orders: [orderFixture({ status: "open" })] }));

  const list = screen.getByRole("list", { name: "Orders" });
  const items = within(list).getAllByRole("listitem");
  expect(items).toHaveLength(1);
  expect(items[0]).toHaveTextContent("open");
});

// ANTI-PATTERN (deleted in review): implementation-detail queries.
//   wrapper.find(".order-list__item-0 .status-badge")   // class names
//   wrapper.state("orders")                             // internals
//   wrapper.instance().method()                         // private methods

// GOOD: pure state logic tested without rendering.
test("order reducer rejects double submission", function () {
  const once = orderReducer(initialState, { type: "orderSubmitted" });
  const twice = orderReducer(once, { type: "orderSubmitted" });
  expect(twice.submissionCount).toBe(1);             // idempotent by design
});
```
