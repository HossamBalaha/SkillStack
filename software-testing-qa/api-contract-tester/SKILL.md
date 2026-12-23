---
name: api-contract-tester
description: "Verify that services adhere to their OpenAPI specifications with schema validation, example verification, and compatibility checks in CI. Use this skill when asked to test APIs against their contracts, validate OpenAPI specs, catch breaking API changes in CI, or set up consumer-driven contract testing between services."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [contract-testing, openapi, schema-validation, compatibility, consumer-driven]
related: [agentic-workflows/agentic-api-integrator, software-testing-qa/test-coverage-analyzer, cloud-data-architecture/data-contract-enforcer]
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

# API Contract Tester

## When To Use

- Services drift from their published OpenAPI specs.
- Breaking API changes must be caught before deploy, not by consumers.
- Consumer-driven contracts between services need verifying.
- Spec examples must actually match real responses.
- A contract-testing pipeline is being set up.

## Workflow

1. Validate the spec itself first: parseable, unique operation ids, resolvable references, and examples that conform to schemas.
2. Generate contract tests from the spec: hit every operation with valid requests and validate responses against schemas.
3. Verify the documented examples: each example request produces the documented example response shape.
4. Check error contracts: every documented error code is actually produced by its documented condition.
5. Add compatibility checking to CI: additive changes pass; removals, type changes, and tightened constraints fail.
6. Adopt consumer-driven contracts: consumers publish their expectations; providers verify against the combined pact.
7. Run provider verification on every provider change; a consumer-visible break fails the provider build.
8. Handle versioning: contracts are per major version; v2 verification does not block v1 changes.
9. Publish verification results to the broker or registry so consumers see compatibility status.
10. Review specs for undocumented behavior found during testing: the spec wins or the code wins, but they agree.

## Inputs

- The OpenAPI specifications and their versions.
- A running instance of each service for verification.
- Consumer expectations for consumer-driven contracts.
- The CI integration points.

## Outputs

- Spec validation and example verification results.
- Generated contract tests per operation with error-contract checks.
- Compatibility gates in CI with additive-versus-breaking classification.
- Consumer-driven pact verification results published to a registry.

## Key Rules

- The spec is the contract: code that disagrees with the spec is a bug in one of them, immediately.
- Compatibility checking classifies changes: additive passes, breaking fails — no judgment calls at 2 a.m.
- Error responses are contracted too: undocumented 500s and undocumented error shapes are failures.
- Every documented example is verified against a live response, not just against the schema.
- Consumer-driven pacts verify on the provider's build; the consumer never discovers the break.
- Contracts are versioned per major version; cross-version verification noise is configuration debt.
- Verification results are published where both teams look; a pass that nobody sees is a rumor.
- Undocumented behavior found in testing becomes either spec or deletion — never folklore.

## Examples

```python
"""Contract verification: schema checks and compatibility classification.

ValidateResponse checks a live response against the operation's
schema; ClassifySpecDiff separates additive from breaking changes.
"""

from dataclasses import dataclass


@dataclass
class ResponseSchema:
    StatusCodes: dict          # code -> {"required": [...], "types": {...}, "nullable": set}


def ValidateResponse(status: int, body: dict, schema: ResponseSchema) -> list:
    # Status documented, required present, types correct.
    violations = []
    contract = schema.StatusCodes.get(status)
    if (contract is None):
        return [f"status {status} not documented in the contract"]
    for field in contract.get("required", []):
        if (field not in body):
            violations.append(f"missing required field: {field}")
    for field, expectedType in contract.get("types", {}).items():
        value = body.get(field)
        if (field in body and value is not None and not isinstance(value, expectedType)):
            violations.append(f"field {field}: expected {expectedType.__name__}, got {type(value).__name__}")
    for field in contract.get("nullable", set()):
        if (body.get(field) is None and field not in contract.get("nullable", set())):
            violations.append(f"field {field}: null but not nullable")
    return violations


def ClassifySpecDiff(oldSpec: dict, newSpec: dict) -> dict:
    # Additive changes are compatible; the rest break someone.
    breaking, additive = [], []
    oldPaths = oldSpec.get("paths", {})
    newPaths = newSpec.get("paths", {})
    for path, methods in oldPaths.items():
        if (path not in newPaths):
            breaking.append({"change": "endpoint_removed", "endpoint": path})
            continue
        for method, definition in methods.items():
            if (method not in newPaths[path]):
                breaking.append({"change": "method_removed", "endpoint": path, "method": method})
    for path, methods in newPaths.items():
        if (path not in oldPaths):
            additive.append({"change": "endpoint_added", "endpoint": path})
    return {"breaking": breaking, "additive": additive}


def CiVerdict(diff: dict, majorVersionBumped: bool) -> dict:
    # Breaking changes require a version bump and a migration note.
    if (not diff["breaking"]):
        return {"pass": True, "reason": "additive-only spec change"}
    if (majorVersionBumped):
        return {"pass": True, "reason": "breaking change with major version bump"}
    return {"pass": False, "reason": f"breaking change without version bump: {diff['breaking'][:3]}"}
```
