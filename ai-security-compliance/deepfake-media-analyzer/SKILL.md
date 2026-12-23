---
name: deepfake-media-analyzer
description: "Detect AI-generated or AI-manipulated audio, video, and images using forensic indicators: spectral artifacts, blending boundaries, compression ghosts, and physiological inconsistencies. Use this skill when asked to analyze media for deepfakes, build a detection pipeline for manipulated content, triage a suspected synthetic video, or evaluate deepfake detector performance."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [deepfake-detection, media-forensics, synthetic-media, spectral-analysis, provenance]
related: [ai-security-compliance/model-watermark-verifier, ai-text/ai-text-detector, ai-text/multi-engine-verification]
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

# Deepfake Media Analyzer

## When To Use

- A video, audio clip, or image is suspected to be AI-generated or manipulated.
- A platform needs a deepfake triage pipeline for user-reported media.
- An election, fraud, or reputation incident requires forensic analysis of media evidence.
- A detector must be evaluated for false-positive and false-negative rates before deployment.
- Content provenance (C2PA-style) metadata must be checked as part of the analysis.

## Workflow

1. Record the chain of custody: source, format, hashes, and any re-encoding the file has undergone.
2. Check provenance metadata first: C2PA manifests, capture device signatures, and editing software trails.
3. For images: analyze noise residuals, demosaic patterns, and local generator artifacts (frequency-domain ghosts).
4. For video: examine frame-to-frame blending boundaries, temporal flicker on edges, and interpolation signatures.
5. For audio: inspect spectral holes above the generator's ceiling, phase continuity, and breath/pause statistics.
6. Check physiological consistency in faces and bodies: blink rates, boundary lighting, and reflections.
7. Compare against known generator signatures where models are identifiable from artifacts.
8. Score each indicator with confidence and the method's known false-positive rate.
9. Produce a verdict: authentic, manipulated, synthetic, or inconclusive — inconclusive is a valid outcome.
10. Document limitations: heavy compression and re-encoding destroy many indicators, and the report says so.

## Inputs

- The media file in its original format (not screen-recorded or re-compressed when possible).
- Context: where it appeared, claimed origin, and any provenance metadata.
- Reference material for comparison (known-authentic clips of the same subject) when available.
- The decision context: moderation, legal, or journalistic, each with different evidentiary bars.

## Outputs

- A forensic report: indicators checked, findings, confidence, and verdict.
- Indicator-by-indicator evidence with methodology notes.
- Chain-of-custody and hash record for evidentiary use.
- Limitations statement covering compression damage and indicator coverage.

## Key Rules

- Never state certainty the method cannot support: verdicts carry confidence levels.
- Inconclusive is a valid and common verdict; forced binary calls are malpractice.
- Analyze the original file; a re-encoded copy invalidates compression-sensitive indicators.
- Provenance metadata is checked but never trusted alone — it is trivially stripped or forged.
- Each indicator reports its known false-positive rate from validation sets.
- Chain of custody and hashes are recorded before analysis begins.
- Generator attribution is stated as 'consistent with' a family, never as a specific model claim without evidence.
- The report separates observations (measurements) from interpretation (what they suggest).

## Examples

```python
"""Forensic indicators for synthetic-media triage.

The functions compute lightweight, dependency-free indicators: high
frequency energy ratios for images and audio, and frame-difference
statistics for video. Each returns a score plus the verdict band.
"""

import math


def HighFrequencyEnergyRatio(grayRows: list) -> float:
    # Synthetic images often lack genuine sensor noise: measure the
    # share of energy in the highest-frequency differences.
    if (len(grayRows) < 2):
        return 0.0
    total = 0.0
    highFreq = 0.0
    for row in grayRows:
        for index in range(len(row)):
            total += abs(row[index])
            if (index >= len(row) - 4):
                highFreq += abs(row[index])
    return highFreq / max(total, 1e-9)


def SpectralCeilingHole(spectrum: list, sampleRate: int) -> dict:
    # Generative audio often cuts off below Nyquist; measure the hole.
    nyquist = sampleRate / 2
    activeMax = 0
    for index, magnitude in enumerate(spectrum):
        if (magnitude > 1e-6):
            activeMax = index
    cutoffHz = (activeMax / len(spectrum)) * nyquist if (spectrum) else 0
    return {"nyquist_hz": nyquist, "cutoff_hz": cutoffHz,
            "hole_ratio": 1 - (cutoffHz / nyquist) if (nyquist) else 0}


def FrameDifferenceVariance(diffs: list) -> dict:
    # Interpolated video shows abnormally smooth frame-to-frame deltas.
    if (not diffs):
        return {"variance": 0.0, "verdict": "insufficient-data"}
    mean = sum(diffs) / len(diffs)
    variance = sum((d - mean) ** 2 for d in diffs) / len(diffs)
    verdict = "suspicious-smooth" if (variance < 1.0) else "normal"
    return {"variance": round(variance, 4), "verdict": verdict}
```
