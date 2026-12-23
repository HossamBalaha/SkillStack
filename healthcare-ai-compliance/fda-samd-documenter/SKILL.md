---
name: fda-samd-documenter
description: "Prepare documentation for FDA Software as a Medical Device (SaMD) submissions: intended use statements, risk management files per IEC 62304, clinical evaluation, and design history. Use this skill when asked to document software as a medical device, prepare FDA pre-submission materials, write an intended use statement, or build the IEC 62304 documentation set."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: healthcare-ai-compliance
tags: [samd, fda, iec-62304, risk-management, regulatory-submission]
related: [ai-security-compliance/ai-compliance-mapper, cloud-data-architecture/data-observability-setup, healthcare-ai-compliance/hipaa-data-handler]
prerequisites: []
outputs: [markdown, yaml]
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

# FDA SaMD Documenter

## When To Use

- Software qualifies or may qualify as a medical device (SaMD) and needs FDA documentation.
- An intended use statement needs writing precisely.
- The IEC 62304 software lifecycle documentation set must be assembled.
- Risk management per ISO 14971 needs a file.
- A pre-submission (Q-Sub) meeting needs preparing.

## Workflow

1. Determine the device classification first: the intended use and indications drive the class (I, II, III); everything downstream depends on it.
2. Write the intended use statement precisely: what the software does, for whom, in what clinical context — scope creep here is a regulatory trap.
3. Build the software lifecycle documentation per IEC 62304: development plan, requirements, architecture, unit and integration verification, and release records — with the safety class determining the depth.
4. Establish risk management per ISO 14971: hazards, harms, severity-probability scoring, and mitigations traced to implementation and verification.
5. Define software safety classification (A, B, C) with the rationale; the class sets the documentation rigor.
6. Prepare the clinical evaluation: the evidence that the software achieves its intended use in the claimed context.
7. Document the verification and validation: test protocols, results, and traceability from requirements through risks.
8. Assemble the design history file structure: decisions and their rationale, versioned and traceable.
9. Plan the pre-submission: the specific questions for the FDA, with the context that makes them answerable.
10. Maintain everything as living documents: post-market changes are re-evaluated against the same frameworks.

## Inputs

- The software's function and clinical context.
- Existing development documentation and quality processes.
- Risk information and known failure modes.
- The regulatory strategy and target submission type.

## Outputs

- A device classification rationale with the intended use statement.
- The IEC 62304 documentation set matching the safety class.
- An ISO 14971 risk management file with traceable mitigations.
- A pre-submission question set with supporting context.

## Key Rules

- The intended use statement is precise about what, who, and clinical context — ambitious language here becomes the review's crosshairs.
- Safety classification (A/B/C) is documented with rationale; it sets the depth of everything downstream.
- Every identified risk traces to a mitigation, and every mitigation traces to verification evidence.
- Requirements, risks, and tests are traceable in both directions — orphan requirements and untraceable tests fail audits.
- Clinical evaluation claims are supported by evidence the submission actually contains.
- The design history file records decisions with rationale, not just outcomes.
- Documentation is living: post-market changes re-enter the same frameworks.
- Regulatory language avoids marketing superlatives; the document is read by reviewers, not customers.

## Examples

```yaml
# SaMD documentation set map (IEC 62304 + ISO 14971 aligned).
device:
  name: "DiabeticRetinopathyScreening-AI"
  classification_rationale: >
    Software that provides diagnostic information from image analysis:
    Class II per 21 CFR 892.2070 (radiological image software);
    rationale documented with predicate comparison.
  software_safety_class: "C"        # death or serious deterioration possible
  rationale: "false negative leads to untreated disease progression"

intended_use:
  statement: >
    Computer-aided detection software that analyzes retinal fundus
    images to flag suspected diabetic retinopathy for review by
    a qualified clinician. It is not an autonomous diagnostic device.
  user: "qualified clinicians performing DR screening"
  clinical_context: "screening programs with confirmatory examination"
  exclusions: "not for autonomous diagnosis; not for non-diabetic pathology"

lifecycle_documents:               # IEC 62304, class C depth
  - software_development_plan
  - software_requirements          # with risk-linked traceability
  - software_architecture
  - unit_verification
  - integration_and_system_testing
  - release_records

risk_management:                    # ISO 14971
  file: risk-management-file-v4
  top_risks:
    - id: R-001
      hazard: "false negative"
      harm: "delayed treatment, vision loss"
      severity: "catastrophic"
      mitigations: ["sensitivity target >= 0.95", "clinician review required", "image quality gate"]
      verification: "validation-study-v3, image-quality-gate-tests"
    - id: R-002
      hazard: "false positive"
      harm: "unnecessary follow-up procedures"
      severity: "minor"
      mitigations: ["specificity target", "report wording review"]
      verification: "validation-study-v3"

traceability:
  requirements_to_risks: "requirements-matrix.xlsx"
  risks_to_tests: "risk-verification-matrix.xlsx"
  coverage_rule: "no orphan requirements; no unverified risks"

pre_submission_questions:
  - "Is the classification rationale and predicate acceptable?"
  - "Is the clinical evidence plan adequate for the intended use?"
  - "What post-market performance data does FDA expect?"
```

## References

- FDA Software as a Medical Device (SaMD) — https://www.fda.gov/medical-devices/software-medical-device-samd
