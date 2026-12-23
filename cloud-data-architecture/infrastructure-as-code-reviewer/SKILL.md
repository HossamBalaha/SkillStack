---
name: infrastructure-as-code-reviewer
description: "Audit Terraform and Pulumi code for cloud data infrastructure against best practices: state management, module design, security defaults, and cost visibility. Use this skill when asked to review Terraform code, audit IaC for a data platform, design module structure, secure remote state, or add policy-as-code guardrails to infrastructure changes."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [infrastructure-as-code, terraform, code-review, policy-as-code, state-management]
related: [cloud-data-architecture/cloud-security-posture-auditor, devops/terraform-module-author, llmops-production/llm-infrastructure-provisioner]
prerequisites: []
outputs: [python, hcl, markdown]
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

# Infrastructure as Code Reviewer

## When To Use

- Terraform or Pulumi code for data infrastructure needs review.
- Module design, state management, or security defaults need auditing.
- Policy-as-code guardrails must catch issues before apply.
- IaC has drifted from the live infrastructure.
- Cost visibility is required in infrastructure changes.

## Workflow

1. Review state management first: remote state, locking, encryption, and access control on the state bucket.
2. Audit module design: one responsibility per module, versioned, with typed variables and no hardcoded environment values.
3. Check security defaults: encryption on by default, no public exposure, least-privilege IAM, and no secrets in code.
4. Run policy-as-code checks: tagging enforcement, allowed regions, encryption requirements, and cost estimation in the plan.
5. Verify drift: planned changes are compared against live state; unexplained drift is a finding, not an annoyance.
6. Review the variable surface: inputs validated, sensitive values marked, and defaults safe.
7. Check the lifecycle rules: prevent_destroy on stateful resources, and explicit create-before-destroy where needed.
8. Estimate cost in CI: every plan carries a cost delta; surprise bills are review failures.
9. Test with a destructive eye: what happens on destroy, on variable typos, and on module version bumps.
10. Write findings with the exact fix as a patch suggestion, not as prose.

## Inputs

- The IaC repository: modules, stacks, and state configuration.
- The organization's infrastructure standards.
- Live infrastructure access for drift verification.
- Policy requirements (tags, encryption, regions).

## Outputs

- A review report: findings by severity with patch-suggested fixes.
- Policy-as-code rules wired into the plan phase.
- Drift findings with their explanations.
- Cost-delta reporting in CI for every plan.

## Key Rules

- State security is reviewed before resource security; a leaked state file leaks every secret it holds.
- Every finding ships as a suggested patch; prose-only findings rot in issue trackers.
- Encryption, tagging, and least privilege are defaults, not opt-ins.
- Cost estimation runs on every plan; a change without a cost delta is not approved.
- prevent_destroy on stateful data resources unless deletion is explicitly designed.
- Sensitive variables are marked; secrets in code are an automatic reject.
- Drift is explained or fixed; shrugged-off drift becomes unmanageable.
- Modules are versioned; cross-environment edits through shared modules ship together.

## Examples

```python
"""Static IaC review checks for Terraform-style HCL.

The checks parse a lightweight resource model and verify state
security, tagging, encryption, and lifecycle rules.
"""

import re


def CheckStateConfig(files: dict) -> list:
    # Remote state with locking and encryption, or bust.
    findings = []
    backend = "\n".join(files.values())
    if ("backend" not in backend):
        findings.append({"severity": "critical", "issue": "no remote backend; local state on laptops"})
    for required in ("lock", "encrypt"):
        if (required not in backend):
            findings.append({"severity": "high", "issue": f"backend missing {required} = true"})
    return findings


def CheckResourceDefaults(source: str) -> list:
    # Encryption, tagging, and public exposure defaults.
    findings = []
    if (re.search(r'resource\s+"aws_s3_bucket"\s+"\w+', source)):
        if ("server_side_encryption_configuration" not in source):
            findings.append({"severity": "high", "issue": "S3 bucket without encryption configuration"})
        if ("aws_s3_bucket_public_access_block" not in source):
            findings.append({"severity": "critical", "issue": "S3 bucket without public access block"})
    if (re.search(r'resource\s+"aws_(db|redshift|msk)\w*', source)):
        if ("storage_encrypted" not in source):
            findings.append({"severity": "high", "issue": "data service without storage_encrypted = true"})
    return findings


def CheckLifecycle(source: str) -> list:
    # Stateful resources need prevent_destroy.
    findings = []
    for match in re.finditer(r'resource\s+"(aws_s3_bucket|aws_rds_cluster|aws_dynamodb_table)"\s+"(\w+)', source):
        resourceType, name = match.group(1), match.group(2)
        if ("prevent_destroy" not in source):
            findings.append({"severity": "medium",
                             "issue": f"{resourceType}.{name} lacks lifecycle prevent_destroy"})
    return findings


def ReviewVerdict(findings: list) -> str:
    # Critical findings block the merge.
    if (any(f["severity"] == "critical" for f in findings)):
        return "block"
    if (any(f["severity"] == "high" for f in findings)):
        return "request-changes"
    return "approve"
```
