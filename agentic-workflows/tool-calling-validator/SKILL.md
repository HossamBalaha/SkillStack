---
name: tool-calling-validator
description: "Define and enforce strict JSON schemas for agent function calling: parameter validation, enum constraints, and safe defaults with structured error recovery. Use this skill when asked to validate agent tool calls, define function schemas for tools, fix agents passing wrong arguments, or build a validation layer between the model and tool execution."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [function-calling, json-schema, validation, tool-safety, error-recovery]
related: [agentic-workflows/agent-fallback-designer, ai-security-compliance/agentic-tool-misuse-detector, prompt-engineering/output-format-enforcer]
prerequisites: []
outputs: [python, json, markdown]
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

# Tool Calling Validator

## When To Use

- An agent calls tools with malformed or wrong-typed arguments.
- Tool schemas must be defined and enforced before execution.
- The model needs structured errors so it can correct its own calls.
- Tool calls with dangerous defaults must be caught before execution.
- A validation layer is needed between the model's output and real side effects.

## Workflow

1. Write the tool schema: name, description, parameters with types, enums, ranges, and required flags.
2. Make descriptions instructional: the model reads them to decide arguments; ambiguity becomes bad calls.
3. Validate at the boundary: every call is checked against the schema before execution.
4. Return structured errors with the offending field, the expected type, and an example — the model can self-correct.
5. Apply safe defaults for optional parameters; never let the model guess infrastructure settings.
6. Add semantic checks beyond types: date ranges, id existence, and permission scopes.
7. Log every call attempt: the raw model output, the validation verdict, and the executed call.
8. Track validation failure rates per tool; a high rate means the schema or description is wrong.
9. Iterate the descriptions where failures cluster; the fix is usually wording, not code.
10. Load-test the validator: it must add single-digit milliseconds, never latency spikes.

## Inputs

- The tool inventory with their real parameter semantics.
- Existing traces of model calls (to see what the model actually gets wrong).
- The execution environment's permission model.
- Latency budget for the validation layer.

## Outputs

- JSON schemas for every tool with instructional descriptions.
- A boundary validator with structured, correctable error messages.
- A call-attempt log schema for debugging and schema iteration.
- Per-tool validation-failure metrics.

## Key Rules

- No tool executes without passing its schema; the validator is the only path to execution.
- Error messages teach: field, expected type, example value — the model retries correctly.
- Descriptions are written for the model, with units, formats, and constraints spelled out.
- Enum-constrained parameters never accept free text.
- Optional parameters get safe defaults in code, never model-chosen values for infrastructure concerns.
- Validation failure rates feed back into schema and description edits.
- The raw model output is logged before parsing — malformed JSON is evidence.
- The validator itself is unit-tested with valid, invalid, and adversarial payloads.

## Examples

```python
"""A boundary validator for agent tool calls.

Schemas are declarative; errors are structured so the model can
self-correct on the next attempt.
"""

from dataclasses import dataclass


TOOL_SCHEMAS = {
    "query_database": {
        "description": "Run a read-only SQL SELECT query. table must be one of the allowed tables; limit must be 1-1000.",
        "parameters": {
            "table": {"type": "str", "enum": ["orders", "customers", "events"], "required": True},
            "columns": {"type": "list", "required": False, "default": ["*"]},
            "limit": {"type": "int", "min": 1, "max": 1000, "required": False, "default": 100},
        },
    },
}


@dataclass
class ValidationResult:
    Ok: bool
    Errors: list
    NormalizedCall: dict = None


def ValidateCall(toolName: str, arguments: dict) -> ValidationResult:
    # Check the call against its schema before execution.
    schema = TOOL_SCHEMAS.get(toolName)
    if (schema is None):
        return ValidationResult(False, [{"field": "tool", "error": f"unknown tool: {toolName}"}])
    errors = []
    normalized = {"tool": toolName, "arguments": {}}
    params = schema["parameters"]
    for name, spec in params.items():
        value = arguments.get(name, spec.get("default"))
        if (value is None and spec.get("required")):
            errors.append({"field": name, "error": "missing required parameter", "example": _Example(spec)})
            continue
        if (value is None):
            continue
        if (spec["type"] == "int" and not isinstance(value, int)):
            errors.append({"field": name, "error": "must be an integer", "example": 42})
            continue
        if ("enum" in spec and value not in spec["enum"]):
            errors.append({"field": name, "error": f"must be one of {spec['enum']}"})
            continue
        if ("min" in spec and isinstance(value, int) and value < spec["min"]):
            errors.append({"field": name, "error": f"must be >= {spec['min']}", "example": spec["min"]})
            continue
        normalized["arguments"][name] = value
    if (errors):
        return ValidationResult(False, errors)
    return ValidationResult(True, [], normalized)


def _Example(spec: dict):
    # A concrete example value for the error message.
    if ("enum" in spec):
        return spec["enum"][0]
    return {"str": "example", "int": 42, "list": ["a", "b"]}.get(spec["type"], None)
```
