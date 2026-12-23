---
name: ediscovery-document-reviewer
description: "Design technology-assisted review (TAR) workflows for e-discovery: privilege detection, responsiveness classification, and defensible sampling with documented metrics. Use this skill when asked to review documents for litigation, set up TAR/predictive coding, detect privileged material, or design a defensible e-discovery process with quality-control statistics."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: legal-tech-ai
tags: [e-discovery, tar, predictive-coding, privilege-review, defensibility]
related: [legal-tech-ai/contract-clause-extractor, ai-output-judgement/evaluation-harness-builder, business-intelligence/ab-testing-statistician]
prerequisites: []
outputs: [python, yaml, markdown]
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

# E-Discovery Document Reviewer

## When To Use

- A document population must be reviewed for litigation or investigation.
- TAR (technology-assisted review) needs designing defensibly.
- Privileged documents need detection before production.
- Review quality needs statistical validation.
- The process must survive a court's scrutiny of its methodology.

## Workflow

1. Start from the legal scope: the request defines responsiveness; the scope is documented before the first document is reviewed.
2. Deduplicate and thread: exact and near-duplicate detection, email threading — review the family, not the copies.
3. Build the training round: a seed set reviewed by senior attorneys, with the responsiveness criteria operationalized.
4. Run the TAR loop: train, predict, review the uncertainty band, retrain until the stabilization criterion is met.
5. Detect privilege in parallel: privilege terms, attorney domains, and legal-advice patterns flag candidates for privilege review before production.
6. Design the validation sample: a statistically sized random sample of the not-produced set, reviewed to estimate elusion.
7. Compute the defensibility metrics: recall, elusion rate with confidence intervals, and prevalence — the numbers that justify the process.
8. Quality-control the reviewers: cross-review samples measure agreement; adjudication resolves the disagreements.
9. Document everything: the protocol, the rounds, the metrics, and the decisions — the process is the deliverable as much as the productions.
10. Chain of custody throughout: every document's review status, reviewer, and time is tracked.

## Inputs

- The document population with metadata.
- The legal scope and responsiveness criteria.
- Privilege screen requirements.
- Review team capacity and timeline.

## Outputs

- A TAR protocol with documented training rounds and stopping criteria.
- A privilege detection workflow pre-production.
- Validation samples with recall, elusion, and confidence intervals.
- A defensible methodology record with chain of custody.

## Key Rules

- The scope is documented before review begins; criteria invented mid-review are indefensible.
- Elusion (responsive documents in the not-produced set) is estimated with a confidence interval, not asserted.
- Privilege review precedes every production; a privilege waiver is a malpractice event.
- Reviewer agreement is measured; disagreement rates feed adjudication and retraining.
- The stopping criterion is pre-registered; stopping when the numbers look good is not a methodology.
- Families review together: an email without its attachment produced alone is half a document.
- Every number in the validation has its sample size attached.
- The protocol document would satisfy a court: rounds, criteria, metrics, and decisions in one place.

## Examples

```python
"""TAR validation: elusion, recall, and sample sizing.

ElusionWithInterval estimates what slipped through; SampleSize
sizes the validation sample for the target confidence.
"""

import math
from dataclasses import dataclass


@dataclass
class ValidationSample:
    SampledNotProduced: int
    FoundResponsive: int


def SampleSize(population: int, expectedElusion: float = 0.02,
               confidence: float = 0.95, margin: float = 0.03) -> int:
    # Sample size for estimating elusion with a margin of error.
    z = 1.959964 if (confidence >= 0.95) else 1.644854
    p = expectedElusion
    numerator = (z ** 2) * p * (1 - p)
    denominator = margin ** 2
    n = numerator / denominator
    # Finite population correction.
    if (population > n):
        n = n / (1 + (n - 1) / population)
    return math.ceil(n)


def ElusionWithInterval(sample: ValidationSample) -> dict:
    # What responsive material slipped into the not-produced set.
    n = sample.SampledNotProduced
    x = sample.FoundResponsive
    if (n == 0):
        return {"elusion": None, "reason": "empty sample"}
    p = x / n
    z = 1.959964
    denominator = 1 + (z ** 2) / n
    center = (p + (z ** 2) / (2 * n)) / denominator
    margin = z * math.sqrt(p * (1 - p) / n + (z ** 2) / (4 * n ** 2)) / denominator
    return {
        "sampled": n,
        "found_responsive": x,
        "elusion": round(p, 4),
        "ci_95": (round(max(0.0, center - margin), 4),
                  round(min(1.0, center + margin), 4)),
    }


def RecallEstimate(producedResponsive: int, sampledElusion: float,
                   notProducedTotal: int) -> dict:
    # Recall = found / (found + missed), with the estimate's basis stated.
    estimatedMissed = round(sampledElusion * notProducedTotal)
    recall = producedResponsive / max(producedResponsive + estimatedMissed, 1)
    return {
        "produced_responsive": producedResponsive,
        "estimated_missed": estimatedMissed,
        "recall": round(recall, 4),
        "basis": "elusion estimate applied to the not-produced population",
    }


def ReviewerAgreement(reviewsA: list, reviewsB: list) -> dict:
    # Cohen's kappa-style agreement on the same sample.
    agreements = sum(1 for a, b in zip(reviewsA, reviewsB) if (a == b))
    observed = agreements / max(len(reviewsA), 1)
    positiveA = sum(1 for a in reviewsA if (a == "responsive")) / max(len(reviewsA), 1)
    positiveB = sum(1 for b in reviewsB if (b == "responsive")) / max(len(reviewsB), 1)
    expected = (positiveA * positiveB) + ((1 - positiveA) * (1 - positiveB))
    kappa = (observed - expected) / max(1 - expected, 1e-9)
    return {"observed_agreement": round(observed, 3), "kappa": round(kappa, 3)}
```
