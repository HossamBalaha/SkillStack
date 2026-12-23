---
name: security-sast-integrator
description: "Configure static application security testing in CI: tool selection, rule tuning, false-positive management, and severity-based gates. Use this skill when asked to add SAST to a pipeline, configure security scanners in CI, tune SAST rules to reduce false positives, or set up severity-based security gates."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: software-testing-qa
tags: [sast, static-analysis, security-scanning, false-positives, security-gates]
related: [ai-security-compliance/llm-dependency-auditor, software-testing-qa/dependency-vulnerability-scanner, devops/ci-cd-pipeline-builder]
prerequisites: []
outputs: [yaml, python, markdown]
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

# SAST Integrator

## When To Use

- Static security analysis must run in CI.
- A SAST tool must be selected and configured.
- False positives are drowning the team and getting ignored.
- Severity-based gates must block dangerous findings.
- Security scan results need a triage workflow.

## Workflow

1. Select the tooling per language and framework; one scanner per ecosystem beats one scanner for none.
2. Start in report mode: baseline the existing findings before enforcing anything.
3. Triage the baseline: fix, suppress with justification, or accept; every suppression carries an expiry.
4. Tune the rules: disable the noisy ones that never map to real issues in this codebase; document why.
5. Turn on the gates by severity: critical and high block; medium opens a ticket; low reports.
6. Wire the scan into the pull-request path with diff-aware findings: new findings block, existing ones track.
7. Manage false positives with inline annotations: a suppression is code, reviewed like code, expiring like milk.
8. Route findings to owners: the code owner receives the finding with the remediation guidance attached.
9. Track the metrics: new findings per week, mean time to remediate, and suppression count.
10. Review the rule set quarterly: re-enable tuned-out rules to check if the codebase matured.

## Inputs

- The codebase languages and frameworks.
- CI pipeline integration points.
- The security policy's severity definitions.
- Existing security findings or a pentest report for baseline validation.

## Outputs

- A SAST configuration per language with tuned rules.
- Severity-based CI gates with diff-aware blocking.
- A suppression workflow with justifications and expiries.
- Triage metrics: new findings, remediation time, suppression count.

## Key Rules

- Report mode first; gating an untuned scanner teaches the team to ignore security.
- Every suppression has a justification and an expiry; permanent suppressions are deleted code paths.
- Critical and high block the merge; there is no security ticket that outranks a credential leak.
- Findings are diff-aware: new code introduces the finding, the new code fixes it.
- Tool selection follows the ecosystem; the best scanner is the one that understands the framework.
- Suppression annotations are reviewed like code — an unreviewed suppression is an accepted vulnerability.
- Metrics are watched: rising suppressions or remediation time is a process failure, not a tooling one.
- The rule set is re-reviewed quarterly; disabled rules get a second chance.

## Examples

```yaml
# SAST pipeline configuration with severity gates and diff awareness.
sast:
  tools:
    - name: "python-sast"
      languages: ["python"]
      config: ".sast/python-rules.yml"
    - name: "js-sast"
      languages: ["javascript", "typescript"]
      config: ".sast/js-rules.yml"
  mode: "enforcing"           # was "report" for the first 4 weeks
  rules:
    disabled:
      - id: "generic-hardcoded-secret-false-positive"
        reason: "matches test fixtures that use the word 'secret' in keys"
        reviewed_by: "security-team"
        review_date: "2026-11-04"
  gates:
    critical: "block"
    high: "block"
    medium: "ticket"
    low: "report"
  diff_aware: true             # only new findings block the PR
  suppressions:
    policy: "inline annotation with justification and expiry"
    max_age_days: 90
    review: "suppressions appear in code review like any change"
  routing:
    findings_owner: "code owner from CODEOWNERS"
    escalation: "security-team for unresolved criticals after 48h"
  metrics:
    tracked: ["new_findings_per_week", "mean_time_to_remediate", "active_suppressions"]
    report_to: "#security-dashboard"
```
