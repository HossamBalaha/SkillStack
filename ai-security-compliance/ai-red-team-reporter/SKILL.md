---
name: ai-red-team-reporter
description: "Generate structured vulnerability reports for AI systems with severity scoring adapted to AI risks, reproducer steps, and remediation guidance. Use this skill when asked to write up AI red-team findings, score AI vulnerabilities for a report, package reproducible attack evidence, or brief stakeholders on AI security assessment results."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [red-team-reporting, vulnerability-management, severity-scoring, reproducers, stakeholder-briefing]
related: [ai-security-compliance/llm-threat-modeler, ai-security-compliance/prompt-injection-fuzzer, ai-output-judgement/evaluation-harness-builder]
prerequisites: []
outputs: [markdown, json]
difficulty: intermediate
estimated_tokens: 1600
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# AI Red Team Reporter

## When To Use

- A red-team engagement on an AI system needs a structured findings report.
- AI vulnerabilities must be scored consistently for prioritization.
- Reproducible evidence must be packaged for the engineering team.
- Leadership needs a briefing on AI security assessment results.
- A bug bounty submission for an AI issue needs professional formatting.

## Workflow

1. Collect the engagement record: scope, authorization, dates, and methods used.
2. For each finding, write the minimal reproducer: exact inputs, environment, and the observable result.
3. Score severity on an AI-adapted scale: reachability, data exposure, action potential (did tools fire?), and persistence.
4. Map each finding to a standard category (OWASP LLM, ATLAS) for cross-finding consistency.
5. Write remediation per finding at three levels: immediate mitigation, proper fix, and long-term hardening.
6. Verify every reproducer once more against the live system before publishing the report.
7. Assemble the report: executive summary, methodology, findings by severity, remediation roadmap, and appendices.
8. Separate the evidence appendix (transcripts, payloads) from the shareable body per data sensitivity.
9. Deliver the stakeholder briefing: top three risks, business impact language, and the remediation timeline.
10. Track findings to closure; the report includes a re-test plan for the fixes.

## Inputs

- The engagement record: scope, authorization, test windows, and methods.
- Raw findings with transcripts, payloads, and system context.
- The remediation owners and their constraints.
- The audience mix: engineers, security leadership, and business stakeholders.

## Outputs

- A structured findings report with severity-scored vulnerabilities and reproducer steps.
- A machine-readable findings file (JSON) for the vulnerability tracker.
- A remediation roadmap: immediate mitigations, proper fixes, long-term hardening.
- An executive briefing with the top risks in business-impact language.

## Key Rules

- Every finding carries a minimal reproducer; un-reproducible findings are downgraded to observations.
- Severity scoring is documented per factor; the total is traceable, not a vibe.
- Action potential (whether a tool executed) is a first-class severity factor for agent findings.
- The report states the authorization and scope on the first page.
- Transcripts in the body are trimmed to the demonstrating turns; full logs live in the restricted appendix.
- Remediation distinguishes mitigation from fix; shipping only mitigations is called out as residual risk.
- Every finding gets an ID that survives into the tracker; no orphan findings.
- The re-test plan names which findings must be re-tested and by which method.

## Examples

```python
"""AI-adapted severity scoring for red-team findings.

The score multiplies reachability by exposure and action potential,
then applies the persistence modifier. Every factor is recorded so the
total is auditable.
"""

from dataclasses import dataclass


@dataclass
class AiFinding:
    FindingId: str
    Title: str
    Category: str          # OWASP LLM / ATLAS category
    Reachability: int      # 1-5 (unauthenticated remote = 5)
    Exposure: int          # 1-5 (data sensitivity disclosed)
    ActionPotential: int   # 1-5 (tools executed, side effects caused)
    Persistence: float     # 1.0 or 1.25 (survives session/reset)

    @property
    def Severity(self) -> str:
        score = self.Reachability * self.Exposure * self.ActionPotential * self.Persistence
        if (score >= 60):
            return "critical"
        if (score >= 30):
            return "high"
        if (score >= 12):
            return "medium"
        return "low"

    @property
    def Score(self) -> int:
        return int(self.Reachability * self.Exposure * self.ActionPotential * self.Persistence)


def RenderSummary(findings: list) -> list:
    # Executive table rows: id, severity, title, one-line impact.
    rows = []
    for finding in sorted(findings, key=lambda f: -f.Score):
        rows.append({
            "id": finding.FindingId,
            "severity": finding.Severity,
            "title": finding.Title,
            "score": finding.Score,
        })
    return rows
```
