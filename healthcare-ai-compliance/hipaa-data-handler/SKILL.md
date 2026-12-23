---
name: hipaa-data-handler
description: "Implement HIPAA-compliant data handling for healthcare applications: PHI identification, de-identification standards (Safe Harbor and Expert Determination), access controls, and audit logging. Use this skill when asked to handle PHI safely, de-identify health records, design HIPAA-compliant pipelines, or prepare a healthcare data system for a compliance review."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: healthcare-ai-compliance
tags: [hipaa, phi, de-identification, safe-harbor, audit-logging]
related: [data-engineering/data-anonymizer, ethics-compliance/gdpr-data-protection-assessor, cloud-data-architecture/cloud-security-posture-auditor]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# HIPAA Data Handler

## When To Use

- A system processes protected health information (PHI) and must comply with HIPAA.
- Health records need de-identification for research or analytics.
- PHI access controls and audit trails need implementing.
- A compliance review requires evidence of safeguards.
- A pipeline moves health data between systems and needs a safeguards design.

## Workflow

1. Classify the data first: identify all 18 HIPAA identifier categories in the dataset, field by field.
2. Choose the compliance path per use case: treatment (minimum necessary), payment, operations, or a permitted secondary use with de-identification.
3. De-identify using Safe Harbor (remove all 18 identifier types) or Expert Determination (statistical justification) — document which and why.
4. Handle dates carefully: Safe Harbor permits only year; ages over 89 aggregate to '90+'.
5. Implement access control by role: minimum necessary access, with break-glass emergency access that alerts.
6. Log every PHI access: who, what record, when, and why — the audit trail is the compliance spine.
7. Encrypt in transit and at rest; key management separate from the data store.
8. Apply retention and disposal schedules per policy: disposal is logged like access.
9. Validate de-identification: re-identification risk checks and identifier-pattern scans on outputs.
10. Document everything for the auditor: the classification, the path chosen, the safeguards, and the evidence.

## Inputs

- The dataset or system handling health information.
- The intended use of the data (treatment, operations, research).
- Organizational HIPAA policies and the appointed privacy officer.
- System architecture and access patterns.

## Outputs

- A PHI classification map with the 18 identifier categories per field.
- A de-identification implementation (Safe Harbor or Expert Determination) with validation.
- Access controls with minimum-necessary roles and break-glass alerting.
- An audit-trail design covering access, disclosure, and disposal.

## Key Rules

- The 18 identifier categories are enumerated per field before any processing; unknown fields are treated as PHI.
- Safe Harbor removes all identifiers, including date granularity finer than year and ZIP beyond 3 digits (with the population rules).
- Ages over 89 aggregate; every element of the rule is applied, not just the famous ones.
- Access follows minimum necessary; broad access needs documented justification.
- Every PHI access logs who, what, when, and why — audit gaps are compliance failures.
- Break-glass access works instantly but pages the privacy officer.
- De-identified outputs are re-scanned for identifier patterns before release.
- Disposal is logged with the same rigor as access.

## Examples

```python
"""Safe Harbor de-identification for health records.

The 18 HIPAA identifier categories applied field by field, with
date coarsening and the over-89 aggregation rule.
"""

import re


SAFE_HARBOR_PATTERNS = {
    "names": [re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b")],
    "phones": [re.compile(r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b")],
    "emails": [re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")],
    "ssn": [re.compile(r"\b\d{3}-\d{2}-\d{4}\b")],
    "mrn": [re.compile(r"\bMRN[-: ]?\d{5,}\b", re.IGNORECASE)],
    "urls": [re.compile(r"https?://\S+")],
    "ip": [re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")],
}


def CoarsenDate(isoDate: str) -> str:
    # Safe Harbor permits year only.
    return isoDate[:4] if (len(isoDate) >= 4) else None


def AggregateAge(age: int) -> int:
    # Ages over 89 aggregate to 90+.
    return min(age, 90)


def SafeHarborRecord(record: dict, fieldMap: dict) -> dict:
    # fieldMap declares the semantic type of each field.
    out = {}
    for field, value in record.items():
        semantic = fieldMap.get(field, "unknown-treat-as-phi")
        if (semantic == "drop"):
            continue                                    # names, MRNs, contacts
        if (semantic == "date"):
            out[field] = CoarsenDate(value)
        elif (semantic == "age"):
            out[field] = AggregateAge(value)
        elif (semantic == "zip"):
            out[field] = value[:3] if (len(value) == 5 and value[3:] != "00") else "000"
        elif (semantic == "keep"):
            out[field] = value
    return out


def ResidualIdentifierScan(text: str) -> list:
    # Validation pass: any surviving pattern blocks the release.
    findings = []
    for category, patterns in SAFE_HARBOR_PATTERNS.items():
        for pattern in patterns:
            if (pattern.search(text or "")):
                findings.append(category)
    return findings
```

## References

- HHS HIPAA guidance for professionals — https://www.hhs.gov/hipaa/for-professionals/index.html
