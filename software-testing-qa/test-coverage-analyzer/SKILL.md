---
name: test-coverage-analyzer
description: "Enforce minimum coverage thresholds and identify untested paths with branch, condition, and mutation-aware analysis. Use this skill when asked to measure test coverage, set coverage thresholds, find untested code paths, or interpret coverage reports without chasing a meaningless 100 percent."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [coverage, thresholds, branch-coverage, untested-paths, quality-gates]
related: [software-testing-qa/mutation-testing-runner, software-testing-qa/property-based-tester, project-tooling/pytest-scientific-suite]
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

# Test Coverage Analyzer

## When To Use

- Coverage must be measured and enforced in CI.
- Thresholds need setting without incentivizing junk tests.
- Untested branches need identifying and prioritizing.
- Coverage differences on pull requests need review.
- Coverage metrics need honest interpretation.

## Workflow

1. Choose the metric deliberately: line coverage for a floor, branch coverage for rigor; never statement count alone.
2. Measure the baseline before setting thresholds; a threshold nobody can meet gets disabled.
3. Set the floor just above baseline and ratchet: small, sustainable increases per sprint.
4. Enforce on the diff, not just the total: new code arrives tested; legacy improves on its own schedule.
5. Generate the untested-paths report: files and branches with zero coverage, sorted by change frequency and risk.
6. Prioritize by risk x churn: frequently-changed untested code is where bugs live.
7. Exclude deliberately: generated code, migrations, and vendored files; every exclusion is documented.
8. Watch for junk-test gaming: tests without assertions still raise line coverage — assertion density is checked.
9. Publish the trend per module; the trend matters more than any single number.
10. Pair coverage with mutation testing quarterly: coverage says it ran, mutation says it mattered.

## Inputs

- The codebase with its test suite and coverage tooling.
- Risk classification of modules.
- CI integration points.
- Historical coverage data if available.

## Outputs

- A coverage configuration: metric, thresholds, and documented exclusions.
- Diff-based enforcement on pull requests.
- An untested-paths report prioritized by risk and churn.
- Coverage trends per module with the ratchet plan.

## Key Rules

- Coverage is a floor, not a goal: 100 percent with weak assertions is a lie with a number.
- Thresholds set just above the baseline and ratcheted; aspirational thresholds get disabled.
- New code is enforced on the diff; legacy code improves on a plan, not by blocking every PR.
- Exclusions are documented and reviewed; silent exclusions are deleted lines.
- Untested paths are prioritized by risk times churn; cold untested code can wait.
- Assertion density is monitored; tests without assertions do not count toward the gate.
- Branch coverage is the rigor metric; line coverage is the floor.
- Mutation testing audits the suite quarterly — coverage without detection power is theater.

## Examples

```python
"""Coverage analysis: thresholds, diff enforcement, and path priorities.

CoverageVerdict applies the gates; UntestedPriorities ranks the
gaps by risk and churn; assertion density guards against gaming.
"""

from dataclasses import dataclass


@dataclass
class CoverageData:
    LinePercent: float
    BranchPercent: float
    PerFile: dict            # file -> {"line": float, "branch": float}


def CoverageVerdict(coverage: CoverageData, thresholds: dict, diffFiles: list = None) -> dict:
    # Total floor plus diff enforcement for new or changed code.
    verdict = {
        "total_pass": (coverage.LinePercent >= thresholds["line_floor"]
                       and coverage.BranchPercent >= thresholds["branch_floor"]),
        "line": {"actual": coverage.LinePercent, "floor": thresholds["line_floor"]},
        "branch": {"actual": coverage.BranchPercent, "floor": thresholds["branch_floor"]},
    }
    if (diffFiles):
        diffGaps = [f for f in diffFiles
                    if (coverage.PerFile.get(f, {}).get("line", 0) < thresholds["diff_floor"])]
        verdict["diff_pass"] = not diffGaps
        verdict["diff_gaps"] = diffGaps
    return verdict


def UntestedPriorities(coverage: CoverageData, churn: dict, risk: dict, topN: int = 10) -> list:
    # Risk x churn: frequently-changed, risky, untested code first.
    scored = []
    for file, metrics in coverage.PerFile.items():
        gap = 1.0 - (metrics.get("line", 0) / 100.0)
        score = gap * churn.get(file, 0) * risk.get(file, 1)
        scored.append({"file": file, "coverage": metrics.get("line", 0),
                       "churn": churn.get(file, 0), "priority_score": round(score, 2)})
    return sorted(scored, key=lambda row: -row["priority_score"])[:topN]


def AssertionDensity(testFiles: dict) -> list:
    # Tests without assertions inflate coverage dishonestly.
    weak = []
    for file, stats in testFiles.items():
        if (stats.get("test_count", 0) > 0 and stats.get("assertion_count", 0) < stats["test_count"]):
            weak.append({"file": file,
                         "tests": stats["test_count"],
                         "assertions": stats["assertion_count"]})
    return weak


def RatchetPlan(current: float, target: float, stepPercent: float = 1.0) -> list:
    # Small, sustainable increases — the floor rises every sprint.
    plan = []
    level = current
    while (level < target):
        level = min(level + stepPercent, target)
        plan.append(round(level, 1))
    return plan
```
