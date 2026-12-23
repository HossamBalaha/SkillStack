---
name: agent-behavior-logger
description: "Create structured audit logs of agent thoughts, actions, and observations with correlation ids and retention policies. Use this skill when asked to log agent behavior for debugging, build an audit trail of agent decisions, structure agent thought logs, or replay what an agent did and why."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [audit-logging, agent-behavior, traceability, replay, observability]
related: [llmops-production/llm-observability-setup, agentic-workflows/agent-session-manager, ai-security-compliance/agentic-tool-misuse-detector]
prerequisites: []
outputs: [python, json, yaml, markdown]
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

# Agent Behavior Logger

## When To Use

- Nobody can answer what an agent did and why after the fact.
- Debugging agent behavior requires replaying decisions step by step.
- Compliance needs an audit trail of agent actions.
- Agent 'thoughts' must be logged in a structured, queryable form.
- Logs need retention policies and privacy handling.

## Workflow

1. Define the record schema: task id, turn, record type (thought, action, observation, decision), and payload.
2. Log at every decision point: what the agent considered, what it chose, and the trigger.
3. Correlate everything: every record carries task, session, and trace ids.
4. Log tool calls with arguments (redacted), results, and outcomes — the action ledger.
5. Capture the reasoning summary per decision in one or two sentences, not full model dumps.
6. Apply redaction at write time: PII and secrets never enter the log store.
7. Define retention per record class: audit records outlive debug records.
8. Build the replay view: reconstruct any task's timeline from the log alone.
9. Add query patterns used in practice: by task, by tool, by outcome, and by time range.
10. Review log volume monthly; noisy record types get sampled, decision points never do.

## Inputs

- The agent architecture and its decision points.
- Privacy requirements for logged content.
- Retention and audit requirements.
- The debugging workflows the logs must support.

## Outputs

- A structured record schema for thoughts, actions, and observations.
- Redaction-at-write logging with correlation ids.
- A replay view reconstructing any task timeline.
- Retention policy per record class.

## Key Rules

- Every record carries task, session, and trace ids; uncorrelated logs are deleted.
- Redaction happens at write time; the log store is not a PII archive.
- Decision points are never sampled; observations can be.
- Reasoning summaries are concise — full model outputs live in traces, not behavior logs.
- Tool calls log arguments (redacted), results, and outcomes — the complete action ledger.
- Any task's timeline is reconstructible from the log alone.
- Audit records and debug records have separate retention classes.
- Log volume is reviewed; noise is sampled down, decisions never.

## Examples

```python
"""Structured behavior logging with correlation and replay.

Records share the envelope; the replay view reconstructs a task's
timeline from the log alone.
"""

import json
from dataclasses import dataclass, field
import time


RECORD_TYPES = ["thought", "action", "observation", "decision", "error"]


@dataclass
class BehaviorRecord:
    TaskId: str
    SessionId: str
    TraceId: str
    Turn: int
    RecordType: str      # one of RECORD_TYPES
    Summary: str
    Payload: dict = field(default_factory=dict)
    Timestamp: float = field(default_factory=time.time)

    def ToJson(self) -> str:
        # Serialize with redaction already applied to the payload.
        return json.dumps({
            "task_id": self.TaskId,
            "session_id": self.SessionId,
            "trace_id": self.TraceId,
            "turn": self.Turn,
            "type": self.RecordType,
            "summary": self.Summary,
            "payload": self.Payload,
            "timestamp": self.Timestamp,
        }, sort_keys=True)


def LogDecision(logger, taskId: str, turn: int, options: list, chosen: str, trigger: str) -> None:
    # The decision record: what was considered and what won.
    logger(BehaviorRecord(
        TaskId=taskId, SessionId="", TraceId="", Turn=turn,
        RecordType="decision",
        Summary=f"chose {chosen} because {trigger}",
        Payload={"options": options, "chosen": chosen, "trigger": trigger},
    ))


def Replay(records: list) -> list:
    # Reconstruct the timeline for audit or debugging.
    timeline = []
    for record in sorted(records, key=lambda r: (r.Turn, r.Timestamp)):
        timeline.append({
            "turn": record.Turn,
            "type": record.RecordType,
            "what": record.Summary,
        })
    return timeline


def RetentionClass(recordType: str) -> str:
    # Audit-worthy types outlive debug types.
    if (recordType in {"action", "decision", "error"}):
        return "audit: 400 days"
    return "debug: 30 days"
```
