---
name: ai-bias-fairness-auditor
description: "Run demographic parity, equalized odds, and disparate-impact checks on model predictions and produce a defensible fairness audit. Use this skill when asked to audit a model for bias, compute fairness metrics across protected groups, set fairness thresholds for release, or document mitigation choices for a compliance filing."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [fairness, bias-audit, demographic-parity, equalized-odds, responsible-ai]
related: [ethics-compliance/algorithmic-audit-reporter, ai-output-judgement/evaluation-harness-builder, ai-security-compliance/ai-compliance-mapper]
prerequisites: []
outputs: [python, markdown, json]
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

# AI Bias and Fairness Auditor

## When To Use

- A model makes decisions about people (hiring, lending, moderation, healthcare) and needs a fairness audit.
- A regulator or client requests documented fairness metrics before deployment.
- A mitigation (reweighting, threshold adjustment) needs before/after evidence.
- Fairness thresholds must be defined and enforced as release gates.
- An internal review asks which groups a model under-serves.

## Workflow

1. Identify the protected attributes and proxy risks for the deployment jurisdiction.
2. Pin the favorable-outcome definition: what counts as a positive prediction for the affected person.
3. Split evaluation data by group and compute base rates; base-rate differences frame every later metric.
4. Compute selection-rate metrics: demographic parity difference and disparate impact ratio (four-fifths rule).
5. Compute error-based metrics: equalized-odds difference and equal-opportunity difference per group.
6. Report calibration: reliability per group when scores (not labels) drive decisions.
7. Compare every metric against the agreed thresholds; record pass, warn, or fail per metric.
8. If mitigation is applied, recompute all metrics on the mitigated model — never mix pre/post rows in one table.
9. Document limitations: data coverage per group, proxies used, and metrics not computed.
10. Publish the audit with the exact data snapshot hash and code commit for reproducibility.

## Inputs

- Model predictions or scores on an evaluation set with protected-attribute labels.
- Ground-truth outcomes for error-based metrics.
- The favorable-outcome definition per class.
- Fairness thresholds and the jurisdiction's regulatory context.

## Outputs

- A fairness audit report: per-group metric tables with pass/warn/fail verdicts.
- A reproducible script computing all metrics from a data snapshot.
- Mitigation before/after comparisons when applicable.
- A limitations section covering coverage, proxies, and unconputed metrics.

## Key Rules

- Every metric is reported with its group sample size; a parity number on 12 samples is noise.
- Demographic parity and equalized odds can conflict — report both and state the chosen trade-off, never silently pick one.
- The four-fifths rule is a legal screen in some jurisdictions, not a statistical theorem; label it as such.
- Missing protected-attribute data is itself a finding with its own remediation.
- Mitigated-model metrics are computed on the same snapshot as the baseline.
- Thresholds are agreed before running the audit, not tuned after seeing results.
- Proxy attributes (postcode as race proxy) are flagged wherever they enter features.
- The audit never attributes intent; it reports measured disparities and their likely mechanisms.

## Examples

```python
"""Core fairness metrics: parity, disparate impact, equalized odds.

All functions take per-group confusion-matrix primitives so the audit
works for any classifier that emits binary decisions.
"""

def DemographicParityDifference(groups: dict) -> float:
    # groups: {group: {"selected": int, "total": int}}
    # Max gap in selection rates across groups.
    rates = {g: v["selected"] / max(v["total"], 1) for g, v in groups.items()}
    return max(rates.values()) - min(rates.values())


def DisparateImpactRatio(groups: dict) -> float:
    # Selection rate of the least-favored group over the most-favored.
    rates = {g: v["selected"] / max(v["total"], 1) for g, v in groups.items()}
    ordered = sorted(rates.values())
    return ordered[0] / ordered[-1] if (ordered[-1] > 0) else 1.0


def EqualizedOddsDifference(groups: dict) -> float:
    # groups: {group: {"tpr": float, "fpr": float}}
    # Max gap of TPR and FPR across groups.
    tprs = [v["tpr"] for v in groups.values()]
    fprs = [v["fpr"] for v in groups.values()]
    return max(max(tprs) - min(tprs), max(fprs) - min(fprs))


def Verdict(disparateImpact: float, parityDiff: float, thresholds: dict) -> str:
    # Apply the agreed release thresholds to the computed metrics.
    if (disparateImpact < thresholds.get("min_impact_ratio", 0.8)):
        return "fail"
    if (parityDiff > thresholds.get("max_parity_diff", 0.1)):
        return "warn"
    return "pass"
```

## References

- NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework
