---
name: data-contract-enforcer
description: "Define and validate schema and quality contracts between data producers and consumers, with breaking-change detection and compatibility gates in CI. Use this skill when asked to write a data contract, enforce schemas between producer and consumer teams, detect breaking schema changes, or negotiate data quality SLAs."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-contracts, schema-compatibility, breaking-changes, quality-sla, producer-consumer]
related: [cloud-data-architecture/data-mesh-architect, data-engineering/data-schema-enforcer, cloud-data-architecture/data-observability-setup]
prerequisites: []
outputs: [python, json, yaml, markdown]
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

# Data Contract Enforcer

## When To Use

- Upstream schema changes keep breaking downstream consumers.
- Producers and consumers need a formal agreement on schema and quality.
- Breaking changes must be caught in CI, not in production dashboards.
- Data quality expectations (not-null, ranges, uniqueness) need contractual form.
- A data mesh needs contract enforcement between domains.

## Workflow

1. Write the contract: schema (fields, types, nullability) plus quality clauses (freshness, completeness, uniqueness, ranges).
2. Version the contract semantically and store it where both producer and consumer CI can read it.
3. Generate the producer's serialization schema and the consumer's parser from the same contract — one source of truth.
4. Implement compatibility checking: additions are backward-compatible; renames, type changes, and removals are breaking.
5. Gate producer CI on the contract: a breaking change without a contract bump fails the build.
6. Gate consumer CI on the contract: consumers pin a version and get warned on deprecation windows.
7. Add runtime validation on the consumer side: incoming data that violates the contract quarantines with the contract id.
8. Define the deprecation process: v2 ships in parallel, v1 consumers migrate within the window, then v1 closes.
9. Monitor contract compliance: violation rates by clause, per producer.
10. Review contracts quarterly: unused fields are deprecated, not accumulated.

## Inputs

- The current schema in production and its change history.
- The consumer list and their tolerance for change.
- Quality expectations per dataset.
- The CI systems on both sides.

## Outputs

- A versioned data contract with schema and quality clauses.
- CI gates for producer compatibility and consumer pinning.
- Runtime validation with quarantine on the consumer side.
- A deprecation process with parallel-version windows.

## Key Rules

- One source of truth: producer serialization and consumer parsing generate from the same contract.
- Breaking changes fail producer CI unless the contract version bumps with a migration note.
- Additive changes stay backward-compatible; when they cannot, they are breaking.
- Quality clauses are enforced and monitored, not aspirational paragraphs.
- Consumers pin contract versions and are notified before deprecation windows close.
- Runtime violations quarantine the batch and page the producer owner — the contract names owners.
- Contracts are reviewed quarterly; dead fields are deprecated deliberately.
- The contract records the human agreement: who owns, who consumes, who approves changes.

## Examples

```python
"""Contract compatibility checking for schema evolution.

ClassifyChange sorts proposed edits into compatible and breaking;
the CI gate fails on breaking without a version bump.
"""

from dataclasses import dataclass


@dataclass
class FieldSpec:
    Type: str
    Nullable: bool


def ClassifyChange(oldFields: dict, newFields: dict) -> dict:
    # Additive changes are compatible; the rest break someone.
    compatible, breaking = [], []
    for name, spec in newFields.items():
        if (name not in oldFields):
            compatible.append({"change": "field_added", "field": name})
            continue
        old = oldFields[name]
        if (old.Type != spec.Type):
            breaking.append({"change": "type_changed", "field": name,
                             "from": old.Type, "to": spec.Type})
        elif (old.Nullable and not spec.Nullable):
            breaking.append({"change": "nullability_tightened", "field": name})
    for name in oldFields:
        if (name not in newFields):
            breaking.append({"change": "field_removed", "field": name})
    return {"compatible": compatible, "breaking": breaking}


def CiVerdict(changeReport: dict, contractVersionBumped: bool) -> dict:
    # The gate: breaking requires a major version bump and migration note.
    if (not changeReport["breaking"]):
        return {"pass": True, "reason": "backward-compatible change"}
    if (contractVersionBumped):
        return {"pass": True, "reason": "breaking change with version bump; run the deprecation window"}
    return {"pass": False, "reason": f"breaking change without version bump: {changeReport['breaking']}"}


def ValidateRecord(record: dict, schema: dict) -> list:
    # Consumer-side runtime validation against the contract.
    violations = []
    for field, spec in schema.items():
        value = record.get(field)
        if (value is None and not spec.get("nullable", False)):
            violations.append({"field": field, "clause": "not_null"})
        elif (value is not None and "enum" in spec and value not in spec["enum"]):
            violations.append({"field": field, "clause": "enum"})
        elif (value is not None and "minimum" in spec and value < spec["minimum"]):
            violations.append({"field": field, "clause": "range"})
    return violations
```
