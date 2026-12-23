---
name: model-watermark-verifier
description: "Detect and verify statistical watermarks in generated text or images, and evaluate watermark robustness against paraphrase and cropping. Use this skill when asked to check whether text was produced by a watermarked model, verify a watermark claim, test watermark survival under edits, or design a watermark detection pipeline for AI-content moderation."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [watermarking, ai-content-detection, provenance, text-statistics, attribution]
related: [ai-text/ai-text-detector, ai-text/ai-watermark-detector, ai-security-compliance/deepfake-media-analyzer]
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

# Model Watermark Verifier

## When To Use

- A moderation pipeline must attribute content to a watermarked generator.
- A watermark scheme's robustness against paraphrase, translation, or image edits needs testing.
- A legal or academic claim requires verifying a watermark detection at stated confidence.
- A provider wants to measure false-positive rates of its watermark detector at scale.
- An evaluation of watermarking schemes must compare detection power under attack.

## Workflow

1. Identify the watermark family under test: token-distribution bias (green/red lists), grammar perturbations, or image-domain signals.
2. Obtain the detector specification: key or seed requirements, threshold, and claimed false-positive rate.
3. Assemble three corpora: watermarked generations, unwatermarked human text, and unwatermarked model text.
4. Run detection on all three; compute the ROC and the operating threshold for the target false-positive rate.
5. Apply attacks: paraphrase, translation, cropping, compression, truncation; re-measure detection power after each.
6. Report detection power versus attack strength curves, not single points.
7. Test hybrid content: watermarked passages spliced into human text.
8. State statistical confidence for every reported number with the sample size behind it.
9. Write the verification report: scheme, setup, curves, and the verdict on robustness claims.
10. For deployment, recommend the threshold that meets the moderation policy's error budget.

## Inputs

- The watermark scheme description and detector implementation or API.
- Watermarked and unwatermarked sample corpora.
- The attack set to evaluate (paraphrase, crop, compression, splice).
- The target false-positive rate for deployment thresholds.

## Outputs

- A verification report with ROC curves and post-attack detection power.
- Recommended operating thresholds for the stated error budget.
- Statistical confidence intervals for every headline number.
- A reproducible harness (corpora, attacks, detector calls).

## Key Rules

- Detection claims are meaningless without the false-positive rate at the chosen threshold; report them together.
- Watermarked and unwatermarked corpora must be comparable in topic and length, or the ROC is biased.
- Attacks are applied with realistic strength ranges; extreme attacks are labeled as such.
- A watermark that dies under light paraphrase is reported as weak, even if clean detection is perfect.
- Never claim attribution certainty the scheme cannot support: watermarks identify schemes, not individual users, unless designed otherwise.
- Every curve carries its sample size; thin-sample regions are marked.
- The detector's key material, if any, is handled per the scheme's security model.
- Hybrid/splice tests are mandatory: real-world content is mixed.

## Examples

```python
"""Detection-power evaluation for a green/red-list text watermark.

The detector scores green-token frequency under the scheme's key; the
harness computes detection power before and after paraphrase attacks at
a fixed false-positive operating point.
"""

def DetectionScore(tokens: list, greenSet: set) -> float:
    # Fraction of tokens landing in the green list; higher = watermarked.
    if (not tokens):
        return 0.0
    hits = sum(1 for token in tokens if (token in greenSet))
    return hits / len(tokens)


def OperatingThreshold(scores: list, targetFpr: float) -> float:
    # The score threshold whose exceedance rate matches the target FPR.
    ordered = sorted(scores, reverse=True)
    index = max(1, int(len(ordered) * targetFpr))
    return ordered[index - 1]


def DetectionPower(watermarkedScores: list, threshold: float) -> float:
    # Fraction of watermarked samples correctly flagged at the threshold.
    hits = sum(1 for score in watermarkedScores if (score >= threshold))
    return hits / max(len(watermarkedScores), 1)


def RobustnessCurve(scoredPairs: list, thresholdsByAttack: dict) -> list:
    # scoredPairs: [{"attack": str, "scores": [...]}]
    curve = []
    for entry in scoredPairs:
        threshold = thresholdsByAttack[entry["attack"]]
        curve.append({
            "attack": entry["attack"],
            "power": DetectionPower(entry["scores"], threshold),
        })
    return curve
```
