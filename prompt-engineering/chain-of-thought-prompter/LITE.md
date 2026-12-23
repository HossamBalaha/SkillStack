---
name: chain-of-thought-prompter-lite
description: Design chain-of-thought prompts that elicit step-by-step reasoning. Triggers on "zero-shot CoT", "few-shot CoT", "Let's think step by step", "self-consistency sampling", "answer is extraction".
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: prompt-engineering

lite: true
full_version: chain-of-thought-prompter/SKILL.md
language: en
---

# Chain-of-Thought Prompter (Lite)

> Condensed version. Load `chain-of-thought-prompter/SKILL.md` for the full workflow.

Builds zero-shot CoT ("Let's think step by step."), few-shot CoT with worked exemplars, and self-consistency
majority voting — always against a direct-prompt baseline.

## Top 3 Workflow Steps

1. Classify the task (arithmetic, commonsense, symbolic) and choose zero-shot CoT or few-shot CoT with 2-8
   hand-authored exemplars.
2. End every exemplar trace with a machine-parseable answer statement (e.g., `The answer is \boxed{X}`) using the
   same extraction pattern the eval will apply.
3. When latency allows, run self-consistency — sample N=5-40 chains at temperature 0.5-0.7 and take the majority
   answer; report the accuracy lift over a direct-prompt baseline.

## Top 3 Key Rules

1. **Exemplars are shared** — never edit one exemplar to fix a single test case; keep the same answer-extraction
   pattern in exemplars and test cases.
2. **Self-consistency needs temperature ≥ 0.5** — at temperature 0 every sample collapses to the same chain.
3. **Report the baseline** — a CoT lift below 2 points over direct prompting means CoT is the wrong tool for that
   task.
