---
name: llm-threat-modeler
description: "Map AI system architectures to MITRE ATLAS tactics and techniques and produce a structured threat model for LLM applications. Use this skill when asked to threat-model an AI agent, enumerate attack paths against an LLM pipeline, trace adversary kill chains from prompt input to tool execution, or align AI security review with ATLAS and OWASP LLM Top 10 categories."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [threat-modeling, mitre-atlas, llm-security, owasp-llm, attack-paths]
related: [ai-security-compliance/prompt-injection-fuzzer, ai-security-compliance/agentic-tool-misuse-detector, ai-security-compliance/ai-red-team-reporter]
prerequisites: []
outputs: [markdown, python]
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

# LLM Threat Modeler

## When To Use

- A user asks to "threat model" an LLM application, RAG service, or agent framework.
- A security review needs enumerated attack paths mapped to MITRE ATLAS techniques.
- An architecture diagram must be annotated with trust boundaries and data flows.
- A team needs a ranked list of AI-specific risks before a launch review.
- An incident post-mortem needs the adversary's kill chain reconstructed.

## Workflow

1. Collect the system facts: model provider, retrieval sources, tools the model can call, human checkpoints, and data sensitivity tiers.
2. Draw the architecture as nodes (user, gateway, model, vector store, tools, caches) and edges showing actual data flow.
3. Mark trust boundaries wherever data crosses an ownership change (client to server, agent to third-party API).
4. Enumerate threats per node with ATLAS tactics: reconnaissance, initial access (ML attack insertion), ML model access, execution, persistence, exfiltration.
5. Overlay the OWASP LLM Top 10 categories (prompt injection, sensitive disclosure, excessive agency, supply chain) onto each ATLAS finding.
6. Score each threat with likelihood x impact; mark the ones an external attacker can reach without credentials.
7. Trace at least three full kill chains end to end (entry point to business impact), not just isolated weaknesses.
8. Map every threat to an existing or missing control; label gaps as accept, mitigate, or transfer.
9. Write the model as a Markdown document with a summary matrix, per-threat detail, and prioritized remediation list.
10. Re-validate the model after remediation lands and record what changed in a revision table.

## Inputs

- Architecture description or diagram of the AI system (components, data flows, deployment).
- Model and provider details (hosted API, self-hosted weights, fine-tuned checkpoints).
- Inventory of tools, plug-ins, or function-calling surfaces the model can invoke.
- Data classification for prompts, retrieved documents, and outputs.

## Outputs

- A Markdown threat model with an architecture diagram, trust boundaries, and attack paths.
- A threat matrix mapping each finding to ATLAS technique IDs and OWASP LLM categories.
- A prioritized gap list with recommended controls (input filtering, output gating, least-privilege tools).
- A revision log recording each re-validation round.

## Key Rules

- Every threat must trace to a concrete node and edge in the architecture, never to a vague 'the model might be attacked'.
- Trust boundaries are drawn from ownership change, not from network topology alone.
- Rate likelihood against a motivated external attacker, an insider, and a malicious upstream dependency — three separate actors.
- Excessive agency (tool breadth) is scored as a threat class of its own, not folded into prompt injection.
- A threat without a mapped control or an explicit accept decision blocks the review from closing.
- Kill chains are written from the adversary's perspective, step by step, including the failed attempts worth detecting.
- The model is a living document: every architecture change reopens it.
- Never claim a control exists without citing where it is enforced (gateway rule, sandbox, prompt, or policy).

## Examples

```python
"""Kill-chain scoring for an LLM threat model.

Each Threat carries the ATLAS-aligned attributes needed to rank attack
paths: the actor that can reach it, the blast radius if it fires, and the
control state. ScoreThreats returns the ranked remediation order.
"""

from dataclasses import dataclass, field


@dataclass
class Threat:
    Title: str
    AtlasTechnique: str
    OwaspCategory: str
    Actor: str          # "external", "insider", "upstream"
    Likelihood: int     # 1-5
    Impact: int         # 1-5
    ControlsPresent: list = field(default_factory=list)

    @property
    def Score(self) -> int:
        # Uncontrolled threats are escalated one impact band.
        controlCredit = 1 if (self.ControlsPresent) else 1.5
        return int(self.Likelihood * self.Impact * controlCredit)


def ScoreThreats(threats: list) -> list:
    # Rank by score, descending; ties break on higher impact.
    return sorted(threats, key=lambda t: (-t.Score, -t.Impact))


def BuildKillChain(threats: list) -> list:
    # Order reachable threats into an adversary narrative: access first,
    # then execution, then exfiltration-style impacts.
    stageOrder = ["initial-access", "execution", "exfiltration"]
    byStage = {stage: [] for stage in stageOrder}
    for threat in threats:
        technique = threat.AtlasTechnique.lower()
        if ("prompt" in technique or "injection" in technique):
            byStage["initial-access"].append(threat.Title)
        elif ("tool" in technique or "crafting" in technique):
            byStage["execution"].append(threat.Title)
        else:
            byStage["exfiltration"].append(threat.Title)
    return [f"{stage}: {' -> '.join(titles)}" for stage, titles in byStage.items() if titles]
```

## References

- MITRE ATLAS — https://atlas.mitre.org/
- OWASP Top 10 for LLM Applications — https://owasp.org/www-project-top-10-for-large-language-model-applications/
