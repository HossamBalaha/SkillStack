---
name: ai-compliance-mapper
description: "Map an AI system's technical controls to the EU AI Act, NIST AI RMF, and ISO/IEC 42001 requirements and produce a readiness assessment. Use this skill when asked to check AI system compliance, map controls to the AI Act's risk tiers, build a NIST AI RMF profile, or prepare ISO/IEC 42001 evidence for an AI management system audit."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [eu-ai-act, nist-airmf, iso-42001, compliance-mapping, ai-governance]
related: [ai-security-compliance/ai-security-policy-writer, ethics-compliance/ai-impact-assessment, ai-security-compliance/ai-bias-fairness-auditor]
prerequisites: []
outputs: [markdown, yaml]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# AI Compliance Mapper

## When To Use

- An AI system must be assessed against the EU AI Act's risk classifications.
- A NIST AI RMF profile or ISO/IEC 42001 evidence pack is needed for an audit.
- A customer or regulator asks which controls map to which requirements.
- A gap analysis of the AI governance program is requested.
- A product launch requires a documented compliance readiness review.

## Workflow

1. Describe the system: purpose, users, autonomy level, and data categories processed.
2. Classify the EU AI Act risk tier (prohibited, high, limited, minimal) with the reasoning recorded.
3. For high-risk systems, enumerate the Act's requirements: risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy, robustness.
4. Map NIST AI RMF functions (Govern, Map, Measure, Manage) to the program's actual activities.
5. Map ISO/IEC 42001 clauses to the management-system evidence available (policy, roles, audits, improvement records).
6. For each requirement, record the control, its evidence artifact, and its status: met, partial, or gap.
7. Score readiness per framework; never average across frameworks into one number.
8. Write the gap remediation plan with owners and dates for every partial or gap row.
9. Cross-link evidence artifacts by path so an auditor can trace requirement to proof.
10. Re-assess when the system's purpose, data, or autonomy changes; the mapping is versioned with the system.

## Inputs

- System documentation: purpose, architecture, data flows, human oversight design.
- Existing policies, audits, model evaluations, and logging capabilities.
- The target frameworks and any jurisdiction-specific requirements.
- The organization's risk appetite statement.

## Outputs

- A requirement-to-control mapping table per framework with statuses.
- An EU AI Act risk-tier determination with recorded reasoning.
- A gap remediation plan with owners and dates.
- An evidence index linking each control to its artifact.

## Key Rules

- Risk-tier classification records its reasoning; a tier without rationale fails audit review.
- Statuses are met/partial/gap only; 'mostly compliant' is not a status.
- Frameworks are reported separately — their scopes and maturity models differ.
- Every 'met' status points to a specific, dated artifact.
- Human oversight is mapped as a designed control (who, when, with what authority), not a slogan.
- Data governance mapping covers provenance, consent basis, and bias evaluation together.
- The mapping carries a version bound to the system description it assessed.
- Jurisdiction differences are flagged: what satisfies one framework may not satisfy another.

## Examples

```yaml
# Compliance mapping fragment: EU AI Act high-risk requirements.
system: loan-credit-scoring-assistant
assessment_version: "1.0"
eu_ai_act:
  risk_tier: high
  tier_reasoning: "creditworthiness scoring of natural persons"
  requirements:
    - id: risk-management-system
      control: "quarterly threat model + incident playbooks (see ai-security theme)"
      evidence: "threat-model v3, playbook set v2"
      status: met
    - id: data-governance
      control: "dataset cards, bias audit, provenance tracking"
      evidence: "bias-audit 2026-11; dataset cards for all training sets"
      status: partial
      gap: "provenance for vendor-provided features is incomplete"
    - id: logging
      control: "automatic event logging of model decisions"
      evidence: "gateway logs, 90-day retention"
      status: met
    - id: human-oversight
      control: "loan officer reviews every rejection; override authority documented"
      evidence: "ops runbook section 4; rejection review UI audit trail"
      status: met
nist_ai_rmf:
  govern: "AI policy published; roles assigned"
  map: "system context documented; this assessment"
  measure: "bias audit, robustness benchmarks, fairness thresholds"
  manage: "incident playbooks; gap remediation tracked to closure"
iso_42001:
  clause_4: "context of the AI management system documented"
  clause_5: "leadership commitment and AI policy in place"
  clause_9: "internal audit scheduled; first cycle complete"
```

## References

- NIST AI RMF — https://www.nist.gov/itl/ai-risk-management-framework
- EU AI Act explorer — https://artificialintelligenceact.eu/
