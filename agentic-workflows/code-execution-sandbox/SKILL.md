---
name: code-execution-sandbox
description: "Configure secure, ephemeral Docker environments where agents can run untrusted code safely: resource limits, network policies, and filesystem isolation. Use this skill when asked to let an agent execute code safely, build a sandbox for agent-generated code, configure Docker isolation with resource limits, or review sandbox escape risks."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [sandboxing, docker, untrusted-code, resource-limits, isolation]
related: [agentic-workflows/tool-calling-validator, devops/container-image-hardener, ai-security-compliance/ai-access-control-designer]
prerequisites: []
outputs: [dockerfile, python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Code Execution Sandbox

## When To Use

- An agent generates and executes code and must not touch the host.
- Untrusted computations need resource and time limits.
- Sandbox escapes or runaway processes are a concern.
- Ephemeral environments must be cheap to create and destroy.
- Network access for executed code must be controlled per task.

## Workflow

1. Define the threat model: what the executed code must never reach — host filesystem, credentials, other containers, internal network.
2. Build a minimal image per language with only the runtime and vetted packages; no build tools unless required.
3. Enforce resource limits: CPU, memory, process count, and file size, tuned to the task class.
4. Enforce time limits: hard timeout kills the container, with the agent told the budget upfront.
5. Control networking: default deny; allow egress only through an allowlisted proxy when the task needs it.
6. Mount nothing by default; inject task inputs as files at creation and extract outputs at termination.
7. Run as a non-root user with a read-only root filesystem; writable space is one tmpfs directory.
8. Make environments ephemeral: one task, one container, destroy after; state never persists between runs.
9. Log executions inside the container (syscalls or commands) for audit.
10. Test the cage: attempt escapes in staging (mount tricks, fork bombs, network probes) and verify the limits hold.

## Inputs

- The languages and package needs of the code to execute.
- The task classes and their resource profiles.
- Network requirements (usually none).
- Audit requirements for executed code.

## Outputs

- Minimal sandbox images per language with vetted package sets.
- A runner enforcing CPU, memory, process, time, and network limits.
- Input/output conventions for ephemeral task environments.
- Escape-test results validating the cage.

## Key Rules

- The sandbox assumes the code is hostile; politeness is not a control.
- Root filesystems are read-only; the only writable path is a tmpfs scratch.
- Network is deny-by-default; any egress is explicit, logged, and allowlisted.
- Every execution has a hard timeout and resource ceiling; the agent is told the budget.
- One task, one container; nothing persists between executions.
- Containers run as non-root with dropped capabilities.
- The image contains no credentials, tokens, or secrets — ever.
- The cage is re-tested after every host Docker or kernel update.

## Examples

```python
"""Sandbox runner: one task, one ephemeral container.

The runner composes the isolation flags as data; every limit is
explicit and every execution is auditable.
"""

from dataclasses import dataclass, field


@dataclass
class SandboxSpec:
    Image: str
    TimeoutSeconds: int = 30
    MemoryMb: int = 512
    Cpus: float = 1.0
    MaxProcesses: int = 64
    Network: str = "none"          # "none" or an allowlisted network name
    Inputs: dict = field(default_factory=dict)   # filename -> content
    Entrypoint: list = field(default_factory=list)


def ComposeRunCommand(spec: SandboxSpec) -> list:
    # Translate the spec into an isolated container invocation.
    command = [
        "docker", "run",
        "--rm",                                  # ephemeral: destroy on exit
        "--network", spec.Network,               # deny by default
        "--memory", f"{spec.MemoryMb}m",
        "--cpus", str(spec.Cpus),
        "--pids-limit", str(spec.MaxProcesses),
        "--read-only",                           # read-only root filesystem
        "--tmpfs", "/scratch:rw,size=64m",       # the only writable path
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--user", "10000:10000",                 # non-root
        spec.Image,
    ]
    command.extend(spec.Entrypoint)
    return command


def AuditRecord(spec: SandboxSpec, exitCode: int, durationSeconds: float) -> dict:
    # What ran, under which limits, with what outcome.
    return {
        "image": spec.Image,
        "limits": {"timeout_s": spec.TimeoutSeconds, "memory_mb": spec.MemoryMb,
                   "cpus": spec.Cpus, "network": spec.Network},
        "exit_code": exitCode,
        "duration_s": round(durationSeconds, 2),
        "input_files": sorted(spec.Inputs),
    }


def Verdict(exitCode: int, timedOut: bool, stderrTail: str) -> str:
    # Classify the outcome for the agent's next decision.
    if (timedOut):
        return "timeout: retry with a smaller input or a faster approach"
    if (exitCode == 0):
        return "ok"
    if ("MemoryError" in stderrTail or "Killed" in stderrTail):
        return "resource-limit: reduce memory use"
    return f"error (exit {exitCode}): fix the code and retry"
```
