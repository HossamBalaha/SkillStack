---
name: human-in-the-loop-gate
description: "Design approval workflows where agents pause for human verification before consequential actions: gate placement, approval UX, timeout policies, and escalation. Use this skill when asked to add human approval to an agent, design checkpoints for irreversible actions, build an approval queue, or define when an agent must stop and ask."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [human-in-the-loop, approval-workflows, checkpoints, escalation, consequential-actions]
related: [ai-security-compliance/ai-access-control-designer, agentic-workflows/agent-behavior-logger, agentic-workflows/agent-session-manager]
prerequisites: []
outputs: [yaml, python, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Human-in-the-Loop Gate

## When To Use

- An agent can take irreversible actions and must ask before executing.
- Approval checkpoints need consistent placement rules, not ad-hoc prompts.
- An approval queue with SLAs and escalation is required.
- Timeout and delegation policies for pending approvals need defining.
- Regulatory or safety review requires documented human oversight.

## Workflow

1. Inventory the agent's actions and classify each by blast radius: reversible, consequential, or irreversible.
2. Place gates by classification: irreversible actions always gate; consequential gate by policy; reversible never gate.
3. Define the gate payload: what the human sees — action, arguments, affected data, and the agent's reasoning summary.
4. Design the approval UX: approve, reject with feedback, edit arguments, or escalate to a senior reviewer.
5. Set timeout policies: pending approvals expire with a defined default (deny), never execute silently.
6. Define delegation: who can approve when the primary is unavailable, with audit trail.
7. Route escalations: long-pending or high-risk gates escalate automatically.
8. Log the full gate record: request, payload, approver, decision, timestamp, and latency.
9. Review gate statistics: approval rate, rejection reasons, and latency — high rejection means the agent or the gate is miscalibrated.
10. Tune the placement: gates that always approve are removed; gates that often reject move earlier in the workflow.

## Inputs

- The agent's action inventory with blast-radius assessment.
- The approver roles and their availability expectations.
- Timeout and escalation requirements.
- Audit and compliance requirements for oversight records.

## Outputs

- A gate placement policy mapped to the action classification.
- The approval payload schema with reasoning summaries.
- Timeout, default-deny, and delegation rules.
- Gate statistics review with placement tuning guidance.

## Key Rules

- Irreversible actions always gate; there is no confidence threshold high enough to skip.
- Pending approvals expire to deny, never to execute.
- The approver sees the arguments and the reasoning, not just a yes/no prompt.
- Every decision is logged with approver identity and timestamp.
- Gates that approve near-100 percent are candidates for removal — friction without safety.
- Gates that reject often move earlier: reject at planning, not at execution.
- Delegation is explicit and audited; silent auto-approval is forbidden.
- The gate payload shows what the agent will do, not what it thinks — actions, not intentions.

## Examples

```yaml
# Human-in-the-loop gate policy for a tool-calling agent.
action_classes:
  reversible:
    actions: [search_documents, run_read_query, build_chart]
    gate: never
  consequential:
    actions: [send_internal_message, create_ticket, export_report]
    gate: policy
    policy:
      threshold: "first occurrence per user per day, then auto-approve"
      approver_role: "team-lead"
  irreversible:
    actions: [send_external_email, delete_records, deploy_change, transfer_funds]
    gate: always
    approver_role: "manager"
    escalation_after_minutes: 30
    escalation_role: "director"
gate_payload:
  fields:
    - action
    - arguments
    - affected_records
    - agent_reasoning_summary
    - reversibility
  guidance: "Show what will happen, not the agent's confidence."
timeout:
  pending_minutes: 120
  on_expiry: deny
  expiry_message: "Approval expired; the action was not executed."
delegation:
  enabled: true
  allowed_to: ["team-lead", "manager"]
  audit: "delegated approvals recorded with both identities"
```
