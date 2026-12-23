# 💳 Fintech AI Security

> Financial AI that meets its regulators: backtesting without bias, fraud detection economics, PCI DSS scope control, and explainable credit scoring.
> This theme contains **4 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `fintech-ai-security/` theme holds 4 independent skills. Skills are loaded on demand: the maestro routes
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
| 1 | [`algorithmic-trading-backtester`](algorithmic-trading-backtester/SKILL.md) | Build event-driven backtesting systems for algorithmic trading strategies with realistic fill modeling, look-ahead bias prevention, and walk-forward validation | advanced | `backtesting`, `event-driven`, `look-ahead-bias`, `transaction-costs` | `ab-testing-statistician`, `reproducible-experiment-runner` |
| 2 | [`explainable-credit-scoring-modeler`](explainable-credit-scoring-modeler/SKILL.md) | Build credit scoring models with regulatory-grade explainability: adverse action reasons, monotonic constraints, disparate impact testing, and scorecard formats | advanced | `credit-scoring`, `adverse-action`, `monotonic-constraints`, `scorecards` | `ai-bias-fairness-auditor`, `model-explainer` |
| 3 | [`fraud-detection-pipeline-designer`](fraud-detection-pipeline-designer/SKILL.md) | Design fraud detection pipelines with real-time scoring, rules plus ML hybrid architectures, label lag handling, and precision-recall economics | advanced | `fraud-detection`, `real-time-scoring`, `hybrid-architecture`, `label-lag` | `explainable-credit-scoring-modeler`, `real-time-feature-engineer` |
| 4 | [`pci-dss-compliance-auditor`](pci-dss-compliance-auditor/SKILL.md) | Audit systems that handle payment card data against PCI DSS requirements: cardholder data environment scoping, encryption, network segmentation, and evidence collection | advanced | `pci-dss`, `cardholder-data`, `cde-scoping`, `encryption` | `cloud-security-posture-auditor`, `frontend-security-hardener` |

## Difficulty Breakdown

Across **4** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 0 skill(s)
- **Advanced** — 4 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`fraud-detection-pipeline-designer` → `explainable-credit-scoring-modeler` → `pci-dss-compliance-auditor`**

## Back to Master

← [Back to SkillStack README](../README.md)
