---
name: property-based-tester
description: "Generate randomized inputs with Hypothesis-style strategies to verify code invariants instead of hand-picked examples. Use this skill when asked to write property-based tests, find edge cases with random inputs, test invariants like round-trip serialization, or shrink failing cases automatically."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [property-based-testing, hypothesis, invariants, fuzzing, shrinking]
related: [software-testing-qa/test-coverage-analyzer, ml-engineering/reproducible-experiment-runner, software-testing-qa/mutation-testing-runner]
prerequisites: []
outputs: [python, markdown]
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

# Property-Based Tester

## When To Use

- Hand-written example tests miss edge cases that random inputs find.
- Invariants (round-trips, ordering, idempotency) need systematic verification.
- A parser, serializer, or transformation needs torture-testing.
- Failing inputs need automatic shrinking to minimal reproducers.
- Test suites need higher defect discovery per line of test code.

## Workflow

1. Identify the invariants: properties that must hold for ALL valid inputs, not just examples.
2. Write properties as testable predicates: round-trip equality, ordering preservation, idempotency, and type preservation.
3. Build input strategies per domain: bounded integers, unicode strings, dates, and composite generators for domain objects.
4. Constrain strategies to the valid input space; invalid inputs belong in a separate rejection-property test.
5. Run with a fixed seed in CI for reproducibility, and a fresh seed nightly for exploration.
6. Read failures through the shrunk case: the minimal reproducer is the bug report.
7. Add regression examples from shrunk failures as permanent unit tests.
8. Bound the search: deadlines and max examples per property so CI stays fast.
9. Combine with stateful testing for stateful systems: rule sequences with invariants checked between steps.
10. Review properties quarterly — new invariants discovered in code review become new properties.

## Inputs

- The function or system under test with its documented contract.
- The input domain and its constraints.
- Known invariants or the source to derive them from.
- CI time budget for randomized runs.

## Outputs

- A property suite with strategies and invariant predicates.
- Stateful rule-based tests for stateful systems.
- Shrunk minimal reproducers for every failure found.
- Regression examples from failures as permanent tests.

## Key Rules

- Properties state what must always hold; example tests only state what once worked.
- Strategies match the real input domain: over-broad strategies waste runs on invalid inputs.
- CI runs fixed seeds; exploration runs fresh seeds on a schedule.
- Every failure is reproduced by its shrunk case before it is called a bug.
- Shrunk failures become permanent regression examples.
- Invalid inputs get their own rejection properties — errors must be correct too.
- Deadlines and example budgets keep property suites CI-friendly.
- Stateful systems get rule-based stateful tests, not just function-level properties.

## Examples

```python
"""Property-based tests written against a minimal harness.

The strategies generate inputs; the properties are invariants that
must hold for every generated input; failing cases shrink to a
minimal reproducer.
"""

import random
import string


# -- Strategies: generators for the input domain.
def BoundedIntegers(minimum: int, maximum: int, count: int, rng: random.Random) -> list:
    # Uniform integers including the boundary values.
    values = [minimum, maximum]
    values.extend(rng.randint(minimum, maximum) for _ in range(count - 2))
    return values


def UnicodeStrings(count: int, rng: random.Random) -> list:
    # Strings that include the nasty cases: empty, whitespace, combining marks.
    nasty = ["", " ", "\u200b", "\u00e9\u0301", "\U0001f600", "a" * 1000]
    generated = ["".join(rng.choice(string.printable) for _ in range(rng.randint(0, 20)))
                 for _ in range(count - len(nasty))]
    return nasty + generated


# -- The system under test, with properties to verify.
def SerializeDeserializeRoundTrip(value: dict) -> bool:
    # Invariant: parse(serialize(x)) == x for representable values.
    import json
    encoded = json.dumps(value, sort_keys=True)
    return json.loads(encoded) == value


def SortedOutputIsOrdered(data: list) -> bool:
    # Invariant: the output of a correct sort is non-decreasing.
    result = sorted(data)
    return all(result[i] <= result[i + 1] for i in range(len(result) - 1))


def IdempotentNormalize(text: str) -> bool:
    # Invariant: normalize(normalize(x)) == normalize(x).
    def Normalize(value: str) -> str:
        return " ".join(value.lower().split())
    once = Normalize(text)
    return Normalize(once) == once


# -- Shrinking: reduce a failing case to its minimal form.
def ShrinkIntList(failing: list, predicate) -> list:
    # Remove elements while the failure persists; keep the reproducer minimal.
    candidate = list(failing)
    index = 0
    while (index < len(candidate)):
        trial = candidate[:index] + candidate[index + 1:]
        if (predicate(trial)):
            candidate = trial          # still fails: the element was unneeded
        else:
            index += 1                 # element matters: keep it
    return candidate
```
