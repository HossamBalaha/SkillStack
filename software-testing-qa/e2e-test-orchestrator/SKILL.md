---
name: e2e-test-orchestrator
description: "Build resilient end-to-end browser tests with retry policies, stable selectors, and environment management that avoid flaky failures. Use this skill when asked to write E2E tests, fix flaky browser tests, design retry and waiting strategies, or set up an E2E testing pipeline with parallel execution."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [e2e-testing, browser-automation, flakiness, selectors, parallel-execution]
related: [software-testing-qa/flaky-test-detector, software-testing-qa/visual-regression-tester, software-testing-qa/qa-automation-architect]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# E2E Test Orchestrator

## When To Use

- Critical user journeys need end-to-end browser verification.
- E2E tests fail randomly and destroy trust in the suite.
- Waits, selectors, and retries need principled design.
- E2E execution time must shrink with parallelization.
- Test environments need provisioning and teardown.

## Workflow

1. Select the journeys worth E2E coverage: revenue-critical flows, not every page — E2E is expensive.
2. Prefer user-facing selectors (roles, labels, test ids) over CSS paths; DOM structure changes, roles do not.
3. Replace sleeps with condition-based waits: wait for the element, the response, or the state — never for time.
4. Design retries for genuine flake only: a test that needs retries to pass is a bug in the test or the app; retry counts are tracked per test.
5. Isolate test data: each run seeds its own state and cleans up; shared fixtures create order dependence.
6. Seed backend state directly (API or database) instead of driving the UI to set up prerequisites.
7. Parallelize with sharding and isolated environments; one browser per shard, no shared sessions.
8. Capture artifacts on failure: screenshot, DOM snapshot, and console and network logs.
9. Run the smoke subset on every PR, the full suite on a schedule and pre-release.
10. Track the flake rate per test; tests above the threshold are quarantined with an owner and a deadline.

## Inputs

- The application under test and its critical user journeys.
- The browser automation framework in use.
- Environment provisioning capabilities.
- CI time budget.

## Outputs

- A journey-scoped E2E suite with stable selectors and condition waits.
- Test data isolation with direct backend seeding.
- Parallel execution with sharding and artifact capture.
- A flake-rate dashboard with quarantine thresholds.

## Key Rules

- E2E covers revenue-critical journeys; everything cheaper lives at lower levels of the pyramid.
- No fixed sleeps: every wait is for a condition, never for time.
- Selectors bind to user-facing attributes; XPaths into DOM structure are deleted on review.
- Setup goes through the backend; the UI is for the behavior under test, not for prerequisites.
- Every failure captures screenshot, DOM, console, and network artifacts.
- Retry is a symptom tracker, not a fix: retries are counted per test and reviewed.
- Test data is isolated per run; order dependence is a defect.
- The flake rate is monitored; quarantine has an owner and a deadline, never forever.

## Examples

```python
"""Resilient E2E test patterns: waits, retries, and isolation.

The functions model condition-based waiting, retry accounting, and
per-run data seeding without binding to a specific framework.
"""

import time
from dataclasses import dataclass, field


class ConditionWait:
    def __init__(self, timeoutSeconds: float = 10.0, pollMs: int = 100):
        self.Timeout = timeoutSeconds
        self.Poll = pollMs / 1000.0

    def Until(self, condition) -> dict:
        # Wait for a state, never for a duration.
        deadline = time.monotonic() + self.Timeout
        lastError = None
        while (time.monotonic() < deadline):
            try:
                if (condition()):
                    return {"ok": True, "elapsed": round(time.monotonic() + self.Timeout - deadline, 2)}
            except Exception as error:
                lastError = error
            time.sleep(self.Poll)
        return {"ok": False, "timeout": self.Timeout, "last_error": str(lastError)}


@dataclass
class RetryPolicy:
    MaxAttempts: int = 2
    OnlyFor: tuple = ("navigation", "network")   # retry classes, not everything
    Attempts: int = 0


class RetryAccounting:
    def __init__(self):
        self.RetryCounts: dict = {}

    def Allow(self, testName: str, policy: RetryPolicy, failureClass: str) -> bool:
        # Retries are bounded and counted; chronic retriers get flagged.
        if (failureClass not in policy.OnlyFor):
            return False
        count = self.RetryCounts.get(testName, 0)
        if (count >= policy.MaxAttempts):
            return False
        self.RetryCounts[testName] = count + 1
        return True

    def FlakeReport(self, threshold: float = 0.3) -> list:
        # Tests that needed retries too often head for quarantine.
        return [name for name, count in self.RetryCounts.items() if (count > threshold * 10)]


@dataclass
class TestRun:
    RunId: str
    SeededData: dict = field(default_factory=dict)

    def Seed(self, backend, fixtures: dict) -> None:
        # Prerequisites through the API/database, never through the UI.
        for entity, payload in fixtures.items():
            self.SeededData[entity] = backend.create(entity, payload)

    def Teardown(self, backend) -> None:
        # Every run cleans up its own state.
        for entity, createdIds in self.SeededData.items():
            for createdId in createdIds:
                backend.delete(entity, createdId)
```
