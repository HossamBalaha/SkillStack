---
name: multi-agent-orchestrator
description: "Design communication protocols, role assignments, and coordination patterns for systems of multiple cooperating AI agents. Use this skill when asked to build a multi-agent system, define how agents hand off tasks, design orchestrator-worker topologies, or debug agents that talk past each other."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [multi-agent, orchestration, handoffs, coordination, topologies]
related: [agentic-workflows/agent-collaboration-protocol, agentic-workflows/agent-state-machine-builder, prompt-engineering/agent-orchestration-prompter]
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

# Multi-Agent Orchestrator

## When To Use

- A task is too large for one agent and needs a team with divided roles.
- Agents must hand off work without losing or duplicating context.
- An orchestrator-worker or pipeline topology needs designing.
- Multi-agent systems get stuck in loops or contradict each other.
- Communication costs between agents must be budgeted.

## Workflow

1. Decompose the task into roles by capability, not by organizational chart; every role needs a distinct contract.
2. Choose the topology: orchestrator-worker for divisible tasks, pipeline for sequential stages, debate for quality-critical judgments.
3. Define each agent's contract: inputs it accepts, outputs it produces, and what it must never do.
4. Design the message schema: structured handoffs with task id, context digest, and acceptance criteria.
5. Define the termination rules: completion criteria, max rounds, and deadlock detection.
6. Budget communication: cap messages per task and context size per handoff; agents drown in forwarded history.
7. Implement the orchestrator as a state machine, not a prompt loop; routing decisions are code.
8. Add observability: every message is logged with sender, receiver, and task id for debugging.
9. Test with failure injection: one agent fails or returns garbage; the system must degrade gracefully.
10. Measure outcomes per topology change; more agents is a cost, justified only by measured quality.

## Inputs

- The task description and its natural decomposition.
- The capabilities of the available agent types or models.
- Latency and cost budgets for the whole system.
- Failure handling requirements.

## Outputs

- A topology design with roles, contracts, and message schemas.
- An orchestrator implementation with explicit state and termination rules.
- Communication budget rules enforced at the message bus.
- A failure-injection test plan and its results.

## Key Rules

- Every agent has a written contract; an agent without a contract is a prompt without a purpose.
- The orchestrator routes in code, not by asking a model to decide routing in free text.
- Handoffs carry a context digest, never the full conversation history of every agent.
- Termination rules exist in code: max rounds, deadline, and completion checks.
- Deadlock and livelock detection are built in; loops are the default failure of multi-agent systems.
- More agents is a cost, adopted only on measured quality evidence.
- Every message is attributable: sender, receiver, task, and turn.
- One agent per distinct capability; duplicate roles create contradictory outputs.

## Examples

```python
"""A typed orchestrator for a worker-pool multi-agent system.

Messages are structured handoffs; the orchestrator is a state machine
with termination rules rather than a free-form prompt loop.
"""

from dataclasses import dataclass, field


@dataclass
class Handoff:
    TaskId: str
    FromAgent: str
    ToAgent: str
    ContextDigest: str
    AcceptanceCriteria: str
    Round: int = 1


@dataclass
class TaskState:
    TaskId: str
    Status: str = "pending"       # pending, dispatched, blocked, done, failed
    Rounds: int = 0
    Results: list = field(default_factory=list)


class Orchestrator:
    def __init__(self, workers: dict, maxRounds: int = 6, deadlineSeconds: int = 300):
        self.Workers = workers
        self.MaxRounds = maxRounds
        self.Deadline = deadlineSeconds
        self.States: dict = {}
        self.MessageLog: list = []

    def Dispatch(self, handoff: Handoff) -> TaskState:
        # Route to the named worker with round and logging.
        state = self.States.setdefault(handoff.TaskId, TaskState(handoff.TaskId))
        if (state.Rounds >= self.MaxRounds):
            state.Status = "failed"
            self.MessageLog.append({"task": handoff.TaskId, "event": "max-rounds-exceeded"})
            return state
        state.Rounds += 1
        state.Status = "dispatched"
        self.MessageLog.append({"task": handoff.TaskId, "from": handoff.FromAgent, "to": handoff.ToAgent})
        worker = self.Workers.get(handoff.ToAgent)
        if (worker is None):
            state.Status = "blocked"
            self.MessageLog.append({"task": handoff.TaskId, "event": "unknown-worker"})
        return state

    def Complete(self, taskId: str, result: dict, criteriaMet: bool) -> TaskState:
        # Record a result and apply the completion rule.
        state = self.States.setdefault(taskId, TaskState(taskId))
        state.Results.append(result)
        state.Status = "done" if (criteriaMet) else "pending"
        return state
```
