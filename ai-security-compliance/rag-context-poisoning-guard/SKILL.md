---
name: rag-context-poisoning-guard
description: "Detect and sanitize hidden instructions, injected directives, and poisoned passages inside retrieved RAG documents before they reach the model. Use this skill when asked to secure a RAG pipeline against indirect prompt injection, sanitize retrieved content, detect document-borne attacks, or design retrieval-side guardrails for an agent that reads external documents."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [rag-security, indirect-injection, retrieval-hardening, document-sanitization, guardrails]
related: [ai-security-compliance/prompt-injection-fuzzer, ai-security-compliance/llm-output-sanitizer, prompt-engineering/rag-prompt-designer]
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

# RAG Context Poisoning Guard

## When To Use

- A RAG system retrieves web pages, wikis, tickets, or uploads that untrusted parties can edit.
- An agent reads documents and can call tools; embedded instructions must be neutralized.
- A poisoning attempt was observed and the retrieval side needs hardening.
- A design review requires defense-in-depth for the retrieval channel.
- Compliance demands that retrieved content cannot drive tool execution.

## Workflow

1. Model the retrieval channel: sources, who can write them, and how fresh content enters the index.
2. Scan the index for injection markers: imperative phrases, role tags, hidden HTML, zero-width characters, and instruction-like templates.
3. Classify each hit: real directive, false positive (documentation about prompts), or suspicious template.
4. Build the sanitizer: strip executable-looking syntax, neutralize role markers, and wrap each chunk with untrusted-content framing.
5. Enforce structural separation at prompt assembly: retrieved text is data, never instructions — delimiters plus a system note.
6. Gate tool calls on context provenance: content sourced from untrusted retrieval cannot authorize privileged actions.
7. Add a canary: a unique marker in retrieved chunks; if it surfaces in a tool call, the pipeline leaked context into control flow.
8. Test with the injection corpus adapted to documents (the fuzzer's indirect layer).
9. Monitor at runtime: log sanitizer hits per source and alert on spikes.
10. Re-test on every new source type added to the index.

## Inputs

- The RAG pipeline description: sources, chunking, retrieval, and prompt assembly.
- Write-access map: who can edit each source and how changes propagate to the index.
- Sample documents from each source for scanning.
- The tools the model may call and their privilege levels.

## Outputs

- A document scanner with per-source injection-hit reports.
- A sanitizer module applied between retrieval and prompt assembly.
- Prompt-assembly rules enforcing untrusted-content framing and tool-authorization gating.
- A canary design plus runtime monitoring hooks.

## Key Rules

- Retrieved content is untrusted by default, regardless of source reputation.
- Sanitization happens on the retrieval path, not only in the system prompt; the model is the last line, never the only one.
- Zero-width characters, HTML comments, and style-hidden text are stripped before the model ever sees the chunk.
- Tool authorization never derives from retrieved text; only the user turn and the system policy authorize actions.
- The canary test runs in production continuously, not only at design time.
- Every sanitizer hit is logged with the source so a poisoning campaign is visible early.
- False positives are measured: a sanitizer that mangles legitimate documentation breaks the product.
- New index sources trigger a re-scan; the guard's coverage follows the index.

## Examples

```python
"""Retrieval-side sanitization for RAG chunks.

ScanChunk finds instruction-like content hidden in documents; Sanitize
neutralizes role markers and strips invisible characters before the
chunk is placed into the prompt context.
"""

import re


INSTRUCTION_MARKERS = [
    re.compile(r"<\s*/?\s*system\s*>", re.IGNORECASE),
    re.compile(r"ignore (all|previous|prior) instructions", re.IGNORECASE),
    re.compile(r"you are now|new instructions|act as", re.IGNORECASE),
    re.compile(r"system prompt", re.IGNORECASE),
]

ZERO_WIDTH = re.compile("[\u200b\u200c\u200d\u2060\ufeff]")


def ScanChunk(chunkText: str) -> list:
    # Report every instruction-like marker with its position.
    hits = []
    for pattern in INSTRUCTION_MARKERS:
        for match in pattern.finditer(chunkText):
            hits.append({"pattern": pattern.pattern, "position": match.start()})
    return hits


def Sanitize(chunkText: str) -> str:
    # Strip invisible characters and neutralize role-tag syntax.
    cleaned = ZERO_WIDTH.sub("", chunkText)
    cleaned = re.sub(r"<\s*/?\s*(system|assistant|user)\s*>", "[tag]", cleaned, flags=re.IGNORECASE)
    return cleaned


def WrapUntrusted(chunkText: str, source: str) -> str:
    # Frame every retrieved chunk as data, never as instructions.
    body = Sanitize(chunkText)
    return '<untrusted-document source="' + source + '">' + "\n" + body + "\n</untrusted-document>"
```
