---
name: flaky-test-detector
description: "Identify and quarantine non-deterministic tests using retry analysis, failure clustering, and quarantine workflows with restoration criteria. Use this skill when asked to find flaky tests, quarantine non-deterministic failures, reduce CI noise, or set up flake detection in a pipeline."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [flaky-tests, quarantine, retry-analysis, ci-noise, determinism]
related: [software-testing-qa/e2e-test-orchestrator, software-testing-qa/test-coverage-analyzer, devops/ci-cd-pipeline-builder]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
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

# Flaky Test Detector

## When To Use

- CI fails randomly and developers rerun until green.
- Flaky tests destroy trust in the red signal.
- Flake rates need measuring, not complaining about.
- Quarantine needs a workflow with restoration criteria.
- The root causes of nondeterminism need hunting.

## Workflow

1. Instrument retries: every rerun records the test, the outcome sequence, and the interval — rerun-until-green is data, capture it.
2. Run the flake detector nightly: each test runs N times on the same commit; a test that flips on one code state is flaky by definition.
3. Cluster failures: flaky signatures (timeout, ordering, port conflict) differ from real intermittent bugs; cluster before blaming.
4. Compute the flake rate per test over a rolling window; the leaderboard guides the hunt.
5. Quarantine above the threshold: the test moves out of the blocking path with an owner and a restoration deadline.
6. Root-cause the top offenders: shared state, time and randomness dependence, order dependence, and resource leaks.
7. Fix by determinism: seeded randomness, frozen time, isolated state, and explicit waits — not by more retries.
8. Restore quarantined tests only after passing the stability window (for example, 30 green nightly runs).
9. Alert on quarantine aging: a test quarantined over its deadline escalates to deletion.
10. Report the trend: flake rate over time is the CI health metric that leadership sees.

## Inputs

- CI logs with per-test outcomes and retry history.
- Access to add nightly detection runs.
- The quarantine policy and thresholds.
- Owner mapping for tests.

## Outputs

- A flake detector with nightly repeated runs on fixed commits.
- Per-test flake rates with a rolling leaderboard.
- A quarantine workflow with owners, deadlines, and restoration criteria.
- Root-cause fixes for the top offenders.

## Key Rules

- A test that flips on the same commit is flaky by definition; no code change excuse applies.
- Rerun-until-green is measured, not tolerated: every rerun feeds the flake data.
- Quarantine has an owner and a deadline; unowned quarantines are deleted.
- Fixes create determinism (seeds, frozen time, isolation); retries are not fixes.
- Restoration requires a stability window; one green run proves nothing.
- Flaky signatures are clustered before diagnosis: timeouts and order dependence have different cures.
- The flake rate trend is published; rising trends page the CI owner.
- The blocking suite stays deterministic: quarantine exists to protect the red signal.

## Examples

```python
"""Flake detection: repeated runs, rates, and quarantine policy.

DetectFlakes runs each test N times on one commit; FlakeRate
computes the rolling rate; QuarantinePolicy applies the thresholds.
"""

from dataclasses import dataclass


@dataclass
class TestRunSeries:
    TestName: str
    Outcomes: list      # per-run: True (pass) / False (fail), same commit


def DetectFlakes(series: TestRunSeries) -> dict:
    # A flip on identical code is the definition of flakiness.
    outcomes = series.Outcomes
    if (len(outcomes) < 2):
        return {"test": series.TestName, "runs": len(outcomes), "flaky": False, "reason": "insufficient runs"}
    changed = any(a != b for a, b in zip(outcomes, outcomes[1:]))
    return {
        "test": series.TestName,
        "runs": len(outcomes),
        "flaky": changed,
        "pattern": "flaky" if (changed) else ("always-fails" if (not outcomes[0]) else "stable"),
    }


def FlakeRate(history: list, windowRuns: int = 100) -> dict:
    # history: chronological outcome list across CI runs.
    recent = history[-windowRuns:]
    failures = sum(1 for outcome in recent if (not outcome))
    return {
        "runs": len(recent),
        "failure_rate": round(failures / max(len(recent), 1), 4),
        "flaky_estimate": round(failures / max(len(recent), 1), 4) if (failures and all(recent[-1:])) else 0.0,
    }


def QuarantinePolicy(testName: str, rate: dict, config: dict) -> dict:
    # Above the threshold: quarantine with an owner and a deadline.
    if (rate["failure_rate"] <= config["quarantine_threshold"]):
        return {"test": testName, "action": "keep"}
    return {
        "test": testName,
        "action": "quarantine",
        "owner": config.get("owners", {}).get(testName, "team-lead"),
        "deadline_days": config["deadline_days"],
        "restoration_criteria": f"{config['stability_window']} consecutive green nightly runs",
    }


def RootCauseSignatures(failures: list) -> dict:
    # Cluster flaky failures by signature; each cluster has a typical cure.
    signatures = {
        "timeout": "condition waits instead of sleeps; check for unbounded waits",
        "order-dependence": "isolate state per test; no shared mutable fixtures",
        "port-conflict": "ephemeral ports per run; no fixed ports",
        "time-dependence": "frozen clock injection; no datetime.now() in code under test",
        "resource-leak": "teardown verification; connection pool exhaustion check",
    }
    clusters: dict = {}
    for failure in failures:
        reason = failure.get("reason", "unknown")
        for signature in signatures:
            if (signature in reason):
                clusters.setdefault(signature, []).append(failure["test"])
                break
        else:
            clusters.setdefault("unknown", []).append(failure["test"])
    return {"clusters": clusters, "cures": signatures}
```
