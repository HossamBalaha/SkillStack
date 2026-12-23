# 🏥 Healthcare AI Compliance

> Healthcare-specific AI work: HIPAA-compliant data handling, DICOM imaging pipelines, clinical NLP with negation handling, and FDA SaMD documentation.
> This theme contains **4 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `healthcare-ai-compliance/` theme holds 4 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`clinical-nlp-processor`](clinical-nlp-processor/SKILL.md) | Process clinical text — notes, discharge summaries, reports — with medical entity extraction, negation and temporality handling, and terminology mapping to standard code systems | advanced | `clinical-nlp`, `medical-entities`, `negation-detection`, `terminology-mapping` | `hipaa-data-handler`, `text-preprocessor` |
| 2 | [`dicom-image-processor`](dicom-image-processor/SKILL.md) | Process DICOM medical imaging data correctly: tag handling, windowing, pixel value transforms, and de-identification of identifying metadata | advanced | `dicom`, `medical-imaging`, `windowing`, `metadata-de-identification` | `hipaa-data-handler`, `reproducible-experiment-runner` |
| 3 | [`fda-samd-documenter`](fda-samd-documenter/SKILL.md) | Prepare documentation for FDA Software as a Medical Device (SaMD) submissions: intended use statements, risk management files per IEC 62304, clinical evaluation, and design history | advanced | `samd`, `fda`, `iec-62304`, `risk-management` | `ai-compliance-mapper`, `data-observability-setup` |
| 4 | [`hipaa-data-handler`](hipaa-data-handler/SKILL.md) | Implement HIPAA-compliant data handling for healthcare applications: PHI identification, de-identification standards (Safe Harbor and Expert Determination), access controls, and audit logging | advanced | `hipaa`, `phi`, `de-identification`, `safe-harbor` | `data-anonymizer`, `gdpr-data-protection-assessor` |

## Difficulty Breakdown

Across **4** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 0 skill(s)
- **Advanced** — 4 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`hipaa-data-handler` → `dicom-image-processor` → `clinical-nlp-processor`**

## Back to Master

← [Back to SkillStack README](../README.md)
