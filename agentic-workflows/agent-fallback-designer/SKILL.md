---
name: agent-fallback-designer
description: "Create graceful degradation paths for agents when tool calls fail, contexts overflow, or models error: retry ladders, alternate tools, and safe defaults. Use this skill when asked to make an agent resilient, design what happens when a tool fails, handle partial failures in agent workflows, or stop agents from retrying forever."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [fallbacks, resilience, retry-ladders, degradation, error-handling]
related: [agentic-workflows/tool-calling-validator, llmops-production/model-router-configurator, agentic-workflows/agent-state-machine-builder]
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

# Agent Fallback Designer

## When To Use

- A single tool failure kills an entire agent task.
- Agents retry failing calls forever or give up instantly; neither is acceptable.
- Partial results must be delivered when some steps fail.
- Fallback behavior needs designing: alternate tools, cached answers, or honest degradation.
- Error budgets and retry policies need defining.

## Workflow

1. Enumerate the failure modes per step: tool errors, timeouts, invalid outputs, context overflow, and provider outages.
2. Classify each failure as retryable (transient) or terminal (logical); the classification drives everything.
3. Design the retry ladder per retryable failure: exponential backoff, jitter, and a max-attempts ceiling.
4. Design the fallback chain per critical tool: alternate tool, degraded mode, or a clear statement of inability.
5. Define partial success: which steps can fail while the task still delivers value.
6. Write the user-facing degradation language: what the agent says when it cannot do something.
7. Handle context overflow explicitly: summarize, drop the least relevant context, and continue — never crash.
8. Add circuit-breaker integration so persistent failures switch modes instead of burning retries.
9. Test every path with fault injection: each failure mode is triggered in staging.
10. Track fallback frequency as a health metric; rising fallbacks mean upstream decay.

## Inputs

- The agent workflow and its critical steps.
- Failure history or expected failure modes per tool.
- Latency and retry budgets.
- The acceptable degraded behaviors per task type.

## Outputs

- A failure-mode catalog with retryable/terminal classification.
- Retry ladders and fallback chains per critical step.
- Partial-success rules defining deliverable degraded outcomes.
- Degradation language for user-facing honesty.

## Key Rules

- Retries are for transient failures only; logical errors fail fast with a clear message.
- Every retry ladder has a ceiling; infinite retry is a cost incident, not persistence.
- The agent states inability honestly; fabricated fallbacks are worse than failure.
- Partial success is defined per task in advance, not improvised mid-failure.
- Context overflow has a designed answer: summarize and continue.
- Fallback frequency is monitored; a fallback is a symptom, not a feature.
- Fault injection tests every designed path — untested fallbacks do not exist.
- The user is told what degraded: silent partial answers erode trust.

## Examples

```python
"""Retry ladders and fallback chains for agent steps.

ClassifyFailure drives the path; RetryLadder bounds transient retries;
FallbackChain walks alternates with honest terminal states.
"""

import random
import time


RETRYABLE = {"timeout", "rate_limited", "server_error", "connection_error"}
TERMINAL = {"invalid_arguments", "not_found", "permission_denied"}


def ClassifyFailure(errorCode: str) -> str:
    # Retryable vs terminal decides everything downstream.
    if (errorCode in RETRYABLE):
        return "retryable"
    if (errorCode in TERMINAL):
        return "terminal"
    return "unknown"


def RetryLadder(attempt: int, maxAttempts: int = 3, baseDelayMs: int = 200) -> dict:
    # Exponential backoff with jitter, bounded by maxAttempts.
    if (attempt >= maxAttempts):
        return {"action": "stop", "reason": "max attempts reached"}
    delay = baseDelayMs * (2 ** attempt) + random.randint(0, 100)
    return {"action": "retry", "delay_ms": delay, "next_attempt": attempt + 1}


def FallbackChain(stepName: str, chain: list, executor) -> dict:
    # Try each alternate in order; the terminal state is honest.
    for candidate in chain:
        try:
            result = executor(candidate)
            return {"served_by": candidate, "result": result, "degraded": candidate != chain[0]}
        except Exception as error:
            continue
    return {
        "served_by": None,
        "result": None,
        "user_message": f"I could not complete this step ({stepName}) right now. "
                        f"Here is what I completed so far.",
    }


def PartialSuccessPolicy(steps: list, failedSteps: set, critical: set) -> str:
    # Decide deliverable versus failed for the whole task.
    if (failedSteps & critical):
        return "failed-critical"
    if (failedSteps):
        return "delivered-partial"
    return "delivered-full"
```
