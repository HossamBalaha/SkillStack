---
name: model-registry-manager
description: "Version, tag, and promote ML and LLM artifacts across staging and production with lineage, approval gates, and rollback. Use this skill when asked to set up a model registry, manage model promotion between environments, track artifact lineage, or implement rollback for deployed models."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [model-registry, versioning, promotion, lineage, rollback]
related: [llmops-production/llm-fine-tuning-pipeline, devops/gitops-deployment-builder, llmops-production/llm-infrastructure-provisioner]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Model Registry Manager

## When To Use

- Models are deployed with no version history or promotion process.
- Staging and production run different artifacts and nobody knows which.
- An audit needs lineage: which data and code produced the deployed model.
- A bad model must roll back in minutes with confidence.
- Multiple artifacts (weights, adapters, prompts) must be versioned together.

## Workflow

1. Define the artifact model: what gets registered (weights, adapters, configs, prompts) and as one deployable unit.
2. Attach lineage at registration: dataset hashes, training config, eval results, and base-model pin.
3. Define the promotion path: registered, staging, canary, production — each with an approval gate.
4. Require evaluation evidence at every gate; a promotion without eval results is rejected.
5. Tag immutable versions; a version's content never changes after registration.
6. Deploy by reference (registry version), never by copying files around.
7. Record rollout state per environment: which version serves which traffic share.
8. Rollback repins to the previous production version and is rehearsed quarterly.
9. Deprecate and archive old versions on a retention schedule; the registry is not a hoard.
10. Audit-log every state change: who, what, when, and the evidence link.

## Inputs

- The artifact types in use and their serving requirements.
- The environments and their promotion rules.
- Approval roles for the gates.
- Retention and audit requirements.

## Outputs

- A registry schema: artifact model, lineage fields, and state machine.
- Promotion workflows with evidence requirements and approvers.
- A rollback procedure with rehearsal schedule.
- An audit log format covering every state transition.

## Key Rules

- Registered versions are immutable; fixes are new versions, never overwrites.
- Promotion requires machine-readable eval evidence attached to the version.
- Deployment references registry versions; untethered artifact copies are defects.
- Lineage includes the base model, dataset hashes, and code commit — the reproducibility triad.
- Rollback is a pin change, tested quarterly in production conditions.
- Every state change audit-logs actor, timestamp, and evidence link.
- Adapters register with their base-model pin; unpinned adapters are rejected.
- Retention deletes archived versions only after their audit window closes.

## Examples

```yaml
# Registry record for one deployable unit.
artifact: support-triage-assistant
version: "3.2.0"
state: production        # registered -> staging -> canary -> production
lineage:
  base_model: "instruct-base-8b@2026-11-01"
  adapter: "adapter:sha256:4b1f9e..."
  prompt_bundle: "support-triage@2.1.0"
  dataset_snapshot: "train-2026-12.jsonl:sha256:9f31c2..."
  training_commit: "a1b2c3d"
evaluation:
  suite: "triage-evals@2026-11"
  results:
    exact_match: 0.86
    judge_correctness: 4.32
  gate: "passed 2026-12-18 by eval-bot"
approvals:
  staging: {"approved_by": "ml-lead", "date": "2026-12-19"}
  canary: {"approved_by": "release-manager", "date": "2026-12-20"}
  production: {"approved_by": "release-manager", "date": "2026-12-21"}
rollout:
  staging: "3.2.0"
  canary: "3.2.0 (10% traffic)"
  production: "3.2.0 (100% since 2026-12-21)"
rollback:
  previous_production: "3.1.4"
  procedure: "repin production to 3.1.4; no redeploy required"
```
