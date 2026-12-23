---
name: llm-deployment-guardrail
description: "Implement rate limiting, input validation, circuit breakers, and content filters around LLM APIs to keep deployments safe and available. Use this skill when asked to protect an LLM endpoint, add guardrails to a production deployment, design input validation for prompts, or configure circuit breakers for model providers."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [guardrails, rate-limiting, circuit-breaker, input-validation, availability]
related: [ai-security-compliance/llm-output-sanitizer, llmops-production/model-router-configurator, devops/health-endpoint-designer]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Deployment Guardrail

## When To Use

- An LLM endpoint is public or partner-facing and needs protection.
- A provider outage cascaded into application failure and a circuit breaker is needed.
- Prompt inputs need validation (length, structure, injection patterns) before reaching the model.
- Cost or abuse spikes require rate limiting per user and per key.
- A deployment must degrade gracefully when the model layer fails.

## Workflow

1. Enumerate the failure modes: provider outage, latency spikes, abusive traffic, prompt flooding, and oversized inputs.
2. Validate inputs at the edge: length caps, schema checks, and injection-pattern screening before any spend.
3. Apply layered rate limits: per user, per API key, and global, with distinct burst and sustained rates.
4. Implement the circuit breaker per provider: trip on error rate or latency threshold, half-open probe before recovery.
5. Define fallback behavior: cached answers, a queue with backpressure, or a safe canned response — per endpoint class.
6. Add output filtering as a separate stage from input validation; both run, neither substitutes for the other.
7. Load-test the guardrail stack: the protection itself must not become the outage.
8. Wire metrics and alerts: trip events, limit hits, and validation rejections, each with an owner.
9. Document the degradation ladder: what users see at each failure level.
10. Game-day the stack: kill the provider in staging and verify the ladder executes.

## Inputs

- The endpoint architecture and its consumers.
- Provider SLAs and failure history.
- Traffic profiles and abuse scenarios to defend against.
- The acceptable degradation behaviors per endpoint.

## Outputs

- A guardrail configuration: validators, rate limits, and breaker thresholds.
- Circuit-breaker implementation with half-open recovery and fallback routing.
- A degradation ladder documenting user-visible behavior per failure level.
- Load-test evidence that the guardrail stack holds under stress.

## Key Rules

- Input validation runs before any token is spent; invalid requests never reach the model.
- The circuit breaker trips per provider, never globally — one bad provider cannot take down the other paths.
- Fallbacks are explicit and tested; 'try again later' is a designed response, not an error page.
- Rate limits return structured errors with retry guidance, never silent drops.
- The guardrail path is load-tested; a protection layer that doubles latency is a defect.
- Every trip and limit hit is metric-logged with the trigger reason.
- Output filtering is a separate stage with its own tests; input validation is not a substitute.
- Breaker thresholds come from measured latency and error distributions, not defaults.

## Examples

```python
"""Circuit breaker and token-bucket rate limiter for LLM endpoints.

The breaker implements closed/open/half-open with failure-rate tripping;
the limiter enforces burst plus sustained budgets per client.
"""

import time


class CircuitBreaker:
    def __init__(self, failureThreshold: float = 0.5, minSamples: int = 20,
                 cooldownSeconds: float = 30.0):
        self.FailureThreshold = failureThreshold
        self.MinSamples = minSamples
        self.Cooldown = cooldownSeconds
        self.State = "closed"
        self.Outcomes: list = []
        self.OpenedAt = 0.0

    def Allow(self) -> bool:
        # Decide whether a request may proceed.
        if (self.State == "open"):
            if (time.monotonic() - self.OpenedAt >= self.Cooldown):
                self.State = "half-open"
            else:
                return False
        return True

    def Record(self, success: bool) -> None:
        # Record the outcome and evaluate the state machine.
        self.Outcomes.append(success)
        self.Outcomes = self.Outcomes[-100:]
        if (self.State == "half-open"):
            if (success):
                self.State = "closed"
                self.Outcomes = []
            else:
                self._Trip()
            return
        if (len(self.Outcomes) >= self.MinSamples):
            failures = sum(1 for ok in self.Outcomes if (not ok))
            if (failures / len(self.Outcomes) >= self.FailureThreshold):
                self._Trip()

    def _Trip(self) -> None:
        self.State = "open"
        self.OpenedAt = time.monotonic()


class TokenBucket:
    def __init__(self, capacity: int, refillPerSecond: float):
        self.Capacity = capacity
        self.Tokens = float(capacity)
        self.RefillRate = refillPerSecond
        self.LastRefill = time.monotonic()

    def Take(self, tokens: int = 1) -> bool:
        # Refill by elapsed time, then spend if budget allows.
        now = time.monotonic()
        self.Tokens = min(self.Capacity, self.Tokens + (now - self.LastRefill) * self.RefillRate)
        self.LastRefill = now
        if (self.Tokens >= tokens):
            self.Tokens -= tokens
            return True
        return False
```
