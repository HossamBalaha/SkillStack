---
name: llm-evaluation-harness
description: "Build custom evaluation suites for LLM applications combining LLM-as-a-judge scoring, BLEU and ROUGE overlap, and semantic similarity metrics. Use this skill when asked to evaluate model outputs systematically, build an eval dataset with graded rubrics, set up LLM-as-a-judge pipelines, or track quality across model versions."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [evaluation, llm-as-judge, bleu, rouge, quality-metrics]
related: [ai-output-judgement/evaluation-harness-builder, llmops-production/prompt-versioning-manager, llmops-production/rag-retrieval-evaluator]
prerequisites: []
outputs: [python, yaml, json]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Evaluation Harness

## When To Use

- A model or prompt change needs before/after quality evidence.
- An LLM application needs a regression suite that runs in CI.
- Multiple model versions must be compared on the same tasks.
- Rubric-based grading (helpfulness, correctness, style) needs automating.
- Free-text outputs need both reference-based and reference-free scoring.

## Workflow

1. Define the task dimensions to measure (correctness, completeness, style, safety) with a rubric per dimension.
2. Curate the eval set: golden prompts, reference answers where they exist, and edge cases that have regressed before.
3. Split metrics by type: reference-based (BLEU, ROUGE, exact match), reference-free (judge scores, classifiers), and human spot checks.
4. Write the judge prompt with the rubric, calibrated on 20-30 human-labeled examples; report judge-human agreement.
5. Implement deterministic metrics first (exact match, JSON validity, schema conformance) — cheap and objective.
6. Run each metric per case, not just corpus averages; per-case scores enable slicing later.
7. Slice results by category, prompt length, and language; averages hide category collapses.
8. Version the harness: eval set hash, judge prompt version, and metric versions recorded with every run.
9. Report with confidence intervals via bootstrap; a 1-point delta on 50 cases is noise.
10. Wire the suite into CI with a quality gate on the headline metric.

## Inputs

- The system under test (model endpoint or callable) with a fixed sampling configuration.
- Golden eval set with references and category labels.
- Rubric definitions per scored dimension.
- Historical run results for regression comparison.

## Outputs

- A versioned eval harness (dataset, metrics, judge prompt) runnable in CI.
- Per-case scored results in JSON with slice metadata.
- A comparison report with confidence intervals across versions.
- A quality-gate configuration for CI.

## Key Rules

- The judge is calibrated against human labels before its scores are trusted; agreement is published with the results.
- Corpus averages are never reported without per-case data available for slicing.
- Sampling configuration (temperature, seed where supported) is fixed and recorded; a floating eval measures noise.
- Every run records dataset hash, judge version, and model version — three-way reproducibility.
- Reference-based and reference-free metrics are reported side by side, never merged into one score.
- Small deltas get bootstrap confidence intervals before anyone celebrates.
- The eval set grows with every production incident that passes through it.
- Judge prompts are versioned artifacts, not inline strings in the code.

## Examples

```python
"""Metric implementations for an LLM evaluation harness.

The metrics are deterministic and dependency-free so the harness runs in
CI without optional installs. JudgeScore is the seam where an
LLM-as-a-judge call plugs in.
"""

from collections import Counter


def NormalizedTokens(text: str) -> list:
    # Lowercase, strip punctuation, and split for overlap metrics.
    import re
    return re.findall(r"[a-z0-9']+", text.lower())


def Bleu(referenceTokens: list, candidateTokens: list, maxN: int = 4) -> float:
    # Corpus-free smoothed BLEU on a single pair (brevity-penalized).
    if (not candidateTokens or not referenceTokens):
        return 0.0
    precisions = []
    for n in range(1, maxN + 1):
        refNgrams = Counter(tuple(referenceTokens[i:i + n]) for i in range(len(referenceTokens) - n + 1))
        candNgrams = Counter(tuple(candidateTokens[i:i + n]) for i in range(len(candidateTokens) - n + 1))
        overlap = sum(min(count, refNgrams[ngram]) for ngram, count in candNgrams.items())
        total = max(sum(candNgrams.values()), 1)
        precisions.append(max(overlap, 1e-9) / total)
    brevity = min(1.0, len(candidateTokens) / max(len(referenceTokens), 1))
    product = 1.0
    for precision in precisions:
        product *= precision
    return brevity * (product ** (1 / maxN))


def RougeL(referenceTokens: list, candidateTokens: list) -> float:
    # F-measure of the longest common subsequence.
    rows, cols = len(referenceTokens), len(candidateTokens)
    if (not rows or not cols):
        return 0.0
    table = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if (referenceTokens[i - 1] == candidateTokens[j - 1]):
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    lcs = table[rows][cols]
    precision = lcs / cols
    recall = lcs / rows
    if (precision + recall == 0):
        return 0.0
    return 2 * precision * recall / (precision + recall)


def BootstrapMean(values: list, iterations: int = 1000, seed: int = 7) -> tuple:
    # Mean with a 95 percent interval via resampling.
    import random
    rng = random.Random(seed)
    means = []
    for _ in range(iterations):
        sample = [rng.choice(values) for _ in values]
        means.append(sum(sample) / len(sample))
    means.sort()
    low, high = means[int(0.025 * iterations)], means[int(0.975 * iterations) - 1]
    return (sum(values) / len(values), low, high)
```
