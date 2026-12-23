---
name: rag-chunking-optimizer
description: "Test and select text splitting strategies — fixed-size, sentence, semantic, and hierarchical chunking — against retrieval accuracy for a corpus. Use this skill when asked to improve RAG chunking, compare splitting strategies, tune chunk size and overlap, or fix retrieval that misses content split across chunk boundaries."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [rag, chunking, text-splitting, retrieval-accuracy, overlap]
related: [llmops-production/rag-retrieval-evaluator, llmops-production/vector-db-maintenance, prompt-engineering/rag-prompt-designer]
prerequisites: []
outputs: [python, yaml, markdown]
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

# RAG Chunking Optimizer

## When To Use

- Retrieval misses answers that exist in the corpus but straddle chunk boundaries.
- A new corpus type (manuals, transcripts, source code) needs a chunking strategy.
- Chunk size and overlap must be tuned with evidence, not defaults.
- Hierarchical or parent-document retrieval is being considered.
- Chunking changes must be validated without regressing existing queries.

## Workflow

1. Characterize the corpus: document types, average section lengths, structural markers (headings, clauses, speakers).
2. Build the evaluation set: questions whose gold chunks are known, including boundary-straddling cases.
3. Implement the candidate strategies: fixed-size with overlap, sentence-window, recursive structure-aware, and hierarchical.
4. Index once per strategy with identical embedding settings; only the splitting varies.
5. Measure retrieval hit rates at k=1, 5, 10 plus the answer-level eval on the full pipeline.
6. Inspect failures per strategy: boundary losses, truncation mid-sentence, orphaned context.
7. Tune the winner's parameters (size, overlap, window) on a grid; report the curve, not the point.
8. Add structure-aware rules for special documents: code by definition, transcripts by speaker turn, contracts by clause.
9. Freeze the config and record it with the eval results; chunking is now versioned.
10. Re-run the eval whenever the corpus mix changes materially.

## Inputs

- A representative corpus sample including the hardest document types.
- An evaluation set of questions with known-answer chunks.
- The embedding model and retrieval configuration (fixed during the comparison).
- Latency and storage constraints, if any.

## Outputs

- A chunking strategy comparison with hit rates and failure analysis per strategy.
- The tuned configuration (strategy, size, overlap, structural rules).
- A versioned chunking config file wired into the pipeline.
- Boundary-case regression tests for future changes.

## Key Rules

- Only the chunking varies between candidates; embeddings, retrieval, and prompts stay fixed.
- Boundary-straddling questions are mandatory eval cases; they are where strategies differ most.
- Sentence integrity is preserved unless fixed-size demonstrably wins on the eval.
- Overlap is tuned, not defaulted; 10 percent is a starting point, not a conclusion.
- Structural documents get structural splitting — code and transcripts are never size-chopped.
- Hit-rate wins are confirmed at the answer level before shipping.
- The chosen config is recorded with its eval evidence and version.
- Corpus drift reopens the evaluation; a new document type is a new eval case.

## Examples

```python
"""Chunking strategies and their evaluation harness.

SplitRecursive respects structural separators; EvaluateStrategies
measures hit@k against known gold chunks per question.
"""

import re


SEPARATORS = [
    re.compile(r"\n#{1,6} .*\n"),      # markdown headings
    re.compile(r"\n\n"),               # paragraph breaks
    re.compile(r"(?<=[.!?]) \n?"),      # sentence ends
]


def SplitRecursive(text: str, maxSize: int, overlap: int = 0) -> list:
    # Structure-aware splitting: deepest separator first, then size cap.
    if (len(text) <= maxSize):
        return [text]
    for separator in SEPARATORS:
        parts = [p for p in separator.split(text) if (p and p.strip())]
        if (len(parts) > 1):
            chunks = []
            for part in parts:
                chunks.extend(SplitRecursive(part.strip(), maxSize, overlap))
            return chunks
    # No separator matched: hard split with overlap.
    step = max(maxSize - overlap, 1)
    return [text[i:i + maxSize] for i in range(0, len(text), step)]


def HitAtK(retrievedIds: list, goldIds: list, k: int) -> int:
    # 1 when any gold chunk appears in the top-k.
    return 1 if (set(retrievedIds[:k]) & set(goldIds)) else 0


def EvaluateStrategies(questionSets: dict, k: int = 5) -> dict:
    # questionSets: {strategy: [{"retrieved": [...], "gold": [...]}]}
    report = {}
    for strategy, questions in questionSets.items():
        hits = [HitAtK(q["retrieved"], q["gold"], k) for q in questions]
        report[strategy] = {
            "questions": len(questions),
            f"hit_at_{k}": round(sum(hits) / max(len(hits), 1), 3),
        }
    return report
```
