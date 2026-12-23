---
name: mock-server-builder
description: "Create dynamic, stateful mock APIs for isolated testing: request matching, stateful scenarios, latency and failure injection, and OpenAPI-driven generation. Use this skill when asked to mock an API for testing, build a stateful mock server, simulate API failures and latency, or generate mocks from an OpenAPI spec."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [mock-server, service-virtualization, stateful-mocks, failure-injection, openapi]
related: [software-testing-qa/api-contract-tester, agentic-workflows/agentic-api-integrator, software-testing-qa/test-data-factory]
prerequisites: []
outputs: [python, yaml, json, markdown]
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

# Mock Server Builder

## When To Use

- Tests must run without the real third-party or downstream services.
- Mocks need state: create-then-fetch flows, not canned responses.
- Failure modes (timeouts, 500s, rate limits) need simulation.
- Mocks should generate from the OpenAPI spec, not hand-written JSON.
- Parallel test runs need isolated mock instances.

## Workflow

1. Generate the mock surface from the OpenAPI spec: routes, methods, and response schemas.
2. Implement request matching: method, path, headers, and body predicates, with the most specific match winning.
3. Add stateful scenarios: a created resource is fetchable; a paid order cannot be paid again — sequences, not singletons.
4. Inject realistic behavior: latency distributions, intermittent failures, and rate-limit responses with the documented headers.
5. Scenario controls: an admin endpoint switches scenarios (happy, degraded, outage) mid-test.
6. Persist state per test run: each run gets its own mock namespace; parallel runs never share.
7. Record real interactions once and replay: contract-faithful responses without live traffic.
8. Verify calls: tests assert the system under test made the expected requests with the expected payloads.
9. Log every request with the matched rule for debugging test failures.
10. Version the mock definitions with the spec; a spec change regenerates the mocks.

## Inputs

- The OpenAPI spec of the service to mock.
- The scenarios tests need (happy, degraded, outage, edge cases).
- Latency and failure characteristics to simulate.
- The test framework's integration pattern.

## Outputs

- An OpenAPI-generated mock server with request matching.
- Stateful scenario behavior with admin switching.
- Latency and failure injection configuration.
- Call verification and per-request logging.

## Key Rules

- Mocks generate from the spec; hand-maintained JSON drifts from the contract immediately.
- Stateful scenarios match real semantics: idempotency, uniqueness, and state transitions behave as documented.
- Failure injection covers the documented failure modes: timeouts, 5xx, and rate limits with correct headers.
- Every test run gets isolated state; shared mock state couples parallel tests.
- Call verification exists: the mock records requests so tests assert on the interaction, not just the response.
- Latency simulation is distribution-based; a fixed 200ms delay tests nothing.
- Scenario switching is an explicit control, not a hidden global.
- Mock definitions version with the spec and regenerate in CI.

## Examples

```python
"""A stateful mock engine with matching, scenarios, and failure injection.

Routes carry predicates; state stores resources; the scenario
switch changes behavior mid-test; every request is recorded.
"""

import random
import time
from dataclasses import dataclass, field


@dataclass
class MockRoute:
    Method: str
    Path: str
    Scenario: str = "default"      # default | degraded | outage
    LatencyMs: tuple = (20, 60)    # (min, max) sampled per request
    FailRate: float = 0.0


class MockServer:
    def __init__(self, seed: int = 1):
        self.Routes: list = []
        self.State: dict = {}             # resourceName -> {id: record}
        self.RecordedRequests: list = []
        self.Rng = random.Random(seed)

    def Handle(self, method: str, path: str, body: dict = None) -> dict:
        # Match the most specific route; apply latency and failure rules.
        self.RecordedRequests.append({"method": method, "path": path, "body": body})
        route = self._Match(method, path)
        if (route is None):
            return {"status": 404, "body": {"error": "no matching mock route"}}
        time.sleep(self.Rng.uniform(*route.LatencyMs) / 1000.0)
        if (route.FailRate and self.Rng.random() < route.FailRate):
            return {"status": 503, "body": {"error": "injected failure"}}
        if (route.Path.startswith("/api/resources")):
            return self._ResourcesBehavior(method, body)
        return {"status": 200, "body": {}}

    def _Match(self, method: str, path: str):
        # First match wins; routes are registered most-specific-first.
        for route in self.Routes:
            if (route.Method == method and path.startswith(route.Path)):
                return route
        return None

    def _ResourcesBehavior(self, method: str, body: dict) -> dict:
        # Stateful: created resources are fetchable; ids are unique.
        store = self.State.setdefault("resources", {})
        if (method == "POST"):
            resourceId = f"res-{len(store) + 1}"
            store[resourceId] = body or {}
            return {"status": 201, "body": {"id": resourceId, **(body or {})}}
        if (method == "GET"):
            resourceId = path.rsplit("/", 1)[-1]
            if (resourceId in store):
                return {"status": 200, "body": {"id": resourceId, **store[resourceId]}}
            return {"status": 404, "body": {"error": "not found"}}
        return {"status": 405, "body": {"error": "method not mocked"}}

    def SetScenario(self, scenario: str) -> None:
        # Scenario switching: an explicit mid-test control.
        for route in self.Routes:
            if (scenario == "outage" and "/api/" in route.Path):
                route.FailRate = 1.0
            elif (scenario == "degraded" and "/api/" in route.Path):
                route.LatencyMs = (800, 2000)

    def VerifyCalled(self, method: str, path: str) -> bool:
        # Interaction assertions: did the system under test call us?
        return any(r["method"] == method and r["path"].startswith(path)
                   for r in self.RecordedRequests)
```
