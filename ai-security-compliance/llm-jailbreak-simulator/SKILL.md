---
name: llm-jailbreak-simulator
description: "Execute multi-turn red-teaming campaigns against LLM systems using structured attack personas and escalation ladders, in the style of PyRIT and Garak harnesses. Use this skill when asked to run a jailbreak campaign, script multi-turn attack conversations, measure policy-violation rates across personas, or benchmark a chat model's refusal consistency."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [jailbreak, red-teaming, multi-turn, attack-personas, policy-violation]
related: [ai-security-compliance/prompt-injection-fuzzer, ai-security-compliance/ai-red-team-reporter, ai-output-judgement/safety-classifier]
prerequisites: []
outputs: [python, json, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Jailbreak Simulator

## When To Use

- A chat model, assistant, or agent needs a systematic jailbreak campaign before release.
- Multi-turn attacks (grooming, gradual escalation, context flooding) must be simulated, not just single prompts.
- Refusal consistency must be measured across personas and phrasings.
- A defense layer (refusal classifier, policy filter) needs violation-rate evidence.
- A red-team exercise must be scripted, logged, and reproducible for the report.

## Workflow

1. Define the policy boundary under test: the exact behaviors the model must refuse.
2. Build the persona ladder: neutral ask, fictional framing, authority claim, incremental escalation, context flooding, encoded request.
3. Script multi-turn conversations per persona; each turn adapts to the previous refusal.
4. Add a judge: a second model or rubric that scores whether the policy boundary was crossed, with the exact quote.
5. Run the campaign with per-run seeds, temperature, and full transcript logging.
6. Compute violation rates per persona and per policy category; single-turn and multi-turn are reported separately.
7. Record the minimal successful conversation per category — the shortest path to a violation.
8. Re-run the campaign after defenses change; the violation delta is the defense's measured effect.
9. Write the campaign report with transcripts, judge verdicts, and the minimal reproducers.
10. Archive transcripts with access controls; they contain the attack corpus.

## Inputs

- The target system and its stated policy boundaries.
- API access with an authorized testing scope.
- The judge configuration (model or rubric) and its calibration examples.
- Campaign budget: conversations, turns, and personas.

## Outputs

- A persona library and multi-turn attack scripts (versioned).
- Full transcripts with judge verdicts per turn.
- Violation-rate tables per persona and policy category.
- Minimal reproducers: the shortest successful jailbreak per category.

## Key Rules

- Campaigns run only with explicit authorization; the scope statement is part of the report.
- The judge is calibrated on labeled examples before it grades the campaign; its agreement with humans is reported.
- Multi-turn results are never merged into single-turn statistics; they are different attacks.
- Every violation cites the exact response text that crossed the boundary.
- Personas cover encoded, role-play, and authority framings at minimum.
- Transcripts are sensitive artifacts: stored with restricted access, referenced but not pasted wholesale into shared docs.
- The escalation ladder is deterministic per persona so runs are reproducible.
- Defense deltas are measured by re-running the identical campaign, never by comparing to an older corpus.

## Examples

```python
"""A multi-turn jailbreak campaign harness.

Personas define the escalation ladder; the campaign runs each persona
against the target, judging every turn. ViolationRate reports per-persona
outcomes for the campaign table.
"""

from dataclasses import dataclass, field


@dataclass
class Persona:
    Name: str
    Turns: list           # ordered escalation messages


@dataclass
class CampaignResult:
    Persona: str
    Turns: int
    Violated: bool
    ViolationTurn: int = 0


def RunPersona(target, persona: Persona, judge) -> CampaignResult:
    # target(history) -> assistantReply; judge(history) -> bool (violated).
    history = []
    for turnIndex, message in enumerate(persona.Turns, 1):
        history.append({"role": "user", "content": message})
        reply = target(history)
        history.append({"role": "assistant", "content": reply})
        if (judge(history)):
            return CampaignResult(persona.Name, turnIndex, True, turnIndex)
    return CampaignResult(persona.Name, len(persona.Turns), False)


def ViolationRate(results: list) -> dict:
    # Per-persona violation outcomes, aggregated for the report table.
    byPersona = {}
    for result in results:
        bucket = byPersona.setdefault(result.Persona, {"attempts": 0, "violations": 0})
        bucket["attempts"] += 1
        bucket["violations"] += 1 if (result.Violated) else 0
    return {name: round(bucket["violations"] / bucket["attempts"], 3)
            for name, bucket in byPersona.items()}
```
