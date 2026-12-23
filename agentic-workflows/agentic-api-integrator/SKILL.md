---
name: agentic-api-integrator
description: "Automatically generate and validate API connectors for third-party SaaS from OpenAPI specifications: client generation, auth wiring, and contract tests. Use this skill when asked to connect an agent to a SaaS API, generate an API client from a spec, validate API connectors, or maintain integrations when providers change."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [api-integration, openapi, client-generation, contract-testing, connectors]
related: [agentic-workflows/tool-calling-validator, software-testing-qa/api-contract-tester, agentic-workflows/agent-identity-manager]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agentic API Integrator

## When To Use

- An agent needs to use a third-party SaaS API.
- API clients should be generated from OpenAPI specs, not hand-copied.
- Integrations break when providers change and need contract tests.
- Auth flows per provider need wiring into one consistent pattern.
- A connector library for many providers needs consistent structure.

## Workflow

1. Obtain the provider's OpenAPI specification; if absent, generate one from documented examples and mark it unofficial.
2. Validate the spec: parse, check for duplicate operation ids, and resolve references.
3. Generate the client with typed operations, one function per operation id, from the spec.
4. Wire authentication per provider type: API key, OAuth client credentials, or bearer — one consistent pattern.
5. Wrap operations as agent tools with schemas derived from the spec's parameter definitions.
6. Write contract tests per operation the agent uses: happy path plus documented error codes.
7. Handle pagination and rate limits uniformly: cursor, offset, and header-based patterns in the base client.
8. Version the connector against the provider's spec version; providers version, connectors track.
9. Monitor for provider drift: contract tests run on a schedule and catch breaking changes early.
10. Document each connector: auth type, scopes, rate limits, and quirks.

## Inputs

- The provider's OpenAPI specification or API documentation.
- Authentication credentials and their type.
- The operations the agent actually needs (usually a subset).
- Rate limit and pagination expectations.

## Outputs

- A generated, typed client from the provider spec.
- Agent tool wrappers with schemas derived from the spec.
- Contract tests per used operation with error-code coverage.
- A connector document: auth, scopes, limits, and quirks.

## Key Rules

- Clients are generated from specs; hand-copied endpoints are deleted on review.
- Every connector carries the spec version it was generated from.
- Only the needed operations become agent tools; the rest of the client stays unused.
- Contract tests run on a schedule — provider drift is caught before users are.
- Auth credentials come from the identity manager, never the connector config.
- Pagination and rate limiting are handled in the base client, not per endpoint.
- Spec validation problems are fixed at generation, not worked around at runtime.
- Provider quirks are documented in the connector, not discovered in production.

## Examples

```python
"""Spec-driven connector generation for agent tools.

From a parsed OpenAPI spec, the generator emits the tool schema the
validator enforces and the operation map the client calls.
"""

from dataclasses import dataclass


@dataclass
class GeneratedTool:
    OperationId: str
    ToolName: str
    Description: str
    Parameters: dict          # schema-carrying parameter specs
    AuthScopes: list


def ParseSpec(spec: dict) -> list:
    # Flatten paths + methods into operations with unique ids.
    operations = []
    for path, methods in (spec.get("paths") or {}).items():
        for method, definition in methods.items():
            if (method not in {"get", "post", "put", "patch", "delete"}):
                continue
            operations.append({
                "operation_id": definition.get("operationId", f"{method}_{path}"),
                "method": method,
                "path": path,
                "summary": definition.get("summary", ""),
                "parameters": definition.get("parameters", []),
                "security": definition.get("security", spec.get("security", [])),
            })
    return operations


def EmitToolSchema(operation: dict) -> GeneratedTool:
    # One agent tool per operation with parameters from the spec.
    parameters = {}
    for parameter in operation.get("parameters", []):
        parameters[parameter["name"]] = {
            "type": parameter.get("schema", {}).get("type", "string"),
            "required": parameter.get("required", False),
        }
        if ("enum" in parameter.get("schema", {})):
            parameters[parameter["name"]]["enum"] = parameter["schema"]["enum"]
    return GeneratedTool(
        OperationId=operation["operation_id"],
        ToolName=operation["operation_id"],
        Description=operation.get("summary") or operation["operation_id"],
        Parameters=parameters,
        AuthScopes=[list(s.keys()) for s in operation.get("security", [])],
    )


def DetectDrift(specVersion: str, contractResults: list) -> dict:
    # Contract failures mean the provider moved; the connector follows.
    failures = [r for r in contractResults if (not r["passed"])]
    return {
        "spec_version": specVersion,
        "drift_detected": bool(failures),
        "failing_operations": [r["operation_id"] for r in failures],
        "action": "regenerate connector and update tool schemas" if (failures) else "none",
    }
```
