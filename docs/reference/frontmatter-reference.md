
# Frontmatter reference

```{admonition} TL;DR
The complete YAML frontmatter schema every `SKILL.md` carries — every field, its type, whether the linter requires it, and a real example. The linter (`scripts/LintSkills.py`) enforces this table; the authoring guide explains how to write the values.
```
## The schema
| Field | Type | Required | Example | Notes |
| --- | --- | --- | --- | --- |
| `name` | string | ✔ | `hyperparameter-tuner` | Must equal the skill's folder name (enforced by `CheckRepo.py`). |
| `description` | string | ✔ | `Apply Optuna TPE…` | States WHEN to use the skill; the maestro matches on it. |
| `metadata.author` | string | ✔ | `Hossam Magdy Balaha` | — |
| `metadata.version` | string | ✔ | `"1.0"` | Per-skill semver, quoted. |
| `metadata.theme` | string | ✔ | `ml-engineering` | Must equal the parent theme folder. |
| `tags` | list | ✔ | `[optuna, bayesian, tuning]` | Lowercase, hyphenated; feed the search index. |
| `related` | list | ✔ | `[ml-engineering/learning-rate-finder]` | Full `theme/skill` paths; they build the chain graph. |
| `prerequisites` | list | ✔ | `[]` | Skills the agent should load first. |
| `outputs` | list | ✔ | `[markdown, json]` | Artifact types the skill produces. |
| `difficulty` | string | ✖ | `intermediate` | `beginner` · `intermediate` · `advanced`; feeds the site filter. |
| `estimated_tokens` | integer | ✖ | `910` | Order-of-magnitude context budget (±30%). |
| `permissions` | list of dicts | ✔ | `[{read_files: true, network: false, …}]` | Exactly one mapping; the four keys below. |
| `language` | string | ✔ | `en` | ISO code; `ar`/`zh` companions exist for some skills. |
| `last_reviewed` | date | ✖ | `2026-11-02` | — |
| `verified_against` | list | ✖ | `[]` | Tool/version pairs the skill was checked against. |
## The permission keys
| Key | Meaning | Counted skills granting it |
| --- | --- | --- |
| `read_files` | The workflow reads files the user provides. | 376 |
| `write_files` | The workflow writes output files. | counted by `GenerateCharts.py` |
| `network` | The workflow calls external services (Crossref, APIs). | counted by `GenerateCharts.py` |
| `execute_code` | The workflow runs code in the user's environment. | counted by `GenerateCharts.py` |

```{image} ../_static/chart-permissions.svg
:alt: A horizontal bar chart of how many skills grant each permission key, counted from skills.yaml.
:width: 100%
```
## The body contract
| Section | Required | Contents |
| --- | --- | --- |
| `## When To Use` | ✔ | Trigger conditions in the user's words. |
| `## Workflow` | ✔ | A numbered list; every step concrete. |
| `## Inputs` | ✔ | What the skill needs (files, parameters, context). |
| `## Outputs` | ✔ | The artifacts it produces. |
| `## Key Rules` | ✔ | The non-negotiables (style, safety, verification). |
| `## Examples` | ✔ | Fenced code or worked input/output pairs. |
| `## References` | optional | Authoritative sources; no skill currently ships one. |
Body length: 80–320 lines (target 80–180; the coding-conventions enforcer is the documented exception).
## A complete example

````
---
name: hyperparameter-tuner
description: Bayesian hyperparameter search with Optuna TPE and pruning.
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ml-engineering
tags: [optuna, bayesian, tuning]
related: [ml-engineering/learning-rate-finder]
prerequisites: []
outputs: [markdown, json]
difficulty: intermediate
estimated_tokens: 910
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
---

# Hyperparameter Tuner

## When To Use
…
````
