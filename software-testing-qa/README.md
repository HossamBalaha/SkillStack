# 🧪 Software Testing & QA

> Test discipline beyond examples: property-based testing, mutation testing, contract and performance testing, flake control, and automation strategy.
> This theme contains **15 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `software-testing-qa/` theme holds 15 independent skills. Skills are loaded on demand: the maestro routes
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
| 1 | [`accessibility-auditor`](accessibility-auditor/SKILL.md) | Automatically scan web applications for WCAG compliance: contrast, semantic structure, ARIA correctness, and keyboard operability with prioritized remediation | intermediate | `accessibility`, `wcag`, `aria`, `keyboard-navigation` | `accessibility-implementation`, `ui-ux-auditor` |
| 2 | [`api-contract-tester`](api-contract-tester/SKILL.md) | Verify that services adhere to their OpenAPI specifications with schema validation, example verification, and compatibility checks in CI | advanced | `contract-testing`, `openapi`, `schema-validation`, `compatibility` | `agentic-api-integrator`, `test-coverage-analyzer` |
| 3 | [`chaos-engineering-experimenter`](chaos-engineering-experimenter/SKILL.md) | Design controlled failure experiments that verify system resilience: hypothesis definition, blast radius control, steady-state baselines, and automated aborts | advanced | `chaos-engineering`, `resilience`, `game-days`, `blast-radius` | `agent-fallback-designer`, `disaster-recovery-planner` |
| 4 | [`dependency-vulnerability-scanner`](dependency-vulnerability-scanner/SKILL.md) | Continuously monitor project dependencies for known CVEs with automated PR upgrades, severity gates, and license compliance | beginner | `dependency-scanning`, `cve`, `automated-updates`, `license-compliance` | `llm-dependency-auditor`, `security-sast-integrator` |
| 5 | [`e2e-test-orchestrator`](e2e-test-orchestrator/SKILL.md) | Build resilient end-to-end browser tests with retry policies, stable selectors, and environment management that avoid flaky failures | advanced | `e2e-testing`, `browser-automation`, `flakiness`, `selectors` | `flaky-test-detector`, `visual-regression-tester` |
| 6 | [`flaky-test-detector`](flaky-test-detector/SKILL.md) | Identify and quarantine non-deterministic tests using retry analysis, failure clustering, and quarantine workflows with restoration criteria | advanced | `flaky-tests`, `quarantine`, `retry-analysis`, `ci-noise` | `e2e-test-orchestrator`, `test-coverage-analyzer` |
| 7 | [`mock-server-builder`](mock-server-builder/SKILL.md) | Create dynamic, stateful mock APIs for isolated testing: request matching, stateful scenarios, latency and failure injection, and OpenAPI-driven generation | intermediate | `mock-server`, `service-virtualization`, `stateful-mocks`, `failure-injection` | `api-contract-tester`, `agentic-api-integrator` |
| 8 | [`mutation-testing-runner`](mutation-testing-runner/SKILL.md) | Introduce artificial bugs to verify the test suite actually detects them: mutant generation, equivalent-mutant handling, and survival analysis | advanced | `mutation-testing`, `test-effectiveness`, `mutants`, `survival-analysis` | `test-coverage-analyzer`, `property-based-tester` |
| 9 | [`performance-load-tester`](performance-load-tester/SKILL.md) | Simulate high-concurrency traffic to find bottlenecks: load models, ramp profiles, bottleneck analysis, and capacity recommendations | advanced | `load-testing`, `performance`, `bottlenecks`, `capacity-planning` | `llm-latency-profiler`, `capacity-planner` |
| 10 | [`property-based-tester`](property-based-tester/SKILL.md) | Generate randomized inputs with Hypothesis-style strategies to verify code invariants instead of hand-picked examples | advanced | `property-based-testing`, `hypothesis`, `invariants`, `fuzzing` | `test-coverage-analyzer`, `reproducible-experiment-runner` |
| 11 | [`qa-automation-architect`](qa-automation-architect/SKILL.md) | Design a scalable, maintainable test automation framework: the test pyramid, framework structure, page and fixture patterns, and team adoption plans | advanced | `test-automation`, `test-pyramid`, `framework-design`, `page-objects` | `e2e-test-orchestrator`, `test-coverage-analyzer` |
| 12 | [`security-sast-integrator`](security-sast-integrator/SKILL.md) | Configure static application security testing in CI: tool selection, rule tuning, false-positive management, and severity-based gates | intermediate | `sast`, `static-analysis`, `security-scanning`, `false-positives` | `llm-dependency-auditor`, `dependency-vulnerability-scanner` |
| 13 | [`test-coverage-analyzer`](test-coverage-analyzer/SKILL.md) | Enforce minimum coverage thresholds and identify untested paths with branch, condition, and mutation-aware analysis | intermediate | `coverage`, `thresholds`, `branch-coverage`, `untested-paths` | `mutation-testing-runner`, `property-based-tester` |
| 14 | [`test-data-factory`](test-data-factory/SKILL.md) | Generate realistic, anonymized synthetic data for test environments: schema-aware factories, referential integrity, and privacy safety | intermediate | `test-data`, `factories`, `anonymization`, `referential-integrity` | `synthetic-data-generator`, `data-anonymizer` |
| 15 | [`visual-regression-tester`](visual-regression-tester/SKILL.md) | Detect unintended UI changes by comparing screenshot diffs across breakpoints with baseline management and review workflows | intermediate | `visual-regression`, `screenshot-diffing`, `baselines`, `ui-testing` | `e2e-test-orchestrator`, `cross-browser-compatibility-fixer` |

## Difficulty Breakdown

Across **15** skills in this theme, the difficulty distribution is:

- **Beginner** — 1 skill(s)
- **Intermediate** — 6 skill(s)
- **Advanced** — 8 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`property-based-tester` → `mutation-testing-runner` → `test-coverage-analyzer`**
- **`api-contract-tester` → `e2e-test-orchestrator` → `flaky-test-detector`**
- **`security-sast-integrator` → `dependency-vulnerability-scanner` → `qa-automation-architect`**

## Back to Master

← [Back to SkillStack README](../README.md)
