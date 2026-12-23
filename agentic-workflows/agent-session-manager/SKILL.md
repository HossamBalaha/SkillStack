---
name: agent-session-manager
description: "Handle concurrency, state serialization, and timeout recovery for long-running agent tasks across restarts and failures. Use this skill when asked to make agent sessions persistent, recover tasks after crashes, manage concurrent agent sessions, or serialize agent state safely."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [session-management, persistence, recovery, concurrency, serialization]
related: [agentic-workflows/agent-state-machine-builder, agentic-workflows/agent-memory-manager, agentic-workflows/agent-behavior-logger]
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

# Agent Session Manager

## When To Use

- Agent tasks run long and must survive process restarts.
- Concurrent sessions interfere with each other.
- A crash mid-task loses all progress and must not.
- Session state serialization needs a safe, versioned format.
- Timed-out or orphaned sessions need cleanup.

## Workflow

1. Define the session lifecycle: creation, activation, idle timeout, checkpoint, resume, and expiry.
2. Serialize state at safe points — after each state transition, never mid-side-effect.
3. Make side effects idempotent or journaled: a replayed resume must not repeat an executed action.
4. Version the serialization format; old sessions resume after upgrades.
5. Isolate concurrent sessions: per-session state stores and no shared mutable context.
6. Implement resume: reload state, re-verify the world, and continue from the last checkpoint.
7. Handle the zombie problem: heartbeats detect dead sessions; orphans get cleaned or resumed.
8. Set idle and absolute timeouts with defined outcomes (park, hand off, or fail with a message).
9. Test recovery by killing processes at every checkpoint in staging.
10. Monitor session metrics: active, resumed, expired, and stuck counts.

## Inputs

- The agent task structure and its side effects.
- Persistence infrastructure available.
- Concurrency expectations per user and globally.
- Timeout and recovery requirements.

## Outputs

- A session lifecycle definition with checkpoint and resume semantics.
- A versioned state serialization format.
- Idempotency or journaling for side effects.
- Zombie detection and cleanup with session metrics.

## Key Rules

- Checkpoints follow state transitions, never side effects; replay must be safe by construction.
- The serialization format is versioned; upgrades keep old sessions resumable.
- Sessions are isolated; one session's state is never visible to another.
- Side effects are idempotent or journaled — double execution is a defect class of its own.
- Heartbeats detect zombies; orphans are cleaned on a schedule.
- Timeouts have defined outcomes; a session that just vanishes is a bug.
- Recovery is tested by killing processes at every checkpoint.
- Session state excludes secrets; they are re-fetched at resume.

## Examples

```python
"""Session lifecycle with checkpointed state and safe resume.

Checkpoints capture the transition record; resume re-verifies the
world before continuing; the journal makes side effects replayable.
"""

import time
from dataclasses import dataclass, field


@dataclass
class SessionRecord:
    SessionId: str
    UserId: str
    Status: str = "active"        # active, parked, expired, completed, failed
    Version: int = 1
    State: dict = field(default_factory=dict)
    Journal: list = field(default_factory=list)   # executed side effects
    LastHeartbeat: float = field(default_factory=time.monotonic)
    CreatedAt: float = field(default_factory=time.monotonic)


class SessionStore:
    def __init__(self, idleTimeoutSeconds: int = 1800, maxLifetimeSeconds: int = 86400):
        self.Sessions: dict = {}
        self.IdleTimeout = idleTimeoutSeconds
        self.MaxLifetime = maxLifetimeSeconds

    def Checkpoint(self, sessionId: str, state: dict, sideEffect: dict = None) -> None:
        # Persist after a transition; journal executed side effects.
        record = self.Sessions.setdefault(sessionId, SessionRecord(sessionId, "unknown"))
        record.State = state
        if (sideEffect):
            record.Journal.append(sideEffect)

    def Resume(self, sessionId: str, worldVerifier) -> dict:
        # Reload and re-verify before continuing.
        record = self.Sessions.get(sessionId)
        if (record is None):
            return {"action": "fresh_start", "reason": "no such session"}
        mismatches = worldVerifier(record.State)
        if (mismatches):
            return {"action": "replan", "reason": "world changed", "mismatches": mismatches}
        return {"action": "continue", "state": record.State, "journal": record.Journal}

    def AlreadyExecuted(self, sessionId: str, effectKey: str) -> bool:
        # Idempotency check from the journal.
        record = self.Sessions.get(sessionId)
        if (not record):
            return False
        return any(entry.get("key") == effectKey for entry in record.Journal)

    def Sweep(self) -> list:
        # Expire idle and over-lifetime sessions with defined outcomes.
        now = time.monotonic()
        expired = []
        for sessionId, record in list(self.Sessions.items()):
            if (record.Status != "active"):
                continue
            if (now - record.LastHeartbeat > self.IdleTimeout or now - record.CreatedAt > self.MaxLifetime):
                record.Status = "expired"
                expired.append(sessionId)
        return expired
```
