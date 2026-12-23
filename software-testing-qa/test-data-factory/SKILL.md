---
name: test-data-factory
description: "Generate realistic, anonymized synthetic data for test environments: schema-aware factories, referential integrity, and privacy safety. Use this skill when asked to create test data, build data factories for tests, anonymize production data for staging, or maintain referential integrity in test fixtures."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [test-data, factories, anonymization, referential-integrity, fixtures]
related: [llmops-production/synthetic-data-generator, data-engineering/data-anonymizer, software-testing-qa/qa-automation-architect]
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

# Test Data Factory

## When To Use

- Tests need realistic data, not 'test test'.
- Production data cannot go to staging; anonymized or synthetic data must.
- Test fixtures need referential integrity across tables.
- Test data creation must be reproducible and fast.
- Edge cases (empty, huge, unicode) need systematic generation.

## Workflow

1. Model the schema and its relationships: tables, foreign keys, and constraints the data must respect.
2. Choose the source strategy: fully synthetic for privacy, anonymized production for realism, or a measured mix.
3. Build factories per entity: deterministic generators seeded per test for reproducibility.
4. Enforce referential integrity: child factories pull parent ids from the parents the run created.
5. Generate edge-case variants deliberately: empty strings, maximum lengths, unicode, and boundary values.
6. Anonymize with consistency: one input identity maps to one output identity across tables and runs.
7. Keep volumes honest: the smallest dataset that exercises the behavior under test.
8. Version the fixtures with the schema; a schema migration updates the factories in the same commit.
9. Expose builders, not raw rows: tests compose entities with intent ('a user with 3 overdue invoices').
10. Verify privacy: no real names, emails, or ids survive into non-production environments.

## Inputs

- The target schema with constraints and relationships.
- Privacy requirements for test environments.
- The test framework and its fixture conventions.
- Edge-case requirements per entity.

## Outputs

- Schema-aware factories with deterministic seeding.
- Referential-integrity-preserving entity builders.
- Edge-case variant generators.
- A privacy verification pass over generated data.

## Key Rules

- Deterministic seeds per test: the same test regenerates the same data, always.
- Referential integrity is enforced by construction; orphaned foreign keys are factory bugs.
- Builders express intent; tests read like scenarios, not like INSERT statements.
- Anonymization is consistent: one identity in, one identity out, across every table.
- Edge cases are generated systematically, not remembered occasionally.
- Volumes stay minimal; giant datasets are for performance tests, not correctness tests.
- Factories version with the schema; migrations update factories in the same commit.
- Privacy verification runs on every staging refresh; leaks are release blockers.

## Examples

```python
"""Deterministic test-data factories with referential integrity.

Factories are seeded and relationship-aware; builders compose
entities with intent; edge variants are systematic.
"""

import random
from dataclasses import dataclass, field


class Factory:
    def __init__(self, seed: int = 7):
        self.Rng = random.Random(seed)
        self.Created = {"customers": [], "orders": [], "invoices": []}

    def Customer(self, **overrides) -> dict:
        # A builder: defaults with named overrides, intent over rows.
        record = {
            "customer_id": self.Rng.randint(1000, 999999),
            "name": f"Customer {self.Rng.randint(1, 9999)}",
            "email": f"user{self.Rng.randint(1, 99999)}@example.test",
            "tier": self.Rng.choice(["free", "standard", "premium"]),
            **overrides,
        }
        self.Created["customers"].append(record)
        return record

    def Order(self, customer: dict = None, itemCount: int = None, **overrides) -> dict:
        # Children reference parents created in the same run.
        if (customer is None):
            customer = self.Customer()
        items = itemCount if (itemCount is not None) else self.Rng.randint(1, 5)
        record = {
            "order_id": self.Rng.randint(10000, 9999999),
            "customer_id": customer["customer_id"],     # integrity by construction
            "item_count": items,
            "total_cents": items * self.Rng.randint(500, 5000),
            **overrides,
        }
        self.Created["orders"].append(record)
        return record

    def VerifyIntegrity(self) -> list:
        # No orphans: every child points at a created parent.
        customerIds = {c["customer_id"] for c in self.Created["customers"]}
        return [o["order_id"] for o in self.Created["orders"]
                if (o["customer_id"] not in customerIds)]


def EdgeVariants(base: dict) -> list:
    # Systematic edge cases over the base record's fields.
    variants = []
    for key, value in base.items():
        if (isinstance(value, str)):
            variants.append({**base, key: ""})
            variants.append({**base, key: "x" * 1000})
            variants.append({**base, key: "unicodé \u00e9\u0301 中文"})
        if (isinstance(value, int)):
            variants.append({**base, key: 0})
            variants.append({**base, key: -1})
            variants.append({**base, key: 2 ** 31 - 1})
    return variants


def AnonymizeConsistently(records: list, mapping: dict) -> list:
    # One identity in, one identity out, across tables and runs.
    anonymized = []
    for record in records:
        newRecord = dict(record)
        for field in ("name", "email", "customer_id"):
            if (field in newRecord):
                key = str(newRecord[field])
                if (key not in mapping):
                    mapping[key] = f"anon-{len(mapping):06d}"
                newRecord[field] = mapping[key]
        anonymized.append(newRecord)
    return anonymized
```
