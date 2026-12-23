---
name: chaos-engineering-experimenter
description: "Design controlled failure experiments that verify system resilience: hypothesis definition, blast radius control, steady-state baselines, and automated aborts. Use this skill when asked to run chaos experiments, test system resilience to failures, verify failover behavior, practice game days, or build confidence in recovery mechanisms."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [chaos-engineering, resilience, game-days, blast-radius, steady-state]
related: [agentic-workflows/agent-fallback-designer, devops/disaster-recovery-planner, llmops-production/llm-deployment-guardrail]
prerequisites: []
outputs: [yaml, python, markdown]
difficulty: advanced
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

# Chaos Engineering Experimenter

## When To Use

- Recovery mechanisms exist but have never been tested.
- Resilience claims need evidence, not architecture diagrams.
- A game day is planned to practice failure response.
- Failover, degradation, and retry behavior need verification.
- Hidden single points of failure must be found before production finds them.

## Workflow

1. Define the steady state: the measurable normal (error rate, latency, throughput) the system should hold.
2. Form the hypothesis: 'if X fails, the steady state holds because of Y' — falsifiable, specific, with the mechanism named.
3. Bound the blast radius: experiment on staging first, on one AZ or one instance, with a service allowlist.
4. Install the automated abort: steady-state breach stops the experiment immediately, no human in the loop.
5. Instrument before injecting: dashboards and alerts must show the failure clearly, or the observability is the finding.
6. Run the smallest experiment that tests the hypothesis; scale up only on clean results.
7. Record what happened versus what was expected: surprises are the value, confirmations are the tax.
8. Turn findings into work: retry gaps, missing circuit breakers, and alert blindness get tickets with evidence.
9. Schedule game days: rehearsed failure response with humans in the loop, on staging or production with consent.
10. Grow the experiment library: every real incident becomes a chaos experiment that verifies its fix.

## Inputs

- The system architecture and its resilience mechanisms.
- Steady-state metrics and their normal bands.
- The risk appetite for production experiments.
- Observability infrastructure.

## Outputs

- An experiment library with hypotheses, blast radii, and abort conditions.
- Automated abort wiring tied to steady-state metrics.
- Experiment results: expected versus observed, with the surprises highlighted.
- Findings converted to tickets with evidence attached.

## Key Rules

- No hypothesis, no experiment: 'let's see what happens' is an outage, not science.
- The automated abort runs without humans; steady-state breach stops everything instantly.
- Blast radius is bounded and explicit: service, zone, and instance counts, written in the experiment file.
- Instrumentation precedes injection: if you cannot see the failure, the finding is the observability.
- Staging before production, always; production experiments need consent and off-peak windows.
- Surprises are recorded in detail; a confirmation is the cheapest possible outcome.
- Every real incident seeds a new experiment that verifies its fix permanently.
- Game days rehearse humans as much as systems; the runbook is part of the test.

## Examples

```yaml
# A chaos experiment definition with hypothesis and abort conditions.
experiment: primary-db-failover
hypothesis: >
  If the primary database fails, the steady state holds because
  automatic failover promotes the replica within 30 seconds and
  the connection pool re-establishes without application restarts.
steady_state:
  metrics:
    - name: "api.error_rate"
      query: "rate(http_5xx[1m]) / rate(http_total[1m])"
      max: 0.01
    - name: "api.p99_latency_ms"
      query: "histogram_quantile(0.99, rate(http_duration_bucket[5m]))"
      max: 800
  pre_check_duration_seconds: 300
blast_radius:
  environment: "staging"
  scope: "database-primary"
  services_affected: ["orders-api", "payments-api"]
  max_instances: 1
method:
  action: "terminate-primary-db"
  verify:
    - "failover completed within 30s"
    - "no connection-pool exhaustion in app logs"
    - "no manual intervention required"
abort:
  automatic: true
  conditions:
    - "api.error_rate > 0.05 for 2m"
    - "api.p99_latency_ms > 2000 for 2m"
    - "failover not completed within 120s"
rollback: "restore primary from snapshot; documented runbook step 4"
schedule:
  cadence: "monthly and 48h after any failover-related change"
```
