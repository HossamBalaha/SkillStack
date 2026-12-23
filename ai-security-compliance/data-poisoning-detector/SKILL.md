---
name: data-poisoning-detector
description: "Identify anomalous, backdoored, or manipulated samples in training datasets before they corrupt a model. Use this skill when asked to audit a training corpus for poisoning, detect trigger-pattern backdoors, quantify label manipulation, or build dataset provenance checks that survive a poisoning post-mortem."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [data-poisoning, backdoor-detection, dataset-audit, training-integrity, anomaly]
related: [data-engineering/data-quality-validator, ai-security-compliance/ai-supply-chain-scanner, ml-engineering/reproducible-experiment-runner]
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

# Data Poisoning Detector

## When To Use

- A training corpus came from scraped web data, user uploads, or a third-party vendor and needs a poisoning audit.
- A model shows suspicious behavior on specific trigger inputs and the dataset is the suspect.
- Label integrity must be verified after a crowdsourced annotation round.
- A compliance review requires evidence that dataset tampering would be detected.
- A fine-tuning set mixes multiple sources and needs per-source risk scoring.

## Workflow

1. Profile the dataset: source provenance, collection dates, labelers, and any post-collection edits.
2. Compute per-source distribution statistics (class balance, text length, token frequency, image statistics) and flag sources that drift from the global profile.
3. Run duplicate and near-duplicate detection; exact dupes across train/test are integrity failures.
4. Hunt trigger patterns: rare n-grams or visual patches that correlate suspiciously with one label.
5. Run influence estimation on a held-out suspicious set: which training samples most drive the model's odd behavior.
6. Check label consistency with a second annotator or a strong model on a stratified sample; disagreement above 8 percent is a red flag.
7. Score every flagged sample with a verdict: benign, suspect, or poisoned, plus the evidence chain.
8. Quarantine suspect samples and retrain or re-evaluate to confirm the behavior change.
9. Write the audit report with per-source risk, the trigger analysis, and the quarantine list.
10. Add the winning detectors to the data pipeline so the next ingestion runs them automatically.

## Inputs

- The training dataset with per-sample source metadata (origin, date, annotator).
- Optional: the trained model and a set of suspicious trigger inputs.
- Label schema and class definitions.
- Provenance records: who could have edited what, and when.

## Outputs

- A per-sample audit table with verdicts (benign/suspect/poisoned) and evidence.
- Per-source risk scores and distribution-drift findings.
- A trigger analysis describing any backdoor pattern found.
- A quarantine list plus the detector config to wire into future ingestion.

## Key Rules

- Never modify the original dataset during the audit; work on hashes and quarantined copies.
- Every 'poisoned' verdict cites the exact statistic or pattern that fired, not a hunch.
- Near-duplicate analysis is mandatory: poisoning campaigns almost always reuse templates.
- Class-balance anomalies are checked per source, not just globally; a small source can hide in the global mix.
- Retraining to confirm a backdoor happens on a copy, with the original checkpoint preserved.
- Report the audit's blind spots: detectors that were not run and attack types they would miss.
- Provenance gaps (unknown origin, missing dates) are findings, not footnotes.
- The final report separates evidence (what was measured) from attribution (who did it).

## Examples

```python
"""Trigger-pattern and label-anomaly detectors for a poisoning audit.

The detectors are statistical and dependency-free: rare-token correlation
with labels, per-source class-balance drift, and near-duplicate clustering.
Each returns evidence rows that feed the audit table.
"""

from collections import Counter, defaultdict


def RareTokenLabelCorrelation(samples: list, minSupport: int = 3) -> list:
    # samples: [{"text": str, "label": str, "source": str}]
    # Flag tokens that appear almost exclusively under one label.
    tokenLabels = defaultdict(Counter)
    for sample in samples:
        for token in set(sample["text"].lower().split()):
            tokenLabels[token][sample["label"]] += 1
    findings = []
    for token, labelCounts in tokenLabels.items():
        total = sum(labelCounts.values())
        if (total < minSupport):
            continue
        dominantLabel, dominantCount = labelCounts.most_common(1)[0]
        purity = dominantCount / total
        if (purity >= 0.95 and total >= minSupport):
            findings.append({
                "token": token,
                "dominant_label": dominantLabel,
                "support": total,
                "purity": round(purity, 3),
            })
    return sorted(findings, key=lambda f: -f["support"])


def PerSourceClassDrift(samples: list, globalBalance: dict) -> list:
    # Flag sources whose class balance diverges sharply from the corpus.
    perSource = defaultdict(Counter)
    for sample in samples:
        perSource[sample["source"]][sample["label"]] += 1
    drift = []
    for source, counts in perSource.items():
        total = sum(counts.values())
        for label, globalShare in globalBalance.items():
            localShare = counts.get(label, 0) / total
            if (abs(localShare - globalShare) > 0.25):
                drift.append({
                    "source": source,
                    "label": label,
                    "local_share": round(localShare, 3),
                    "global_share": round(globalShare, 3),
                })
    return drift
```
