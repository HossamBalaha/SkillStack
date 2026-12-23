---
name: qa-automation-architect
description: "Design a scalable, maintainable test automation framework: the test pyramid, framework structure, page and fixture patterns, and team adoption plans. Use this skill when asked to design a test automation strategy, build a testing framework, structure test code for maintainability, or plan QA automation adoption across teams."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [test-automation, test-pyramid, framework-design, page-objects, adoption]
related: [software-testing-qa/e2e-test-orchestrator, software-testing-qa/test-coverage-analyzer, project-tooling/pytest-scientific-suite]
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

# QA Automation Architect

## When To Use

- A test automation strategy must be designed from scratch.
- Test code rots and nobody maintains it.
- The framework must serve multiple teams and products.
- The pyramid balance is wrong: slow E2E everywhere, no unit tests.
- QA automation adoption needs a plan, not a tool purchase.

## Workflow

1. Start from the pyramid: many fast unit tests, fewer integration tests, few E2E journeys — the shape is the strategy.
2. Map the current state honestly: count tests per level, execution time, and flake rate before designing.
3. Design the framework structure: core utilities, domain fixtures, and test suites as separate layers with clear ownership.
4. Standardize the patterns per level: page objects for UI, builders for API payloads, fixtures for shared state.
5. Make failure diagnosis fast: every failure carries artifacts, logs, and a minimal reproducer path.
6. Design for parallelism from day one: tests are independent, state is per-run, and the runner shards.
7. Write the conventions down: naming, structure, assertions, and review criteria — convention beats configuration.
8. Plan adoption: one team, one product, measured; then templates and training for the next.
9. Instrument the suite: execution time, flake rate, coverage trend, and defect escape rate as the health metrics.
10. Review the architecture quarterly: levels rebalance as the product and teams change.

## Inputs

- The products and teams to serve.
- The current test estate and its health metrics.
- The technology stack and CI infrastructure.
- Team skill profiles.

## Outputs

- A test automation strategy with the pyramid balance per product.
- A framework structure with layers, patterns, and ownership.
- Coding conventions and review criteria for test code.
- An adoption plan with metrics and training.

## Key Rules

- The pyramid shape is the strategy: pushing coverage up the pyramid is buying slowness.
- Test code is production code: reviewed, refactored, and deleted when rotten.
- Tests are independent and parallelizable from day one; sequential-only suites hit the wall early.
- Every failure explains itself: artifacts and reproducer paths are part of the framework, not extras.
- Patterns are standardized per level; creative test structure is a maintenance cost.
- Adoption is one team at a time with measured results; big-bang rollouts rot.
- The framework's health metrics are published: time, flake, coverage, and escapes.
- Quarterly architecture reviews rebalance the pyramid as reality changes.

## Examples

```python
"""Framework skeleton: layered structure with fixtures and page objects.

The layers separate core utilities, domain fixtures, and test
suites; the pyramid report measures whether the shape is healthy.
"""

from dataclasses import dataclass, field


# -- Layer 1: core utilities (framework team owns).
class RetryOnFlake:
    def __init__(self, maxAttempts: int = 2, allowedReasons: tuple = ("timeout",)):
        self.MaxAttempts = maxAttempts
        self.AllowedReasons = allowedReasons

    def ShouldRetry(self, failureReason: str, attempt: int) -> bool:
        return (failureReason in self.AllowedReasons and attempt < self.MaxAttempts)


# -- Layer 2: domain fixtures (product teams own).
@dataclass
class ApiFixture:
    BaseUrl: str
    ApiKey: str = ""

    def CreateOrder(self, payload: dict) -> dict:
        # Domain-level builders: intent over raw payloads.
        raise NotImplementedError("wired to the HTTP client in the real framework")


@dataclass
class PageObject:
    Driver: object
    Selectors: dict = field(default_factory=dict)

    def Navigate(self) -> "PageObject":
        # UI behavior lives in page objects, never in test bodies.
        raise NotImplementedError("wired to the browser driver in the real framework")


# -- Layer 3: test suites (everyone writes, conventions govern).
PYRAMID_TARGETS = {"unit": 70, "integration": 20, "e2e": 10}


def PyramidReport(testCounts: dict) -> dict:
    # Is the shape healthy, or did the suite migrate up the pyramid?
    total = sum(testCounts.values()) or 1
    shares = {level: round(count * 100 / total, 1) for level, count in testCounts.items()}
    drift = {level: round(shares.get(level, 0) - target, 1)
             for level, target in PYRAMID_TARGETS.items()}
    return {"shares": shares, "target": PYRAMID_TARGETS, "drift_percent": drift,
            "healthy": all(abs(d) <= 10 for d in drift.values())}


def SuiteHealth(executionSeconds: float, flakeRate: float, escapeRate: float) -> dict:
    # The framework is judged by time, trust, and catches.
    return {
        "execution_minutes": round(executionSeconds / 60, 1),
        "flake_rate": flakeRate,
        "defect_escape_rate": escapeRate,
        "verdict": "healthy" if (executionSeconds < 900 and flakeRate < 0.02) else "needs-attention",
    }
```
