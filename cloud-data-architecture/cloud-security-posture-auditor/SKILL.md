---
name: cloud-security-posture-auditor
description: "Audit cloud data storage configurations for public access, encryption, and least-privilege IAM with prioritized remediation. Use this skill when asked to audit cloud storage security, find publicly exposed buckets, review IAM policies for data access, check encryption configurations, or prepare for a cloud security review."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [cloud-security, posture-management, iam-audit, encryption, public-exposure]
related: [ai-security-compliance/ai-access-control-designer, cloud-data-architecture/infrastructure-as-code-reviewer, ethics-compliance/gdpr-data-protection-assessor]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Cloud Security Posture Auditor

## When To Use

- Cloud storage buckets and databases need a security posture audit.
- Public exposure, encryption, and IAM must be verified systematically.
- A compliance review (SOC 2, internal) requires posture evidence.
- IAM policies around data have grown unmanageable and need review.
- Misconfiguration incidents demand a prevention plan, not just a fix.

## Workflow

1. Enumerate the data stores: buckets, databases, warehouses, and queues with their configurations.
2. Check public exposure: public access blocks, presigned URL policies, and cross-account grants.
3. Verify encryption: at rest (with customer-managed keys where required), in transit (TLS enforcement), and key rotation.
4. Audit IAM for data access: who can read, who can write, and which paths violate least privilege.
5. Check network exposure: security groups, VPC endpoints, and public subnets for data services.
6. Review logging: data-access logs enabled, retained, and actually monitored.
7. Map findings to severity: exposed PII first, then encryption gaps, then IAM sprawl.
8. Write remediation per finding with the exact configuration change and its owner.
9. Add guardrails so fixes persist: policy-as-code checks in CI and preventive controls on the organization.
10. Re-audit on a schedule and after every infrastructure change; posture decays by default.

## Inputs

- Cloud account access (read-only audit role is enough).
- The data classification scheme and where sensitive data lives.
- Compliance requirements driving the audit.
- The IaC state (to add guardrails at the source).

## Outputs

- A posture report: exposure, encryption, IAM, network, and logging findings by severity.
- Remediation steps with exact configuration changes and owners.
- Guardrail configurations: policy-as-code checks in CI.
- A re-audit schedule tied to infrastructure changes.

## Key Rules

- Publicly readable sensitive data is the top severity, always; nothing outranks it.
- IAM audit follows the data: enumerate who reaches each store through every policy path.
- Encryption findings state key type, rotation, and who manages the keys.
- Every finding has an exact remediation and a named owner.
- Guardrails land in CI so the same misconfiguration cannot ship twice.
- Audits use read-only access; the audit itself must be safe.
- Posture re-audits after infrastructure changes, not only on calendars.
- Findings are written for engineers: the config, the risk, the fix — not policy prose.

## Examples

```python
"""Posture checks for cloud data stores.

The checks are pure functions over configuration snapshots so they
run in CI against planned changes, not only live infrastructure.
"""

from dataclasses import dataclass


@dataclass
class BucketConfig:
    Name: str
    PublicAccessBlocked: bool
    Encryption: str            # "none", "sse-s3", "sse-kms"
    KmsRotationDays: int = 0
    AccessLogging: bool = False
    Tags: dict = None


def CheckPublicExposure(bucket: BucketConfig) -> dict:
    # Public access block is binary; anything less is exposed.
    return {
        "store": bucket.Name,
        "check": "public_exposure",
        "status": "pass" if (bucket.PublicAccessBlocked) else "critical",
        "remediation": None if (bucket.PublicAccessBlocked) else "enable the account-level public access block",
    }


def CheckEncryption(bucket: BucketConfig, requiresKms: bool) -> dict:
    # Encryption at rest; KMS with rotation where the data class demands it.
    if (bucket.Encryption == "none"):
        status, fix = "critical", "enable encryption at rest"
    elif (requiresKms and bucket.Encryption != "sse-kms"):
        status, fix = "high", "move to customer-managed KMS keys"
    elif (bucket.Encryption == "sse-kms" and 0 < bucket.KmsRotationDays > 365):
        status, fix = "medium", "enable annual key rotation"
    else:
        status, fix = "pass", None
    return {"store": bucket.Name, "check": "encryption", "status": status, "remediation": fix}


def CheckIamLeastPrivilege(policyStatements: list, dataStoreArn: str) -> list:
    # Flag wildcard actions and principals on data stores.
    findings = []
    for statement in policyStatements:
        if (statement.get("Effect") != "Allow"):
            continue
        actions = statement.get("Action", [])
        resources = statement.get("Resource", [])
        if ("*" in actions or "s3:*" in actions):
            if (dataStoreArn in resources or "*" in resources):
                findings.append({"check": "iam_wildcard_action", "statement": statement.get("Sid", ""), "status": "high"})
        if ("*" in statement.get("Principal", {}) if isinstance(statement.get("Principal"), dict) else False):
            findings.append({"check": "iam_wildcard_principal", "statement": statement.get("Sid", ""), "status": "critical"})
    return findings


def AuditReport(buckets: list, kmsRequired: bool) -> list:
    # Run every check and return findings sorted by severity.
    severityOrder = {"critical": 0, "high": 1, "medium": 2, "pass": 3}
    findings = []
    for bucket in buckets:
        findings.append(CheckPublicExposure(bucket))
        findings.append(CheckEncryption(bucket, kmsRequired))
        if (not bucket.AccessLogging):
            findings.append({"store": bucket.Name, "check": "access_logging", "status": "medium",
                             "remediation": "enable data-access logging with retention"})
    return sorted(findings, key=lambda f: severityOrder.get(f["status"], 4))
```
