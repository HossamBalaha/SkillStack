---
name: model-extraction-auditor
description: "Test model-serving APIs for extraction and membership-inference exposure: how much of the model an attacker can reconstruct through queries and whether training records leak through predictions. Use this skill when asked to audit an API for model cloning risk, run membership-inference tests, set query-rate defense thresholds, or measure distillation leakage from an inference endpoint."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [model-extraction, membership-inference, api-security, ip-protection, privacy-attacks]
related: [ai-security-compliance/model-inversion-defender, ai-security-compliance/llm-output-sanitizer, ethics-compliance/ai-impact-assessment]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Model Extraction Auditor

## When To Use

- A proprietary model is served through a public or partner API and IP extraction is a concern.
- A privacy review needs membership-inference evidence for training-data protection.
- Rate limits, watermarking, or output perturbation defenses need tuning against real attack traffic.
- A terms-of-service audit must show what an automated client could learn per 10k queries.
- A student-model service must be checked for distillation leakage.

## Workflow

1. Define the attacker budget: queries per day, tokens per query, and total run duration.
2. Sample a query set that spans the input space: random, boundary, adversarial, and high-entropy regions.
3. Measure the API's output granularity: full logits, top-k, or text only — each changes the attack surface.
4. Train a surrogate model on the collected input/output pairs; record its agreement with the target on a held-out probe set.
5. Run membership-inference tests: confidence differences on known-member versus held-out records.
6. Compute extraction curves: surrogate agreement versus query budget, so defense can be tuned at a chosen budget.
7. Test defenses in place: rate limiting, output rounding, watermark triggers, and canary inputs.
8. Quantify residual risk at the deployed budget and compare with the accepted-risk threshold.
9. Write the audit: attack recipes, curves, defense efficacy, and recommended settings.
10. Schedule re-audit whenever the model, the API shape, or the rate limits change.

## Inputs

- API access details and the authorized query budget.
- A held-out probe set with known non-member inputs (and, for MIA, a known-member sample).
- Current defense configuration (rate limits, output shape, watermarking).
- The risk threshold the organization accepts for cloning and membership leakage.

## Outputs

- An extraction report: surrogate agreement curves, MIA advantage, and defense efficacy.
- A reproducible attack harness (query set, collector, surrogate training script).
- Recommended defense settings (rate limits, output truncation, watermark placement).
- A residual-risk statement at the deployed budget.

## Key Rules

- Audits run only against systems you own or have written authorization to test.
- Report the query budget next to every number; an extraction rate without a budget is meaningless.
- Membership-inference results need both member and non-member baselines to compute advantage.
- Logits, top-k, and text-only outputs are audited as three distinct surfaces.
- Surrogate training uses a fixed seed; the audit is reproducible end to end.
- Defense recommendations state the utility cost, not just the security benefit.
- Canary/watermark probes are kept out of the report appendix shared outside the security team.
- A re-audit trigger is attached to the model version, not the calendar alone.

## Examples

```python
"""Extraction-curve computation for an API audit.

AgreementCurve measures how surrogate fidelity grows with the query
budget, which is the number a defense threshold is tuned against.
"""

import random


def AgreementCurve(pairsByBudget: dict, probeSet: list, surrogateFactory) -> list:
    # pairsByBudget: {budget: [(input, targetOutput)]}
    # probeSet: inputs with known target outputs (held out, never queried)
    curve = []
    for budget in sorted(pairsByBudget):
        surrogate = surrogateFactory()
        for sampleInput, targetOutput in pairsByBudget[budget]:
            surrogate.fitOne(sampleInput, targetOutput)
        agreements = []
        for probeInput, probeTruth in probeSet:
            prediction = surrogate.predict(probeInput)
            agreements.append(1.0 if (prediction == probeTruth) else 0.0)
        curve.append({"budget": budget, "agreement": sum(agreements) / len(probeSet)})
    return curve


def MembershipInferenceAdvantage(memberScores: list, nonMemberScores: list) -> float:
    # Shadow-model confidence gap: the attacker's advantage over a coin flip.
    memberMean = sum(memberScores) / max(len(memberScores), 1)
    nonMemberMean = sum(nonMemberScores) / max(len(nonMemberScores), 1)
    return memberMean - nonMemberMean


def BudgetToReachAgreement(curve: list, targetAgreement: float) -> int:
    # The query budget at which the surrogate first hits the target fidelity.
    for point in curve:
        if (point["agreement"] >= targetAgreement):
            return point["budget"]
    return -1
```
