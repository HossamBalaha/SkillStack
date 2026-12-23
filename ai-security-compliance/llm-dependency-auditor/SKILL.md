---
name: llm-dependency-auditor
description: "Audit Python and JavaScript dependencies in AI projects for known CVEs, malicious packages, and supply-chain risk specific to the LLM ecosystem. Use this skill when asked to audit an AI project's dependencies, check ML libraries for vulnerabilities, review typosquatting risk in model-related packages, or produce a dependency risk report with upgrade guidance."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [dependencies, cve-audit, supply-chain, typosquatting, pip-audit]
related: [ai-security-compliance/ai-supply-chain-scanner, software-testing-qa/dependency-vulnerability-scanner, project-tooling/requirements-pinner]
prerequisites: []
outputs: [python, markdown, json]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Dependency Auditor

## When To Use

- An AI project's requirements.txt or package.json needs a vulnerability audit.
- A release review requires a clean dependency risk report.
- Suspicious or unfamiliar ML/AI packages need vetting before adoption.
- A CVE landed in a framework the project depends on (torch, transformers, langchain-style libraries).
- CI needs a dependency audit gate wired into the pipeline.

## Workflow

1. Inventory the direct dependencies from manifests (requirements, pyproject, package.json) and lockfiles.
2. Generate the full transitive tree; vulnerabilities hide in indirect deps.
3. Run vulnerability databases against the tree (OSV, pip-audit, npm audit) and record IDs and severity.
4. Flag AI-ecosystem specifics: model-adjacent packages with thin maintenance, unpinned pre-releases, and typosquat lookalikes.
5. Check each unfamiliar package: maintainer history, release cadence, install scripts (npm postinstall), and download anomalies.
6. Classify findings: fix now (critical/reachable), fix next release (medium), monitor (low or unreachable).
7. Determine reachability where feasible: a vulnerable function never called is a lower priority.
8. Produce upgrade guidance with exact version bumps and breaking-change notes.
9. Wire the audit into CI so it runs on every dependency change, failing on critical findings.
10. Record the audit snapshot (manifest hashes, database date) for reproducibility.

## Inputs

- Project manifests and lockfiles (requirements.txt, pyproject.toml, package.json, lock).
- The deployment context: internet-facing, internal, or offline.
- The organization's vulnerability severity thresholds.
- Optional: reachability information (call graphs, used-modules list).

## Outputs

- A dependency audit report: vulnerabilities by severity with IDs and reachability notes.
- An upgrade plan with exact version targets and breaking-change flags.
- A CI gate configuration failing on critical findings.
- A typosquat and maintenance-risk watch list for AI-ecosystem packages.

## Key Rules

- Audit the transitive tree, not only direct dependencies.
- Every finding carries its advisory ID, affected range, and fixed version.
- Reachability claims are evidenced (no call path found) or omitted — never guessed.
- Install-script packages (npm postinstall, setup.py side effects) are flagged regardless of CVE status.
- Pinned hashes or lockfiles are required for the audit snapshot to be meaningful.
- Upgrade guidance is tested: the bumped dependency set must install and pass the smoke suite.
- Critical findings in internet-facing deployments block release; there is no monitor tier for them.
- The report distinguishes vulnerability facts from risk judgment, and labels the judgment as such.

## Examples

```python
"""Dependency audit aggregation for an AI project.

The auditor merges advisory sources into one finding model, then ranks
by severity and reachability so the report leads with what matters.
"""

from dataclasses import dataclass


@dataclass
class DependencyFinding:
    Package: str
    Version: str
    AdvisoryId: str
    Severity: str        # "critical", "high", "medium", "low"
    FixedIn: str
    Reachable: str       # "yes", "no", "unknown"
    Source: str          # "osv", "pip-audit", "npm-audit", "manual"


SEVERITY_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def RankFindings(findings: list) -> list:
    # Critical and reachable first; unreachable sink within their band.
    return sorted(findings, key=lambda f: (
        SEVERITY_ORDER.get(f.Severity, 4),
        0 if (f.Reachable == "yes") else 1,
    ))


def ReleaseBlocking(findings: list, internetFacing: bool) -> list:
    # Critical findings block internet-facing releases outright.
    if (not internetFacing):
        return []
    return [f for f in findings if (f.Severity == "critical")]


def TyposquatRisk(candidateName: str, knownGood: set) -> list:
    # Edit-distance-one lookalikes of well-known AI packages.
    import difflib
    return [good for good in knownGood
            if (difflib.SequenceMatcher(None, candidateName, good).ratio() > 0.9
                and candidateName != good)]
```
