---
name: agent-identity-manager
description: "Manage API keys, service accounts, and scoped permissions for agents accessing external services with rotation and audit. Use this skill when asked to give an agent credentials safely, scope agent permissions per service, rotate agent keys, or audit which agent accessed what."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [agent-identity, credentials, scoped-permissions, key-rotation, audit]
related: [ai-security-compliance/ai-access-control-designer, devops/secrets-management-builder, agentic-workflows/agent-cost-tracker]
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

# Agent Identity Manager

## When To Use

- Agents need credentials for external services and sharing human keys is the current state.
- Permissions per agent must be scoped to the minimum the role needs.
- Key rotation must happen without breaking production agents.
- Audits need to know which agent accessed which service and when.
- An agent was compromised or decommissioned and its access must be revoked cleanly.

## Workflow

1. Inventory the external services agents touch and the credential types each needs.
2. Give every agent its own identity — service account or scoped key — never a shared or human credential.
3. Scope each identity to the minimum: read-only where the role only reads, single-service where the role is single-service.
4. Store credentials in a secrets manager; agents fetch at runtime, configs stay clean.
5. Set rotation schedules per credential class with dual-key overlap so rotation never breaks a running agent.
6. Log every credential use with agent id, service, action, and timestamp.
7. Define revocation runbooks: compromised or decommissioned agents revoke in one action.
8. Review scopes quarterly: unused permissions are removed; scope creep is a finding.
9. Separate blast radius: one agent's credential never unlocks another's services.
10. Test the audit trail: reconstruct a week of one agent's access from logs alone.

## Inputs

- The external services and their credential mechanisms.
- The agent roles and their actual access needs.
- The secrets management infrastructure.
- Rotation and audit policy requirements.

## Outputs

- A per-agent identity map with scoped permissions per service.
- Secrets-manager integration with runtime fetch and rotation overlap.
- Per-use audit logging with agent, service, and action.
- Revocation runbooks tested for compromise and decommission scenarios.

## Key Rules

- One identity per agent; shared credentials are deleted on discovery.
- Least scope wins: read-only, single-service, and time-boxed wherever the role allows.
- Secrets live in the manager and are fetched at runtime; nothing in configs, code, or images.
- Rotation uses dual-key overlap; a rotation that drops a running agent is a failed rotation.
- Every credential use is logged with agent, service, and action.
- Revocation is one action per identity and is rehearsed.
- Quarterly scope reviews remove unused permissions.
- Blast radius is bounded by identity: no credential spans multiple agents' services.

## Examples

```yaml
# Per-agent identity map with scoped credentials.
agents:
  research-agent:
    identity: "svc-research-agent"
    credentials:
      - service: "web-search-api"
        scope: "search.read"
        rotation_days: 90
        storage: "secrets-manager:agents/research/web-search"
      - service: "docs-api"
        scope: "docs.read"
        rotation_days: 90
        storage: "secrets-manager:agents/research/docs"
  deploy-agent:
    identity: "svc-deploy-agent"
    credentials:
      - service: "container-registry"
        scope: "registry.push single-repository"
        rotation_days: 30
        storage: "secrets-manager:agents/deploy/registry"
    approval_required_for_use: ["registry.push"]
audit:
  log_fields: [agent_id, service, action, credential_id, timestamp]
  retention_days: 400
  review: "reconstruct one agent's week from logs alone, quarterly"
rotation:
  method: "dual-key overlap"
  overlap_hours: 24
  on_failure: "previous key stays valid; rotation retried with alert"
revocation:
  trigger: ["compromise", "decommission", "scope-review-finding"]
  procedure: "disable identity in one action; audit log preserved"
```
