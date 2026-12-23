---
name: agent-state-machine-builder
description: "Model complex agent workflows as deterministic state machines with explicit states, transitions, guards, and recovery paths. Use this skill when asked to make agent workflows deterministic, model an agent as a state machine, replace free-form agent loops with explicit states, or add recovery paths to stuck workflows."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [state-machines, determinism, workflow-modeling, transitions, recovery]
related: [agentic-workflows/multi-agent-orchestrator, agentic-workflows/agent-fallback-designer, agentic-workflows/agentic-workflow-visualizer]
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

# Agent State Machine Builder

## When To Use

- Agent behavior is nondeterministic and unpredictable between runs.
- A workflow has known stages and should never skip or loop randomly.
- Stuck workflows need detection and recovery paths.
- Compliance requires provable control flow for agent actions.
- Free-form agent loops produce unmaintainable spaghetti.

## Workflow

1. Enumerate the states the workflow legitimately occupies: names verbs, not moods — 'awaiting_approval', not 'thinking'.
2. Define the transitions: trigger event, guard conditions, and the action performed on transition.
3. Make every state explicit about its data: what the state holds and what it is waiting for.
4. Add the failure transitions: each state defines where it goes on error, timeout, and invalid input.
5. Implement recovery: crashed workflows resume from persisted state, never restart from scratch.
6. Add stuck detection: states declare their maximum dwell time; exceeding it triggers recovery.
7. Draw the machine: a diagram accompanies the implementation for review.
8. Test the graph: every state is reachable, every state can terminate, no orphan transitions.
9. Log transitions with the state, trigger, and guard outcomes for audit.
10. Constrain the model's freedom to the state's purpose: the state machine decides what happens next, the model decides how.

## Inputs

- The workflow's stages, decisions, and failure modes.
- Persistence options for resumable state.
- Recovery and timeout requirements.
- Audit requirements for control flow.

## Outputs

- A state machine definition: states, transitions, guards, and recovery paths.
- A persisted-state schema enabling resume after crashes.
- Stuck detection with per-state dwell limits.
- A transition diagram and graph-coverage test results.

## Key Rules

- States are named for observable conditions, not model moods.
- Every transition has a trigger, a guard, and a defined action — no implicit edges.
- Every state defines its error and timeout transitions; dangling states are defects.
- The machine decides control flow; the model only fills in the how within a state.
- State is persisted at every transition; resume never replays completed side effects.
- Dwell-time limits exist per state; stuck states recover, not rot.
- The graph is tested for reachability and termination before deployment.
- Transitions are logged with guard outcomes — audits reconstruct the path.

## Examples

```python
"""A deterministic agent state machine with guards and recovery.

States, transitions, and guards are data; the runner executes the
graph and enforces dwell limits and persistence.
"""

from dataclasses import dataclass, field
import time


TRANSITIONS = {
    # state: list of (event, guard, target, action)
    "planning": [
        ("plan_ready", "plan_has_steps", "executing", "persist_plan"),
        ("plan_failed", "retries_left", "planning", "backoff_and_retry"),
        ("plan_failed", "not retries_left", "failed", "record_failure"),
    ],
    "executing": [
        ("step_done", "more_steps", "executing", "advance_step"),
        ("step_done", "not more_steps", "verifying", "collect_results"),
        ("step_failed", "retries_left", "executing", "retry_step"),
        ("step_failed", "not retries_left", "degraded", "apply_fallback"),
    ],
    "verifying": [
        ("verified", "checks_pass", "done", "emit_result"),
        ("verified", "not checks_pass", "executing", "revise_plan"),
    ],
    "degraded": [
        ("fallback_ok", "always", "done", "emit_partial"),
        ("fallback_failed", "always", "failed", "record_failure"),
    ],
}

DWELL_LIMITS = {"planning": 120, "executing": 600, "verifying": 120, "degraded": 60}


@dataclass
class MachineState:
    WorkflowId: str
    Current: str = "planning"
    EnteredAt: float = field(default_factory=time.monotonic)
    Data: dict = field(default_factory=dict)


def Fire(state: MachineState, event: str, guards: dict) -> MachineState:
    # Apply the first transition whose event matches and guard passes.
    for transitionEvent, guard, target, action in TRANSITIONS.get(state.Current, []):
        if (transitionEvent != event):
            continue
        if (guard.startswith("not ")):
            guardPasses = not guards.get(guard[4:], False)
        else:
            guardPasses = guards.get(guard, False)
        if (guard in ("always",) or guardPasses):
            state.Current = target
            state.EnteredAt = time.monotonic()
            state.Data["last_action"] = action
            return state
    state.Data["unhandled_event"] = event
    return state


def Stuck(state: MachineState) -> bool:
    # Dwell-time breach detection for recovery.
    limit = DWELL_LIMITS.get(state.Current, 300)
    return (time.monotonic() - state.EnteredAt) > limit
```
