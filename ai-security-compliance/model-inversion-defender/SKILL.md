---
name: model-inversion-defender
description: "Apply differential privacy, output perturbation, and aggregation defenses that prevent reconstruction of training data from model outputs. Use this skill when asked to protect a model against inversion attacks, configure differential privacy training, add noise to aggregate outputs, or assess reconstruction risk for a deployed model."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [model-inversion, differential-privacy, reconstruction-risk, output-perturbation, privacy]
related: [ai-security-compliance/model-extraction-auditor, data-engineering/data-anonymizer, ethics-compliance/gdpr-data-protection-assessor]
prerequisites: []
outputs: [python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Model Inversion Defender

## When To Use

- A model trains on sensitive records (health, financial, behavioral) and inversion is a concern.
- Differential privacy training must be configured with a defensible epsilon budget.
- Aggregate outputs (statistics, embeddings, recommendations) must resist reconstruction.
- A privacy review requires evidence that training records cannot be extracted.
- A regulator asks what protects memorized training data in a deployed model.

## Workflow

1. Quantify memorization risk: run extraction attempts on known training records and measure what leaks.
2. Choose the defense layer: DP-SGD at training, output perturbation at serving, or aggregation-only release.
3. Set the privacy budget: epsilon and delta per release, justified by the sensitivity of the records.
4. For DP-SGD: bound per-example gradients (clipping) before adding calibrated noise; tune the clipping norm.
5. For serving: round or noise confidence outputs; suppress rare high-confidence responses that indicate memorization.
6. For aggregates: enforce minimum cohort sizes and add Laplace or Gaussian noise scaled to sensitivity.
7. Measure the utility cost: accuracy or quality delta versus the non-private baseline at the chosen epsilon.
8. Re-run the extraction attempts against the defended model; report the residual leakage.
9. Document the privacy accounting: total epsilon across releases, mechanism, and composition method.
10. Re-assess whenever the model retrains or the release pattern grows; budgets compose.

## Inputs

- The model, its training set sensitivity classification, and deployment pattern.
- The accepted privacy risk expressed as an epsilon/delta budget or a reconstruction tolerance.
- Utility requirements: the accuracy floor the product can tolerate.
- Known-member and non-member probe records for leakage measurement.

## Outputs

- A defense configuration (DP training settings or serving-side perturbation rules).
- A privacy-accounting record: mechanism, epsilon, delta, composition.
- Utility cost measurements versus the non-private baseline.
- Before/after extraction-attempt results demonstrating residual leakage.

## Key Rules

- Epsilon without delta is incomplete; report the pair and the mechanism.
- Privacy budgets compose across releases; the accounting tracks cumulative spend.
- Clipping happens per example before aggregation, never after; otherwise the guarantee is void.
- Utility cost is reported next to every epsilon: a private model too degraded to use protects nothing.
- Rare high-confidence outputs are treated as memorization signals and suppressed or noised.
- Aggregate releases enforce minimum cohort sizes; small cohorts are merged or dropped.
- The defense is re-validated after retraining, not inherited from the previous assessment.
- Extraction attempts used for validation are preserved as regression tests for the defense.

## Examples

```python
"""Serving-side defenses against reconstruction from model outputs.

RoundConfidences blunts inversion probes; MinimumCohort enforces group
size on aggregate releases; GaussianNoise scales to the query's
sensitivity under the stated epsilon.
"""

import math
import random


def RoundConfidences(probabilities: list, decimals: int = 2) -> list:
    # Coarse-grained confidences remove the low-order bits inversion needs.
    return [round(p, decimals) for p in probabilities]


def MinimumCohort(groups: dict, minimum: int = 25) -> dict:
    # Merge or drop cohorts smaller than the floor.
    released = {}
    overflow = 0
    for key, count in sorted(groups.items()):
        if (count >= minimum):
            released[key] = count
        else:
            overflow += count
    if (overflow):
        released["other"] = released.get("other", 0) + overflow
    return released


def GaussianNoise(sensitivity: float, epsilon: float, delta: float) -> float:
    # Calibrated noise for a numeric release under (epsilon, delta).
    sigma = (sensitivity * math.sqrt(2 * math.log(1.25 / delta))) / max(epsilon, 1e-9)
    return random.gauss(0.0, sigma)


def SuppressRareHighConfidence(probabilities: list, threshold: float = 0.98) -> list:
    # Memorization signal: cap rare spikes to the threshold.
    return [min(p, threshold) for p in probabilities]
```
