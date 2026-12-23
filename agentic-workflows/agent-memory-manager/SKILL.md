---
name: agent-memory-manager
description: "Implement short-term working memory and long-term persistent memory for agents: context windows, episodic stores, and retrieval-backed recall. Use this skill when asked to give an agent memory, design what it remembers between sessions, manage context window contents, or build episodic recall with forgetting."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [agent-memory, context-window, episodic-memory, recall, persistence]
related: [agentic-workflows/agent-session-manager, agentic-workflows/agent-knowledge-retriever, prompt-engineering/context-window-optimizer]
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

# Agent Memory Manager

## When To Use

- An agent forgets everything between sessions and must re-learn the user.
- Context windows overflow because everything gets stuffed into them.
- Long-term memory needs structure: what to store, what to forget, and how to recall.
- An agent repeats mistakes it should remember from past tasks.
- Memory must respect privacy: some things should not persist.

## Workflow

1. Separate the memory tiers: working memory (current context), episodic memory (past interactions), and semantic memory ( distilled facts and preferences).
2. Define the working-memory policy: what enters the context window and what gets summarized out.
3. Design the write path: after each turn, extract durable facts, decisions, and preferences worth keeping.
4. Design the read path: before each turn, retrieve the relevant memories by query, not by recency alone.
5. Add forgetting: decay scores, explicit user deletion, and retention limits per memory class.
6. Structure memories with metadata: user, session, topic, confidence, and last-accessed.
7. Resolve conflicts: newer observations supersede older ones; contradictions are flagged, not silently overwritten.
8. Enforce privacy rules: secrets and sensitive classes never persist; deletion propagates everywhere.
9. Instrument recall quality: was the retrieved memory actually used and helpful.
10. Test memory end to end: a fact learned in session one must change behavior in session two.

## Inputs

- The agent's task domain and what memory would actually change its behavior.
- Session structure and interaction volumes.
- Privacy and retention requirements.
- Storage options available for persistence.

## Outputs

- A tiered memory design with write, read, and forget policies.
- A memory store schema with metadata and conflict handling.
- Privacy enforcement rules for sensitive content.
- An end-to-end recall test suite.

## Key Rules

- Memory earns its keep: every stored class of memory must change agent behavior or it is deleted.
- Retrieval is by relevance to the current query, never by recency alone.
- Secrets and credentials never enter long-term memory.
- User deletion requests propagate: memory, indexes, and backups all honor them.
- Contradictions are surfaced, not silently overwritten — the agent may be wrong about why.
- Working memory is curated: summaries replace verbatim history as the window fills.
- Every memory carries provenance: which session and turn produced it.
- Forgetting is a feature: decay and retention limits are configured, not discovered.

## Examples

```python
"""Tiered agent memory with decay-based forgetting.

Memories carry metadata and decay; recall scores by relevance plus
recency; StoreTurn extracts durable facts for the write path.
"""

import math
import time
from dataclasses import dataclass


@dataclass
class Memory:
    MemoryId: str
    UserId: str
    Topic: str
    Content: str
    Confidence: float
    CreatedAt: float
    LastAccessedAt: float
    Sensitivity: str = "normal"   # "normal" or "sensitive"


def DecayScore(memory: Memory, now: float, halfLifeDays: float = 30.0) -> float:
    # Exponential decay by time since last access.
    elapsedDays = (now - memory.LastAccessedAt) / 86400.0
    return math.pow(0.5, elapsedDays / halfLifeDays)


def RecallScore(memory: Memory, queryRelevance: float, now: float) -> float:
    # Relevance dominates; decay breaks ties and retires stale entries.
    return 0.8 * queryRelevance + 0.2 * DecayScore(memory, now)


def Retrieve(memories: list, query: str, userId: str, topK: int = 5) -> list:
    # Top-k recall for the user, ranked by relevance plus decay.
    now = time.time()
    candidates = [m for m in memories if (m.UserId == userId and m.Sensitivity != "sensitive")]
    scored = []
    for memory in candidates:
        queryTerms = set(query.lower().split())
        contentTerms = set(memory.Content.lower().split())
        overlap = len(queryTerms & contentTerms) / max(len(queryTerms), 1)
        scored.append((RecallScore(memory, overlap, now), memory))
    scored.sort(key=lambda pair: -pair[0])
    for _, memory in scored[:topK]:
        memory.LastAccessedAt = now
    return [memory for _, memory in scored[:topK]]


def ShouldForget(memory: Memory, now: float, floor: float = 0.05) -> bool:
    # Entries decayed below the floor are forgotten.
    return DecayScore(memory, now) < floor
```
