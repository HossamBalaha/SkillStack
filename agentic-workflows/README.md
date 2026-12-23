# 🤖 Agentic Workflows

> Multi-agent orchestration, memory, tool validation, human gates, state machines, and the observability that keeps autonomous systems honest.
> This theme contains **20 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `agentic-workflows/` theme holds 20 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`agent-behavior-logger`](agent-behavior-logger/SKILL.md) | Create structured audit logs of agent thoughts, actions, and observations with correlation ids and retention policies | intermediate | `audit-logging`, `agent-behavior`, `traceability`, `replay` | `llm-observability-setup`, `agent-session-manager` |
| 2 | [`agent-collaboration-protocol`](agent-collaboration-protocol/SKILL.md) | Define message formats, handoff procedures, and shared-context conventions for agents working on sequential and parallel tasks | advanced | `inter-agent-protocol`, `message-formats`, `handoffs`, `shared-context` | `multi-agent-orchestrator`, `agent-prompt-templater` |
| 3 | [`agent-cost-tracker`](agent-cost-tracker/SKILL.md) | Monitor and attribute API and compute costs to specific agent workflows, steps, and tasks with budgets and anomaly alerts | intermediate | `cost-tracking`, `attribution`, `budgets`, `anomaly-alerts` | `llm-cost-optimizer`, `agent-behavior-logger` |
| 4 | [`agent-evaluation-framework`](agent-evaluation-framework/SKILL.md) | Measure agent success rates and goal completion in sandboxed environments: task-level scoring, trajectory analysis, and environment benchmarks | advanced | `agent-evaluation`, `task-completion`, `benchmarks`, `trajectory-analysis` | `agent-behavior-logger`, `llm-evaluation-harness` |
| 5 | [`agent-fallback-designer`](agent-fallback-designer/SKILL.md) | Create graceful degradation paths for agents when tool calls fail, contexts overflow, or models error: retry ladders, alternate tools, and safe defaults | advanced | `fallbacks`, `resilience`, `retry-ladders`, `degradation` | `tool-calling-validator`, `model-router-configurator` |
| 6 | [`agent-identity-manager`](agent-identity-manager/SKILL.md) | Manage API keys, service accounts, and scoped permissions for agents accessing external services with rotation and audit | advanced | `agent-identity`, `credentials`, `scoped-permissions`, `key-rotation` | `ai-access-control-designer`, `secrets-management-builder` |
| 7 | [`agent-knowledge-retriever`](agent-knowledge-retriever/SKILL.md) | Optimize hybrid search — dense vectors, keyword BM25, and metadata filters — for agents querying large internal knowledge bases | advanced | `hybrid-search`, `bm25`, `reranking`, `knowledge-retrieval` | `rag-retrieval-evaluator`, `agent-memory-manager` |
| 8 | [`agent-memory-manager`](agent-memory-manager/SKILL.md) | Implement short-term working memory and long-term persistent memory for agents: context windows, episodic stores, and retrieval-backed recall | advanced | `agent-memory`, `context-window`, `episodic-memory`, `recall` | `agent-session-manager`, `agent-knowledge-retriever` |
| 9 | [`agent-prompt-templater`](agent-prompt-templater/SKILL.md) | Generate dynamic, context-aware system prompts for specialized agent roles with variable slots, conditional sections, and consistency checks | intermediate | `prompt-templates`, `system-prompts`, `role-prompts`, `dynamic-context` | `system-prompt-architect`, `prompt-template-library` |
| 10 | [`agent-session-manager`](agent-session-manager/SKILL.md) | Handle concurrency, state serialization, and timeout recovery for long-running agent tasks across restarts and failures | advanced | `session-management`, `persistence`, `recovery`, `concurrency` | `agent-state-machine-builder`, `agent-memory-manager` |
| 11 | [`agent-state-machine-builder`](agent-state-machine-builder/SKILL.md) | Model complex agent workflows as deterministic state machines with explicit states, transitions, guards, and recovery paths | advanced | `state-machines`, `determinism`, `workflow-modeling`, `transitions` | `multi-agent-orchestrator`, `agent-fallback-designer` |
| 12 | [`agentic-api-integrator`](agentic-api-integrator/SKILL.md) | Automatically generate and validate API connectors for third-party SaaS from OpenAPI specifications: client generation, auth wiring, and contract tests | intermediate | `api-integration`, `openapi`, `client-generation`, `contract-testing` | `tool-calling-validator`, `api-contract-tester` |
| 13 | [`agentic-red-teaming`](agentic-red-teaming/SKILL.md) | Simulate adversarial users attacking autonomous agents: goal hijacking, context poisoning, tool abuse, and social engineering of the agent's decision loop | advanced | `agentic-security`, `red-teaming`, `goal-hijacking`, `manipulation` | `llm-jailbreak-simulator`, `agentic-tool-misuse-detector` |
| 14 | [`agentic-workflow-visualizer`](agentic-workflow-visualizer/SKILL.md) | Generate Mermaid and Graphviz diagrams of agent decision trees, state machines, and message flows for review and documentation | beginner | `diagrams`, `mermaid`, `graphviz`, `state-machines` | `agent-state-machine-builder`, `multi-agent-orchestrator` |
| 15 | [`code-execution-sandbox`](code-execution-sandbox/SKILL.md) | Configure secure, ephemeral Docker environments where agents can run untrusted code safely: resource limits, network policies, and filesystem isolation | advanced | `sandboxing`, `docker`, `untrusted-code`, `resource-limits` | `tool-calling-validator`, `container-image-hardener` |
| 16 | [`human-in-the-loop-gate`](human-in-the-loop-gate/SKILL.md) | Design approval workflows where agents pause for human verification before consequential actions: gate placement, approval UX, timeout policies, and escalation | advanced | `human-in-the-loop`, `approval-workflows`, `checkpoints`, `escalation` | `ai-access-control-designer`, `agent-behavior-logger` |
| 17 | [`multi-agent-orchestrator`](multi-agent-orchestrator/SKILL.md) | Design communication protocols, role assignments, and coordination patterns for systems of multiple cooperating AI agents | advanced | `multi-agent`, `orchestration`, `handoffs`, `coordination` | `agent-collaboration-protocol`, `agent-state-machine-builder` |
| 18 | [`self-correcting-agent-designer`](self-correcting-agent-designer/SKILL.md) | Implement reflection loops where agents critique and revise their own outputs with verification gates that stop infinite revision cycles | advanced | `self-correction`, `reflection`, `verification-gates`, `revision-loops` | `agent-evaluation-framework`, `agent-fallback-designer` |
| 19 | [`tool-calling-validator`](tool-calling-validator/SKILL.md) | Define and enforce strict JSON schemas for agent function calling: parameter validation, enum constraints, and safe defaults with structured error recovery | intermediate | `function-calling`, `json-schema`, `validation`, `tool-safety` | `agent-fallback-designer`, `agentic-tool-misuse-detector` |
| 20 | [`web-scraping-agent`](web-scraping-agent/SKILL.md) | Build resilient agents that navigate and extract data from dynamic web pages: session handling, anti-bot considerations, structured extraction, and change detection | intermediate | `web-scraping`, `dynamic-pages`, `extraction`, `resilience` | `code-execution-sandbox`, `etl-pipeline-builder` |

## Difficulty Breakdown

Across **20** skills in this theme, the difficulty distribution is:

- **Beginner** — 1 skill(s)
- **Intermediate** — 6 skill(s)
- **Advanced** — 13 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`multi-agent-orchestrator` → `tool-calling-validator` → `agent-fallback-designer`**
- **`agent-state-machine-builder` → `agent-session-manager` → `agent-behavior-logger`**
- **`agentic-red-teaming` → `agent-evaluation-framework` → `agent-cost-tracker`**

## Back to Master

← [Back to SkillStack README](../README.md)
