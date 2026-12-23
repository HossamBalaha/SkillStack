---
name: agent-collaboration-protocol
description: "Define message formats, handoff procedures, and shared-context conventions for agents working on sequential and parallel tasks. Use this skill when asked to standardize how agents communicate, design inter-agent message formats, define handoff procedures between specialist agents, or manage shared context across a team of agents."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [inter-agent-protocol, message-formats, handoffs, shared-context, teamwork]
related: [agentic-workflows/multi-agent-orchestrator, agentic-workflows/agent-prompt-templater, agentic-workflows/agent-session-manager]
prerequisites: []
outputs: [json, yaml, markdown]
difficulty: advanced
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agent Collaboration Protocol

## When To Use

- Multiple agents exchange unstructured text and lose information.
- Handoffs between specialist agents need a standard format.
- Shared context must stay consistent across a team of agents.
- An inter-agent protocol is being designed or documented.
- Agents duplicate work because task ownership is unclear.

## Workflow

1. Define the message envelope: sender, receiver, task id, message type, and correlation id for replies.
2. Define the message types: task assignment, result, question, blocked, and status — each with its payload schema.
3. Design the handoff procedure: what the sender must include (context digest, acceptance criteria) and what the receiver confirms.
4. Define ownership rules: a task has exactly one owner at any time; transfers are explicit messages.
5. Design shared context: a task-scoped store with references, not copies; agents cite context ids.
6. Version the protocol; message parsers handle the version they were built for.
7. Define error semantics: what a receiver does with malformed or unsupported messages.
8. Document the protocol with examples of every message type.
9. Test with contract tests: every agent implementation must produce and consume the schema correctly.
10. Review the protocol as the team evolves; unused message types are removed.

## Inputs

- The agent team composition and their specializations.
- The tasks requiring collaboration (sequential and parallel patterns).
- The message transport available (queue, bus, or in-process).
- Versioning and compatibility requirements.

## Outputs

- A protocol specification: envelope, message types, and payload schemas.
- A handoff procedure with sender and receiver obligations.
- Ownership and shared-context rules.
- Contract tests validating every implementation against the schemas.

## Key Rules

- Every message carries task and correlation ids; untraceable messages are dropped.
- A task has exactly one owner at any moment; transfers are explicit.
- Handoffs include acceptance criteria; receivers confirm against them, not vibes.
- Shared context is referenced, never copied wholesale into messages.
- The protocol is versioned and parsers reject what they cannot understand — loudly.
- Message types are few and purposeful; a type nobody sends is deleted.
- Contract tests run in CI for every agent implementation.
- The specification includes a worked example of every message type.

## Examples

```json
{
  "protocol": "agent-collab/1.0",
  "envelope": {
    "message_id": "msg-01HP...",
    "task_id": "task-8842",
    "correlation_id": "msg-01HQ...",
    "sender": "planner-agent",
    "receiver": "research-agent",
    "type": "task_assignment",
    "timestamp": "2026-12-23T10:15:00Z"
  },
  "payload": {
    "instruction": "Collect pricing data for the three competitor products.",
    "context_refs": ["ctx://tasks/8842/goals", "ctx://tasks/8842/known-facts"],
    "acceptance_criteria": [
      "prices for 3 products with source URLs",
      "currency and date stamped per price"
    ],
    "constraints": {
      "max_duration_minutes": 10,
      "tools_allowed": ["web_search", "fetch_page"]
    }
  },
  "reply_expectation": {
    "type": "result",
    "schema": "result.schema.json",
    "on_blocked": "send a blocked message with the blocking reason"
  }
}
```
