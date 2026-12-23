# ⚖️ Legal Tech AI

> Legal work with verification: contract clause extraction with provenance, defensible e-discovery TAR workflows, and citation checking that catches hallucinations.
> This theme contains **3 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `legal-tech-ai/` theme holds 3 independent skills. Skills are loaded on demand: the maestro routes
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
| 1 | [`contract-clause-extractor`](contract-clause-extractor/SKILL.md) | Extract and classify clauses from legal contracts — termination, liability, indemnification, payment — with defined obligations, parties, and dates, plus confidence-flagged review workflows | advanced | `contract-analysis`, `clause-extraction`, `obligations`, `document-ai` | `ediscovery-document-reviewer`, `factuality-checker` |
| 2 | [`ediscovery-document-reviewer`](ediscovery-document-reviewer/SKILL.md) | Design technology-assisted review (TAR) workflows for e-discovery: privilege detection, responsiveness classification, and defensible sampling with documented metrics | advanced | `e-discovery`, `tar`, `predictive-coding`, `privilege-review` | `contract-clause-extractor`, `evaluation-harness-builder` |
| 3 | [`legal-citation-verifier`](legal-citation-verifier/SKILL.md) | Verify legal citations: case existence, precedent status (good law versus overturned), reporter and pin cites, and quotation accuracy against source opinions | advanced | `citation-verification`, `good-law`, `pin-cites`, `quotations` | `doi-verifier`, `ediscovery-document-reviewer` |

## Difficulty Breakdown

Across **3** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 0 skill(s)
- **Advanced** — 3 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`contract-clause-extractor` → `ediscovery-document-reviewer`**
- **`contract-clause-extractor` → `legal-citation-verifier`**

## Back to Master

← [Back to SkillStack README](../README.md)
