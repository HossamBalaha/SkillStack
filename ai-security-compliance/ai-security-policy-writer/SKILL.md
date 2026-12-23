---
name: ai-security-policy-writer
description: "Draft acceptable-use, model-governance, and security policies for enterprise GenAI adoption, covering approved tools, data handling tiers, incident duties, and review gates. Use this skill when asked to write an AI acceptable-use policy, define GenAI security standards for an organization, set model approval workflows, or prepare AI governance documentation for leadership sign-off."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [security-policy, acceptable-use, genai-governance, standards, sign-off]
related: [ai-security-compliance/ai-compliance-mapper, ai-security-compliance/ai-incident-responder, ethics-compliance/ai-impact-assessment]
prerequisites: []
outputs: [markdown, yaml]
difficulty: intermediate
estimated_tokens: 1600
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# AI Security Policy Writer

## When To Use

- An organization adopts GenAI tools and needs an acceptable-use policy.
- Leadership requests security standards for AI usage before wider rollout.
- A policy must define data tiers, approved tools, and prohibited uses.
- Model approval and review workflows need documenting.
- An audit finds AI usage ungoverned and a policy must close the finding.

## Workflow

1. Scope the policy: which AI systems, which users, and which lifecycle stages it covers.
2. Define data handling tiers: what may be pasted into approved tools, what requires redaction, what is prohibited.
3. List approved tools and channels with their approval status and data boundaries.
4. Define prohibited uses: circumventing security controls, generating malicious content, unauthorized decision automation.
5. Specify human-verification requirements for consequential outputs (code merges, customer comms, financial figures).
6. Define the model approval workflow: security review, risk classification, and sign-off gates before deployment.
7. Assign duties: who reviews, who approves exceptions, who responds to incidents, and on what timeline.
8. Add the enforcement and audit section: logging expectations, review cadence, and consequences.
9. Draft in plain language with examples of compliant and non-compliant usage per role.
10. Route for legal and leadership sign-off; version and date the policy; schedule the annual review.

## Inputs

- The organization's existing security and data-classification policies.
- The inventory of AI tools in use or proposed.
- Leadership risk appetite and any regulatory constraints.
- Roles and responsibilities for review and incident response.

## Outputs

- An AI acceptable-use and security policy (Markdown) ready for sign-off.
- A data-tier table mapping classifications to permitted AI interactions.
- A model approval workflow with gates and named responsibilities.
- An exceptions register template and review schedule.

## Key Rules

- Every rule is enforceable or explicitly aspirational; unenforceable mandates erode the whole policy.
- Data tiers reuse the organization's existing classification names — never invent parallel schemes.
- Prohibitions are specific with examples; 'use responsibly' is not a rule.
- Consequential-output verification names the roles that verify, not 'a human'.
- The policy version, date, owner, and review cadence appear in the document header.
- Incident duties reference the existing incident-response process, not a parallel one.
- Approved-tool lists carry a review date; stale lists get ignored.
- Sign-off is recorded (name, role, date) in the document or a linked register.

## Examples

````markdown
## AI Tool Data Handling (policy excerpt)

| Data classification | Approved tools | Permitted use | Prohibited |
|---|---|---|---|
| Public | approved general assistants | drafting, summarizing, brainstorming | none |
| Internal | enterprise-tenant assistants only | drafting with redaction of client names | pasting raw client records |
| Confidential | approved enterprise instances, no training on inputs | summarization via secure gateway | uploading documents to consumer tools |
| Restricted | dedicated in-house models only | task-specific processing | any external API, any training use |

## Consequential output verification

- Code changes proposed by an AI pair-programmer require a human reviewer
  before merge; the reviewer owns the change as if they wrote it.
- Customer-facing messages generated with AI assistance require a human
  approval step in the sending workflow before dispatch.
- Any AI-produced figure used in a financial report is recomputed by the
  reporting pipeline before publication.

## Exceptions

Exceptions are requested in the exceptions register, are time-boxed to 90
days, and require the data owner plus the security lead to approve.
````
