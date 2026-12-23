---
name: performance-load-tester
description: "Simulate high-concurrency traffic to find bottlenecks: load models, ramp profiles, bottleneck analysis, and capacity recommendations. Use this skill when asked to load test a service, find its breaking point, measure latency under load, size capacity for peak traffic, or validate performance SLOs before launch."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [load-testing, performance, bottlenecks, capacity-planning, slo-validation]
related: [llmops-production/llm-latency-profiler, devops/capacity-planner, software-testing-qa/e2e-test-orchestrator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Performance Load Tester

## When To Use

- A service must handle expected peak traffic and the margin is unknown.
- Latency SLOs need validation under realistic load.
- The breaking point and its failure mode must be found before launch.
- Capacity sizing (instances, replicas) needs evidence.
- Regressions in throughput between releases need catching.

## Workflow

1. Model the workload honestly: endpoint mix, request shapes, and data sizes from production analytics.
2. Define the pass criteria before testing: p95/p99 latency and error rate at target throughput.
3. Choose the load profile: step ramp to find the knee, steady soak for stability, and spike for burst recovery.
4. Run a baseline first at low load; the baseline separates app behavior from load artifacts.
5. Ramp in steps, holding each level long enough to observe steady state; the knee appears in the latency curve.
6. Capture server telemetry alongside client metrics: CPU, memory, connection pools, and queue depths tell the story behind latency.
7. Identify the bottleneck at the knee: saturation of one resource explains the curve; fix, then re-run.
8. Soak at target load for hours: memory leaks and connection exhaustion appear late.
9. Report capacity: max sustainable throughput at SLO, the headroom to peak, and the recommended sizing.
10. Re-run per release; the throughput trend is a release metric like any other.

## Inputs

- Production traffic analytics for the workload model.
- The service's SLOs and expected peak traffic.
- A load-test environment that mirrors production shape.
- Server telemetry access.

## Outputs

- A workload model with endpoint mix and request shapes.
- Load test results: latency percentiles and error rates per load level.
- Bottleneck analysis at the knee with the evidence.
- Capacity recommendations with measured headroom.

## Key Rules

- Pass criteria are written before the first run; tuning targets mid-test is lying with statistics.
- Latency is reported in percentiles at each load level; averages hide the tail where SLOs die.
- The load-test environment mirrors production shape or the report says so loudly.
- Client metrics pair with server telemetry; latency without saturation data is a mystery novel.
- The knee of the curve is found, not the crash: capacity planning lives before the cliff.
- Soak tests run for hours; leaks laugh at 20-minute tests.
- One bottleneck is fixed per iteration; stacked fixes cannot be attributed.
- Every release re-runs the suite; throughput regression is a release blocker.

## Examples

```python
"""Load profile generation and bottleneck analysis.

RampProfile builds step and spike schedules; FindKnee locates the
saturation point from latency-versus-throughput observations.
"""

from dataclasses import dataclass
import statistics


@dataclass
class LoadStep:
    DurationSeconds: int
    ConcurrentUsers: int


def RampProfile(maxUsers: int, stepSize: int, holdSeconds: int = 120) -> list:
    # Step ramp: each level held long enough for steady state.
    return [LoadStep(holdSeconds, users)
            for users in range(stepSize, maxUsers + 1, stepSize)]


def SpikeProfile(baseUsers: int, spikeUsers: int, baseSeconds: int = 300,
                 spikeSeconds: int = 60, repeats: int = 3) -> list:
    # Base-then-spike: how the system recovers from bursts.
    profile = []
    for _ in range(repeats):
        profile.append(LoadStep(baseSeconds, baseUsers))
        profile.append(LoadStep(spikeSeconds, spikeUsers))
    return profile


def FindKnee(observations: list) -> dict:
    # observations: [{"users": int, "throughput": float, "p99_ms": float}]
    # The knee: throughput flattens while latency climbs.
    if (len(observations) < 3):
        return {"knee": None, "reason": "insufficient observations"}
    throughputs = [o["throughput"] for o in observations]
    latencies = [o["p99_ms"] for o in observations]
    maxThroughput = max(throughputs)
    kneeIndex = None
    for i in range(1, len(observations)):
        throughputGain = (throughputs[i] - throughputs[i - 1]) / max(throughputs[i - 1], 1e-9)
        latencyGain = (latencies[i] - latencies[i - 1]) / max(latencies[i - 1], 1e-9)
        if (throughputGain < 0.05 and latencyGain > 0.5):
            kneeIndex = i
            break
    if (kneeIndex is None):
        return {"knee": None, "reason": "no knee observed within tested range"}
    return {
        "knee_users": observations[kneeIndex]["users"],
        "knee_throughput": round(maxThroughput, 1),
        "knee_p99_ms": round(latencies[kneeIndex], 1),
    }


def SloVerdict(observations: list, slo: dict) -> dict:
    # Pass criteria evaluated at the target load level, as pre-registered.
    target = [o for o in observations if (o["users"] == slo["target_users"])]
    if (not target):
        return {"pass": False, "reason": "target load level not tested"}
    observed = target[0]
    return {
        "pass": (observed["p95_ms"] <= slo["p95_ms"] and observed["error_rate"] <= slo["max_error_rate"]),
        "observed_p95_ms": observed["p95_ms"],
        "slo_p95_ms": slo["p95_ms"],
        "observed_error_rate": observed["error_rate"],
    }
```
