---
name: prompt-versioning-manager
description: "Track, A/B test, and roll back prompt templates with semantic versioning, change logs, and measured release gates. Use this skill when asked to version prompts like code, run a prompt A/B test, roll back a bad prompt release, or manage a library of prompts across environments."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [prompt-versioning, ab-testing, rollback, change-management, prompt-library]
related: [llmops-production/llm-evaluation-harness, prompt-engineering/prompt-versioning-system, prompt-engineering/prompt-template-library]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Prompt Versioning Manager

## When To Use

- Prompts are edited in production without history and changes break behavior.
- A prompt change needs a measured A/B test before full rollout.
- A bad prompt release must roll back within minutes.
- Multiple environments (dev, staging, prod) drift apart on prompt content.
- An audit needs to know which prompt version generated a given output.

## Workflow

1. Store prompts as versioned files (or registry entries) — never inline strings in application code.
2. Semantic-version every prompt: major for behavior-changing edits, minor for additive slots, patch for wording fixes.
3. Require a changelog entry per version: what changed, why, and the expected effect.
4. Bind every prompt version to an eval run; the gate blocks release on regression.
5. Tag generations with the prompt version (and model version) in logs so outputs are traceable.
6. A/B new versions: split traffic, run for a fixed window or sample size, and compare on the eval metrics plus guardrail rates.
7. Promote on significance, not on a good first hour; pre-register the decision rule.
8. Roll back by repinning the previous version — rollback is a config change, not an edit war.
9. Distribute versions to environments through the same promotion path; no direct prod edits.
10. Review the prompt registry monthly: retire unused versions, document the live set.

## Inputs

- The prompt library (templates, slots, defaults) and its current ad-hoc state.
- The eval suite and its release thresholds.
- Traffic volumes and the minimum detectable effect for A/B decisions.
- Environment topology and promotion rules.

## Outputs

- A versioned prompt registry with changelogs and eval bindings.
- An A/B test runner configuration with pre-registered decision rules.
- A rollback procedure that repins versions without code deploys.
- Log-tagging conventions linking outputs to prompt versions.

## Key Rules

- A prompt version without a changelog entry does not exist.
- Prod never serves an unversioned or unbound prompt.
- A/B decision rules are written before the test starts.
- Rollback is always available and rehearsed; if it takes code, it is not a rollback.
- Every logged generation carries prompt version and model version.
- Behavior-changing edits bump major even when the diff is one line.
- The registry is the single source of truth; copies in code are deleted on sight.
- Retired versions are archived with their eval history, not deleted.

## Examples

```yaml
# Prompt registry entry with semantic versioning and eval binding.
id: support-triage
version: 2.1.0
status: production
changelog:
  - version: 2.1.0
    date: "2026-12-01"
    change: "added urgency slot for escalation cases"
    type: minor
  - version: 2.0.0
    date: "2026-10-14"
    change: "rewrote classification instructions; output schema unchanged"
    type: major
  - version: 1.3.2
    date: "2026-09-02"
    change: "fixed typo in greeting"
    type: patch
bindings:
  model: "assistant-v4"
  eval_suite: "triage-evals@2026-11"
  eval_gate:
    primary_metric: judge_helpfulness
    min_delta_vs_current: 0.0
    guardrails:
      - metric: unsafe_rate
        max_value: 0.005
ab_test:
  decision_rule: "promote if helpfulness gain >= +1.0 point with 95% CI excluding 0"
  min_sample_per_arm: 2000
  max_duration_days: 10
environments:
  dev: 2.2.0-rc1
  staging: 2.1.0
  production: 2.1.0
rollback:
  previous_production: 2.0.0
  procedure: "repin production to previous_production in the registry"
```
