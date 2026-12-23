---
name: llm-observability-setup
description: "Instrument LLM applications with OpenTelemetry tracing, structured logging, and quality metrics so every generation is traceable and measurable. Use this skill when asked to add observability to an LLM app, set up tracing for RAG pipelines, design log schemas for prompts and completions, or build dashboards for LLM quality and cost."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [observability, opentelemetry, tracing, structured-logging, dashboards]
related: [devops/opentelemetry-instrumenter, llmops-production/llm-latency-profiler, llmops-production/llm-hallucination-tracker]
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

# LLM Observability Setup

## When To Use

- An LLM app runs in production with no visibility into what it did or why.
- Debugging requires tracing a request across gateway, retrieval, and model calls.
- Quality and cost dashboards are needed for operations.
- An incident investigation needs full generation traces.
- Compliance requires an audit trail of inputs, outputs, and tool calls.

## Workflow

1. Define the trace model: one trace per request, spans for auth, retrieval, embedding, model call, tools, and post-processing.
2. Standardize span attributes: model, prompt version, token counts, cost, latency, and outcome.
3. Design the log schema for generations: prompt (redacted), completion, safety verdict, and feedback.
4. Implement PII-aware redaction at the telemetry layer — logs are a leak channel.
5. Add quality metrics as first-class signals: judge scores, refusal rates, and guardrail triggers.
6. Wire cost metrics: tokens and dollars by feature and tier, derived from the same spans.
7. Build the dashboards: latency percentiles, quality trends, cost burn, and error budget.
8. Set alerts on SLO burn rate, quality drop, and cost anomalies.
9. Verify sampling: keep 100 percent of errors and slow requests, sample successes.
10. Run a game day: break something and confirm the trace answers 'what happened' in minutes.

## Inputs

- The application architecture and request flow.
- The telemetry backend (or requirements to choose one).
- Data-retention and privacy constraints for logged content.
- The SLOs and quality thresholds to monitor.

## Outputs

- An instrumentation plan with the trace model and span attributes.
- A redaction-aware logging schema for prompts and completions.
- Dashboards for latency, quality, cost, and error budget.
- Alert definitions with owners and response playbooks.

## Key Rules

- Every trace carries request id, prompt version, and model version — the debugging triad.
- Redaction happens before persistence; a log pipeline is not the place to discover PII.
- Quality metrics are computed from the same telemetry as latency, not a separate pipeline.
- Errors and tail-latency requests are never sampled away.
- Cost is derived from token counts in spans, not billed amounts reconciled monthly.
- Dashboards answer 'is it healthy' in under 10 seconds; deep dives go to traces.
- Retention is configured per data class: traces, redacted logs, and audit records differ.
- The trace model is documented; a span attribute without a definition is deleted.

## Examples

```python
"""A generation-trace schema and span-attribute standard.

The recorder builds the audit record for one generation; the attribute
names match the OpenTelemetry semantic conventions used by the app.
"""

from dataclasses import dataclass, field


@dataclass
class GenerationRecord:
    TraceId: str
    RequestId: str
    ModelVersion: str
    PromptVersion: str
    InputTokens: int = 0
    OutputTokens: int = 0
    LatencyMs: float = 0.0
    TimeToFirstTokenMs: float = 0.0
    Outcome: str = "ok"
    GuardrailFlags: list = field(default_factory=list)
    RedactedPrompt: str = ""
    RedactedCompletion: str = ""


SPAN_ATTRIBUTES = {
    "llm.model.version": "model version serving the request",
    "llm.prompt.version": "prompt registry version",
    "llm.token_count.input": "prompt tokens billed",
    "llm.token_count.output": "completion tokens billed",
    "llm.cost.usd": "derived cost for this call",
    "llm.outcome": "ok | refused | error | timeout",
    "rag.documents_used": "ids of chunks placed in context",
    "tool.calls": "names of tools invoked during the trace",
}


def Redact(text: str, patterns: list) -> str:
    # Apply the sanitizer's patterns before any persistence.
    for pattern in patterns:
        text = pattern.sub("[REDACTED]", text)
    return text


def BuildRecord(trace, redactor) -> GenerationRecord:
    # Assemble the audit record from a completed trace.
    return GenerationRecord(
        TraceId=trace.trace_id,
        RequestId=trace.request_id,
        ModelVersion=trace.attributes["llm.model.version"],
        PromptVersion=trace.attributes.get("llm.prompt.version", "unversioned"),
        InputTokens=trace.attributes.get("llm.token_count.input", 0),
        OutputTokens=trace.attributes.get("llm.token_count.output", 0),
        LatencyMs=trace.duration_ms,
        Outcome=trace.attributes.get("llm.outcome", "ok"),
        RedactedPrompt=Redact(trace.prompt, redactor),
        RedactedCompletion=Redact(trace.completion, redactor),
    )
```
