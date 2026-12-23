---
name: pci-dss-compliance-auditor
description: "Audit systems that handle payment card data against PCI DSS requirements: cardholder data environment scoping, encryption, network segmentation, and evidence collection. Use this skill when asked to prepare for PCI DSS compliance, scope the cardholder data environment, audit card data handling, or document controls for a PCI assessment."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: fintech-ai-security
tags: [pci-dss, cardholder-data, cde-scoping, encryption, compliance-audit]
related: [cloud-data-architecture/cloud-security-posture-auditor, frontend-ui-ux/frontend-security-hardener, fintech-ai-security/fraud-detection-pipeline-designer]
prerequisites: []
outputs: [yaml, python, markdown]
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

# PCI DSS Compliance Auditor

## When To Use

- A system touches payment card data and PCI DSS applies.
- The cardholder data environment (CDE) needs scoping.
- Card data flows need mapping and minimization.
- Controls need auditing against the requirements.
- Evidence must be collected for a PCI assessment.

## Workflow

1. Scope the CDE first: every system that stores, processes, or transmits cardholder data, plus everything connected to them — scoping errors cascade into audit findings.
2. Map the card data flows end to end: entry, storage, transmission, and every copy including logs and screenshots.
3. Minimize before protecting: the cheapest compliance is not storing PANs at all; tokenization and truncation shrink the CDE.
4. Verify encryption everywhere: strong cryptography in transit (TLS) and at rest; keys managed, rotated, and separated from the data.
5. Check network segmentation: the CDE is isolated, and segmentation is TESTED — the assessor will test it too.
6. Audit access controls: unique IDs, MFA for administrative access, and least privilege on card data stores.
7. Verify logging and monitoring: access to card data logged, retained per the requirement, and actually reviewed.
8. Check the physical and payment-page controls: POS devices inventoried; payment pages protected against skimming.
9. Collect the evidence as you audit: configurations, scan results, access reviews — evidence beats claims.
10. Track remediation per finding with owners and dates; unresolved findings carry into the assessment report.

## Inputs

- The system inventory and data flow documentation.
- The payment processing architecture (processors, tokenization).
- Current security controls and their configurations.
- Prior assessment findings if any.

## Outputs

- A scoped CDE map with connected-system dependencies.
- A card data flow inventory with minimization recommendations.
- A requirements-by-control audit matrix with evidence references.
- A remediation plan with owners and dates.

## Key Rules

- Scoping precedes everything: an under-scoped CDE fails the assessment regardless of control quality.
- Data minimization is the first control: what is not stored cannot be breached.
- Segmentation is tested, not asserted — the assessor tests it, so the audit does too.
- Every requirement maps to a control with evidence; a control without evidence is a finding.
- Logs that contain PAN are a breach in waiting; log scrubbing is audited explicitly.
- Encryption keys are managed separately from the data they protect.
- Access to card data is unique, authenticated (MFA for admins), and logged with review.
- Findings carry owners and dates; unresolved items appear in the assessment report as-is.

## Examples

```python
"""PCI DSS audit checks over a system inventory model.

The checks are pure functions over inventory data so they run in
CI against infrastructure-as-code changes.
"""

from dataclasses import dataclass


@dataclass
class SystemInventoryEntry:
    SystemId: str
    StoresPAN: bool
    ProcessesPAN: bool
    TransmitsPAN: bool
    ConnectedTo: list
    EncryptionAtRest: str        # "none", "aes-256", "unknown"
    TlsInTransit: bool
    LogsScrubbedOfPAN: bool      # critical, easy to miss


def ScopeCde(inventory: list) -> dict:
    # The CDE: PAN systems plus everything connected (transitively).
    panSystems = {s.SystemId for s in inventory
                  if (s.StoresPAN or s.ProcessesPAN or s.TransmitsPAN)}
    cde = set(panSystems)
    frontier = list(panSystems)
    byId = {s.SystemId: s for s in inventory}
    while (frontier):
        current = frontier.pop()
        for neighbor in byId.get(current, None).ConnectedTo if (current in byId) else []:
            if (neighbor not in cde):
                cde.add(neighbor)
                frontier.append(neighbor)
    return {"pan_systems": sorted(panSystems), "cde": sorted(cde)}


def CheckEncryption(entry: SystemInventoryEntry) -> dict:
    # Encryption at rest and in transit for anything touching PAN.
    touchesPan = entry.StoresPAN or entry.ProcessesPAN or entry.TransmitsPAN
    if (not touchesPan):
        return {"system": entry.SystemId, "status": "out-of-scope"}
    problems = []
    if (entry.StoresPAN and entry.EncryptionAtRest != "aes-256"):
        problems.append("PAN stored without strong encryption at rest")
    if (entry.TransmitsPAN and not entry.TlsInTransit):
        problems.append("PAN transmitted without TLS")
    if (not entry.LogsScrubbedOfPAN):
        problems.append("logs not verified PAN-free")
    return {"system": entry.SystemId, "status": "fail" if (problems) else "pass",
            "problems": problems}


def MinimizationFindings(inventory: list) -> list:
    # Stored PANs are liabilities; each one needs a justification.
    return [{"system": s.SystemId, "stores_pan": True,
             "recommendation": "tokenize or truncate — shrinking the CDE beats protecting it"}
            for s in inventory if (s.StoresPAN)]


def AuditMatrix(inventory: list, requirements: list) -> list:
    # Requirement -> control -> evidence, with pass/fail per system.
    rows = []
    for requirement in requirements:
        applicable = [s for s in inventory if (requirement["applies_to"](s))]
        passing = sum(1 for s in applicable if (requirement["check"](s)))
        rows.append({"requirement": requirement["id"],
                     "systems_in_scope": len(applicable),
                     "passing": passing,
                     "status": "pass" if (passing == len(applicable)) else "fail"})
    return rows
```

## References

- PCI Security Standards Council — https://www.pcisecuritystandards.org/
