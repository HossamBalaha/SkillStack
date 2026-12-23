---
name: ai-access-control-designer
description: "Design role-based and attribute-based access controls for LLM applications, covering user permissions, tool scopes, data entitlements, and model-feature gating. Use this skill when asked to design permissions for an AI assistant, scope agent tool access per user role, enforce data entitlements in RAG retrieval, or review an AI product's authorization model."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [access-control, rbac, abac, least-privilege, authorization]
related: [ai-security-compliance/agentic-tool-misuse-detector, agentic-workflows/agent-identity-manager, cloud-data-architecture/cloud-security-posture-auditor]
prerequisites: []
outputs: [markdown, yaml, python]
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

# AI Access Control Designer

## When To Use

- An AI assistant or agent serves multiple user roles with different data visibility.
- Tool access must be scoped: not every user may trigger every tool the agent can call.
- RAG retrieval must enforce per-user document entitlements.
- An authorization model for an AI product needs design and review.
- Auditors ask who can access which model features and through what chain of grants.

## Workflow

1. Enumerate the actors: end users (by role), operators, other agents, and services.
2. Enumerate the protected resources: conversations, documents, tools, model features, and admin functions.
3. Define roles with least privilege: each role gets the minimum tool set and data scope that serves its job.
4. Add attributes for fine-grained rules: department, data classification, region, and training status.
5. Push entitlements into retrieval: the index filters results by the user's grants before ranking, not after.
6. Gate every tool call with a policy check at execution time; the model's choice is a request, not authorization.
7. Design the audit trail: who requested, what the agent proposed, what the policy allowed, what executed.
8. Plan delegation: agents acting for users inherit only that user's grants, never the service account's.
9. Write the model: role definitions, attribute rules, and enforcement points, reviewed against the threat model.
10. Test with access tests per role: a denied case and an allowed case for every resource class.

## Inputs

- The product's user roles and organizational structure.
- The data classification scheme and per-class access rules.
- The full tool and feature inventory with privilege levels.
- Existing identity provider and policy infrastructure.

## Outputs

- An authorization model document: roles, attributes, rules, and enforcement points.
- A machine-readable policy draft (YAML) mapping roles to tools and data scopes.
- Retrieval entitlement rules enforced pre-ranking.
- An access test matrix covering allow and deny per role and resource class.

## Key Rules

- The model's output never authorizes anything; policy evaluates at the execution boundary.
- Retrieval filters by entitlements before ranking; post-filtering leaks snippets through ranking metadata.
- Every tool carries a privilege level and an approver requirement proportional to blast radius.
- Deny by default: an unlisted grant is no grant.
- Agent-on-behalf-of-user chains inherit the user's grants and are logged as the user, not the agent.
- Admin functions require separate authentication, never a prompt the agent can reach.
- The policy file is versioned and reviewed like code, with an owner per rule.
- Every access test pair (allow/deny) runs in CI; a policy change without tests does not ship.

## Examples

```yaml
# Authorization policy fragment for an enterprise assistant.
roles:
  analyst:
    tools: [search_documents, run_sql_query, build_chart]
    data_scopes: ["department:finance", "classification:internal"]
    forbidden: [send_external_email, manage_users]
  manager:
    inherits: analyst
    tools_extra: [export_report, approve_workflow]
    data_scopes_extra: ["department:finance:management"]
  auditor:
    tools: [search_documents]
    data_scopes: ["classification:all:read-only"]
    forbidden: [run_sql_query, export_report]
attributes:
  region: "user.profile.region"
  training_mode: "request.context.training == true"
rules:
  - id: export-needs-approval
    effect: deny
    when: "tool == 'export_report' and user.role != 'manager'"
  - id: pii-retrieval-readonly
    effect: allow
    when: "resource.classification == 'pii' and user.role == 'auditor' and action == 'read'"
  - id: region-fence
    effect: deny
    when: "resource.region != attributes.region and resource.region_locked == true"
enforcement:
  retrieval: "filter by data_scopes before ranking"
  tool_calls: "policy check at the executor, log verdict with request id"
```
