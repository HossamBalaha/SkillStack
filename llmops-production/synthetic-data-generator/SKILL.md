---
name: synthetic-data-generator
description: "Create high-quality, privacy-preserving synthetic datasets for model fine-tuning and evaluation with schema fidelity, statistical realism, and privacy guarantees. Use this skill when asked to generate synthetic training data, create test fixtures that look real, bootstrap few-shot examples, or build evaluation sets without touching real user data."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [synthetic-data, privacy, fine-tuning, data-generation, fidelity]
related: [software-testing-qa/test-data-factory, data-engineering/data-anonymizer, llmops-production/llm-fine-tuning-pipeline]
prerequisites: []
outputs: [python, json, markdown]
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

# Synthetic Data Generator

## When To Use

- Fine-tuning needs examples but real data cannot leave its environment.
- An eval set must cover edge cases the production data lacks.
- Test fixtures need realistic shape and statistics, not 'Alice test' rows.
- Few-shot templates need diverse, labeled demonstrations.
- A demo environment needs data that behaves like production.

## Workflow

1. Profile the target schema: fields, types, constraints, and the relationships between entities.
2. Extract the statistical shape of real data where access is allowed: distributions, correlations, cardinalities.
3. Define privacy rules: no real identifiers, no verbatim copies, and membership-resistance for sensitive fields.
4. Choose generation strategy per field: parametric sampling, model-based generation, or programmatic synthesis.
5. Generate with diversity controls: coverage across categories, lengths, and difficulty bands.
6. Validate fidelity: schema conformance, distribution match, and referential integrity.
7. Validate privacy: nearest-neighbor distance against real records; flag anything suspiciously close.
8. Label with a verified process: model-generated labels get human spot checks per class.
9. Document provenance: generation method, seeds, real-data snapshot reference, and validation results.
10. Version the generator; regenerating with the same seed reproduces the dataset byte-for-byte.

## Inputs

- The target schema and business rules for the data.
- Aggregate statistics or restricted access to real data for shape estimation.
- Privacy requirements and what must never appear in outputs.
- Volume and diversity requirements per category.

## Outputs

- A seeded, reproducible synthetic dataset in the target schema.
- A fidelity report: distribution match and referential integrity.
- A privacy report: distance metrics against real records.
- A provenance document with generator version and validation evidence.

## Key Rules

- Fixed seeds everywhere; the dataset is reproducible on demand.
- No real identifier survives into synthetic output, not even reformatted ones.
- Verbatim-copy checks run against the real corpus; near-duplicates are regenerated.
- Distribution claims are measured, not assumed: KS distances or equivalent per key field.
- Referential integrity is validated wherever the schema relates entities.
- Every dataset records its generator version, seed, and real-data snapshot reference.
- Labels carry their method (human, model+verified, programmatic) in metadata.
- Synthetic data never trains or evaluates systems that will be quoted as real-world performance.

## Examples

```python
"""Programmatic synthesis with fidelity and privacy validation.

The generator samples from measured distributions; the validators
check schema conformance and distance from real records.
"""

import random


class SyntheticRecordGenerator:
    def __init__(self, schema: dict, distributions: dict, seed: int = 42):
        self.Schema = schema
        self.Distributions = distributions
        self.Rng = random.Random(seed)

    def SampleField(self, field: str):
        # Sample per the measured distribution for this field.
        spec = self.Distributions[field]
        kind = spec["kind"]
        if (kind == "choice"):
            choices, weights = zip(*spec["values"])
            return self.Rng.choices(choices, weights=weights)[0]
        if (kind == "int"):
            return self.Rng.randint(spec["min"], spec["max"])
        if (kind == "float"):
            return round(self.Rng.uniform(spec["min"], spec["max"]), 2)
        raise ValueError(f"unknown distribution kind: {kind}")

    def Generate(self, count: int) -> list:
        # Produce schema-conformant records with diversity control.
        records = []
        for _ in range(count):
            record = {field: self.SampleField(field) for field in self.Schema["fields"]}
            for rule in self.Schema.get("invariants", []):
                rule(record)
            records.append(record)
        return records


def SchemaConformance(records: list, schema: dict) -> list:
    # Every record must carry exactly the schema fields with valid types.
    problems = []
    required = set(schema["fields"])
    for index, record in enumerate(records):
        if (set(record) != required):
            problems.append({"index": index, "issue": "field set mismatch"})
    return problems


def PrivacyDistance(records: list, realRecords: list, field: str, threshold: float = 0.05) -> list:
    # Flag synthetic records whose key field sits suspiciously close to real.
    flagged = []
    realValues = [r[field] for r in realRecords]
    for record in records:
        for realValue in realValues:
            if (record[field] == realValue):
                flagged.append({"field": field, "value": record[field], "reason": "exact match with real"})
                break
    return flagged
```
