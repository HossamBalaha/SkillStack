---
name: agentic-workflow-visualizer
description: "Generate Mermaid and Graphviz diagrams of agent decision trees, state machines, and message flows for review and documentation. Use this skill when asked to diagram an agent's workflow, visualize agent state machines or message flows, document a multi-agent topology, or review agent decision logic visually."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [diagrams, mermaid, graphviz, state-machines, documentation]
related: [agentic-workflows/agent-state-machine-builder, agentic-workflows/multi-agent-orchestrator, visualization/tikz-framework-diagrammer]
prerequisites: []
outputs: [mermaid, python, markdown]
difficulty: beginner
estimated_tokens: 1500
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Agentic Workflow Visualizer

## When To Use

- An agent workflow needs a diagram for design review.
- State machines and message flows must be documented visually.
- A multi-agent topology is hard to explain in prose.
- Diagrams must stay in sync with the implementation.
- Decision logic needs a visual sanity check before coding.

## Workflow

1. Choose the diagram type by content: state diagrams for workflows, sequence diagrams for message flows, flowcharts for decisions.
2. Extract the structure from the source of truth — the state machine definition or protocol spec — not from memory.
3. Lay out states and transitions with guard conditions labeled on the edges.
4. For message flows, put agents as lifelines and messages as arrows with types labeled.
5. Mark the special states visually: entry, terminal, error, and human-gate states get distinct shapes.
6. Keep diagrams readable: more than ~15 nodes gets split into sub-diagrams with links.
7. Embed the diagram next to the definition it describes so drift is visible.
8. Generate from code where possible; hand-drawn diagrams rot.
9. Validate: every state in the diagram exists in the code and vice versa.
10. Review diagrams in design reviews before implementation begins.

## Inputs

- The workflow definition (state machine, protocol, or topology).
- The audience (engineers, reviewers, or documentation readers).
- The rendering target (Markdown docs, SVG, or print).

## Outputs

- Mermaid or Graphviz diagrams matching the implementation.
- Sub-diagrams for large topologies with cross-links.
- A validation check that diagram and code agree.
- Documentation embedding the diagrams where reviewers look.

## Key Rules

- Diagrams are generated from or validated against the source definition; memory is not a source.
- Every state and transition in the diagram exists in the code, and vice versa.
- Guard conditions appear on edges — unlabeled edges hide the logic.
- Error and human-gate states are visually distinct.
- Over-15-node diagrams split into linked sub-diagrams.
- One diagram type per question: states, sequences, and decisions are not mixed.
- The diagram sits beside the definition it mirrors, in the same file or its neighbor.
- Mermaid syntax is linted before commit; a broken diagram is a broken doc.

## Examples

```mermaid
stateDiagram-v2
    [*] --> planning
    planning --> executing : plan_ready [plan_has_steps]
    planning --> planning : plan_failed [retries_left]
    planning --> failed : plan_failed [no retries]
    executing --> executing : step_done [more_steps]
    executing --> verifying : step_done [all_steps]
    executing --> executing : step_failed [retries_left]
    executing --> degraded : step_failed [no retries]
    verifying --> done : verified [checks_pass]
    verifying --> executing : verified [checks_fail / revise]
    degraded --> done : fallback_ok
    degraded --> failed : fallback_failed
    failed --> [*]
    done --> [*]
```
