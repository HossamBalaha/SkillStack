---
name: mutation-testing-runner
description: "Introduce artificial bugs to verify the test suite actually detects them: mutant generation, equivalent-mutant handling, and survival analysis. Use this skill when asked to measure test suite effectiveness, run mutation testing, interpret surviving mutants, or decide which tests to add based on mutation scores."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [mutation-testing, test-effectiveness, mutants, survival-analysis, coverage-gaps]
related: [software-testing-qa/test-coverage-analyzer, software-testing-qa/property-based-tester, project-tooling/pytest-scientific-suite]
prerequisites: []
outputs: [python, markdown, json]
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

# Mutation Testing Runner

## When To Use

- 100 percent coverage exists but bugs still ship — coverage is not effectiveness.
- The test suite's real detection power must be measured.
- Surviving mutants need interpretation and triage.
- Test-writing effort must target the weakest-covered logic.
- A quality gate on test strength is being introduced.

## Workflow

1. Select the scope: mutation testing is expensive; start with the highest-risk module.
2. Generate mutants with standard operators: boundary flips (< to <=), boolean negations, arithmetic substitutions, and return-value mutations.
3. Run the test suite per mutant: killed, survived, or timed out.
4. Triage the survivors: missing test (add one), equivalent mutant (document why), or low-value logic (accept with justification).
5. Compute the mutation score: killed / (total - equivalent); set the gate per module risk.
6. Add tests for the real gaps the survivors exposed — one test per surviving mutant where valuable.
7. Mark timeouts distinctly: a mutant causing an infinite loop is killed by the timeout, not by an assertion.
8. Budget runs in CI: mutate changed code only, on pull requests.
9. Track the score trend per module; falling scores mean tests lag behind code.
10. Retire the exercise when the score plateaus; further mutants cost more than their bugs.

## Inputs

- The module under test and its test suite.
- CI time budget for mutation runs.
- Risk classification of modules.
- The mutation tooling available or the budget to build operators.

## Outputs

- A mutation run report: killed, survived, timed out, per operator.
- Survivor triage: missing tests, documented equivalents, accepted risks.
- Mutation scores per module with the gate configuration.
- New tests targeting the real gaps the survivors exposed.

## Key Rules

- Coverage says a line ran; mutation testing says a test would notice it breaking — measure both, trust the latter.
- Survivors are triaged, never ignored: test, equivalent, or accepted-with-reason.
- Equivalent mutants are documented; arguing about them repeatedly is waste.
- Mutation runs in CI on changed code only; full-program mutation is a scheduled job.
- Timeouts count as killed — the suite noticed something wrong — but they are reported separately.
- The gate is per module risk class; one global threshold invites gaming.
- Score trends matter more than absolute values; a falling trend is the real alarm.
- The exercise stops at the plateau — beyond it, mutants cost more than bugs.

## Examples

```python
"""A minimal mutation testing harness.

GenerateMutants applies standard operators to the source; RunMutation
executes the suite against each mutant and classifies the outcome.
"""

import re
from dataclasses import dataclass


OPERATORS = [
    # (pattern, replacement, description)
    (r"\b<\b", "<=", "boundary: < to <="),
    (r"\b>\b", ">=", "boundary: > to >="),
    (r"\b<=\b", "<", "boundary: <= to <"),
    (r"\band\b", "or", "boolean: and to or"),
    (r"\bor\b", "and", "boolean: or to and"),
    (r"\bnot\b", "", "boolean: drop not"),
    (r"\+\s", "- ", "arithmetic: + to -"),
    (r"\breturn\s+(-?\d+)", lambda m: "return " + str(int(m.group(1)) + 1), "return: off-by-one"),
]


@dataclass
class Mutant:
    MutantId: str
    Line: int
    Description: str
    Source: str


def GenerateMutants(source: str) -> list:
    # Apply each operator per line, one mutation per mutant.
    mutants = []
    lines = source.splitlines()
    for lineIndex, line in enumerate(lines, 1):
        for pattern, replacement, description in OPERATORS:
            if (not re.search(pattern, line)):
                continue
            mutated = re.sub(pattern, replacement if (isinstance(replacement, str)) else replacement, line, count=1)
            if (mutated != line):
                mutatedSource = "\n".join(lines[:lineIndex - 1] + [mutated] + lines[lineIndex:])
                mutants.append(Mutant(f"m{len(mutants) + 1}", lineIndex, description, mutatedSource))
    return mutants


def RunMutation(mutant: Mutant, testRunner) -> str:
    # Outcome classification: killed, survived, or timeout.
    outcome = testRunner(mutant.Source)
    if (outcome == "tests_failed"):
        return "killed"
    if (outcome == "timeout"):
        return "killed_by_timeout"
    return "survived"


def MutationScore(results: list, equivalents: set = set()) -> dict:
    # Score excludes documented equivalent mutants.
    scored = [r for r in results if (r["mutant"] not in equivalents)]
    killed = sum(1 for r in scored if (r["outcome"].startswith("killed")))
    return {
        "total": len(scored),
        "killed": killed,
        "survived": len(scored) - killed,
        "score": round(killed / max(len(scored), 1), 3),
    }


def TriageSurvivors(survivors: list) -> dict:
    # Every survivor gets a disposition with a reason.
    buckets = {"add_test": [], "equivalent": [], "accepted": []}
    for survivor in survivors:
        bucket = survivor.get("disposition", "add_test")
        buckets[bucket].append(survivor["mutant"])
    return buckets
```
