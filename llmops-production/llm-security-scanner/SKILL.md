---
name: llm-security-scanner
description: "Integrate automated LLM security checks into CI/CD: injection test suites, output-policy scans, and dependency audits run on every change to prompts or models. Use this skill when asked to add security gates to an LLM pipeline, run injection regression tests in CI, scan prompt changes for risks, or wire security checks into deployment workflows."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [security-scanning, ci-cd, injection-regression, policy-checks, devsecops]
related: [ai-security-compliance/prompt-injection-fuzzer, llmops-production/llm-deployment-guardrail, software-testing-qa/security-sast-integrator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Security Scanner

## When To Use

- Prompt or model changes ship without security regression checks.
- An injection vulnerability reached production and must never repeat.
- CI needs security gates proportional to what changed.
- Output-policy violations need automated detection before release.
- A security review demands evidence of automated checks.

## Workflow

1. Inventory the security-relevant surfaces: prompts, retrieval configs, tools, output policies, and dependencies.
2. Select gates per surface: injection corpus for prompts, PII scans for outputs, permission diffs for tools.
3. Build the regression corpus from every past incident; incidents become permanent test cases.
4. Make gates incremental: run the injection suite when prompts change, tool checks when tool configs change.
5. Define severity-based outcomes: block on critical, warn on medium with a ticket requirement.
6. Store results as artifacts: which gate ran, on what diff, with what outcome.
7. Add the security gates to the same pipeline developers already use; separate tools get skipped.
8. Alert on gate failures to the security channel with the reproducing case attached.
9. Review gate efficacy quarterly: catches, false positives, and misses.
10. Feed every new incident into the corpus — the scanner's memory is the incident history.

## Inputs

- The CI/CD pipeline configuration and its change triggers.
- The injection and policy test corpora (or the budget to build them).
- Severity thresholds agreed with the security team.
- The surfaces in scope: prompts, retrieval, tools, outputs, dependencies.

## Outputs

- CI security-gate configuration wired into the existing pipeline.
- A regression corpus built from incident history.
- Severity-based blocking rules with artifact storage.
- A quarterly efficacy review process.

## Key Rules

- Gates run in the developers' pipeline, not a parallel security tool they can ignore.
- Every production security incident becomes a permanent regression case.
- Critical findings block merge; there is no override without a security-lead approval record.
- Gates are incremental — run what the change touches, keep the pipeline fast.
- False positives are triaged like bugs; a noisy gate gets tuned or deleted.
- Gate results are stored artifacts with the diff hash they judged.
- The corpus is versioned; removing a case requires a recorded justification.
- Gate coverage gaps are documented — what the scanner does not check is part of the report.

## Examples

```yaml
# CI security-gate configuration for an LLM application.
security_gates:
  prompt_changes:
    trigger: "changes to prompts/** or registry/**"
    steps:
      - name: injection-regression
        run: "python tools/run_injection_suite.py --corpus registry-corpus@v14"
        blocking: true
      - name: output-policy-scan
        run: "python tools/scan_outputs.py --suite policy-evals@v9"
        blocking: true
  tool_config_changes:
    trigger: "changes to tools/** or policies/**"
    steps:
      - name: permission-diff
        run: "python tools/check_tool_permissions.py --fail-on-widening"
        blocking: true
  dependency_changes:
    trigger: "changes to requirements*.txt or package.json"
    steps:
      - name: vulnerability-audit
        run: "python tools/audit_dependencies.py --fail-on critical"
        blocking: true
  weekly:
    trigger: "schedule: weekly"
    steps:
      - name: full-injection-suite
        run: "python tools/run_injection_suite.py --corpus all --full"
        blocking: false
        on_fail: "open-ticket security"
```
