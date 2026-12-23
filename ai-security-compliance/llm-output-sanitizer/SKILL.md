---
name: llm-output-sanitizer
description: "Implement regex and NLP-based output filters that scrub PII, secrets, injected instructions, and unsafe content from LLM responses before they reach users or downstream tools. Use this skill when asked to build an output guardrail, redact PII from generated text, strip hidden instructions from agent replies, or enforce content policy on model output."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [output-filtering, pii-redaction, guardrails, content-policy, secrets]
related: [ai-output-judgement/pii-leak-detector, ai-security-compliance/rag-context-poisoning-guard, llmops-production/llm-deployment-guardrail]
prerequisites: []
outputs: [python, yaml]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Output Sanitizer

## When To Use

- Model output flows to users, logs, or tools and must not carry PII or secrets.
- A compliance policy requires redaction of names, emails, card numbers, and IDs in generated text.
- An agent's replies may embed injected instructions read from documents and must be neutralized.
- Downstream systems parse model output as commands; unsafe content must never reach them.
- A guardrail is needed between the model and the response channel with measurable precision.

## Workflow

1. Enumerate the sensitive categories for this deployment: PII classes, credentials, internal URLs, policy content.
2. Write a detector per category: high-precision regex for structured data (emails, cards, keys), NER for names and addresses.
3. Define the action per category: redact, replace with a token, block the response, or flag for review.
4. Add instruction-stripping: remove content that reads as directives to systems (tool-call syntax, system-prompt patterns) from user-facing output.
5. Preserve utility: redaction must keep the sentence readable ("[EMAIL]" rather than deleting the sentence).
6. Build a labeled eval set of outputs with known sensitive spans; measure precision and recall of every detector.
7. Tune until precision is at or above 99 percent on the eval set; recall targets come from policy.
8. Place the sanitizer after the model and before any tool execution or persistence; sanitize logs too.
9. Add telemetry: category counts and latency budget per response.
10. Re-run the eval set on every rule change; rules are versioned like code.

## Inputs

- The content policy defining sensitive categories and required actions.
- Sample traffic representative of production prompts and outputs.
- The downstream contract: who or what consumes the response (human, UI, tool, database).
- Latency budget for the filtering stage.

## Outputs

- A sanitizer module with per-category detectors and actions.
- A versioned rule/config file (YAML) mapping categories to actions.
- An eval harness measuring precision/recall per category on the labeled set.
- Telemetry hooks reporting redaction counts and latency.

## Key Rules

- Structured detectors (regex) run before NER; cheap and precise first, expensive and fuzzy second.
- Redact, never delete spans mid-sentence; output must stay grammatical and useful.
- Sanitization applies to logs and telemetry, not only the visible response.
- Instruction-stripping removes payloads aimed at downstream parsers, and is tested with the injection corpus.
- Every rule change re-runs the labeled eval; a rule without a passing eval does not ship.
- Block actions route to a safe fallback response, never to an error leak.
- Detectors never make network calls in the hot path.
- The sanitizer fails closed: on internal error, the response is held, not passed through.

## Examples

```python
"""A layered output sanitizer: structured regex first, then redaction.

Detectors return spans with the category and the action; ApplySanitizer
returns text safe for the response channel plus a telemetry record.
"""

import re
from dataclasses import dataclass


@dataclass
class Rule:
    Category: str
    Pattern: re.Pattern
    Action: str          # "redact" or "block"
    Replacement: str = "[REDACTED]"


DEFAULT_RULES = [
    Rule("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "redact", "[EMAIL]"),
    Rule("api-key", re.compile(r"\b(sk|pk|rk)-[A-Za-z0-9]{16,}\b"), "block", "[KEY]"),
    Rule("card", re.compile(r"\b(?:\d[ -]?){13,16}\b"), "redact", "[CARD]"),
]


def ApplySanitizer(text: str, rules=None) -> tuple:
    rules = rules or DEFAULT_RULES
    telemetry = {"redactions": {}, "blocked": False}
    for rule in rules:
        matches = list(rule.Pattern.finditer(text))
        if (not matches):
            continue
        telemetry["redactions"][rule.Category] = len(matches)
        if (rule.Action == "block" and any(m.group(0) for m in matches)):
            telemetry["blocked"] = True
            return "[Response withheld: sensitive content detected.]", telemetry
        text = rule.Pattern.sub(rule.Replacement, text)
    return text, telemetry
```
