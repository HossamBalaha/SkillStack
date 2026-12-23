
# SkillStack — Skill-Level Changelog

```{admonition} TL;DR
The per-skill changelog: every skill listed by theme, with the version entries that touched it.
```
> Per-skill changelog, separate from any repo-wide changelog. Every released
> skill is listed by theme. New skills, modified skills, and deprecated
> skills get their own version entries.
>
> Companion to [`docs/ROADMAP.md`](ROADMAP.md).
>
> Author: Hossam Magdy Balaha · Skills CC BY-NC 4.0, tooling MIT · 376 themed
> skills across 25 themes, plus the maestro (377 SKILL.md files), shipped in
> 0.1.0.
---
## How To Read This Changelog
- **Released** blocks list every skill shipped at that version.
- **Added** entries mark brand-new skills.
- **Modified** entries list the skills whose `SKILL.md` workflow, inputs,
  outputs, or permissions changed.
- **Deprecated** entries warn about skills scheduled for removal (none
  yet).
- Skill counts: 376 themed skills plus the maestro (377 `SKILL.md` files in total).
---
## 0.1.0 — 2026-11-02 — Initial public release 🟢
**Total:** 236 themed skills plus the maestro (237 `SKILL.md` files) across 14 themes.
### Maestro (1 skill)
- `maestro/SKILL.md` — top-level orchestrator; 9-theme routing table,
  conflict resolver, fallback chain, confidence-scoring heuristic. Trilingual (`SKILL.md`, `SKILL.ar.md`,
  `SKILL.zh.md`). Ships with
  `maestro/test-cases.md` (50 routing regression tests).
### `academic-research/` — 20 skills
> Research planning & writing.
- `academic-book-author`
- `citation-network-mapper`
- `conference-talk-prep`
- `experimental-design-planner`
- `grant-proposal-writer`
- `hypothesis-designer`
- `journal-manuscript-writer`
- `literature-review-synthesizer`
- `open-science-advocate`
- `peer-review-simulator`
- `pre-registration-drafter`
- `related-work-surveyor`
- `reproducibility-checklist-author`
- `research-ideation-planner`
- `research-portfolio-tracker`
- `research-question-formulator`
- `research-repo-builder`
- `scope-and-aims-writer`
- `supplementary-materials-organizer`
- `thesis-chapter-planner`
### `style-integrity/` — 18 skills
> LaTeX, prose, and coding conventions.
- `abbreviation-consistency-checker`
- `academic-prose-polisher`
- `banned-vocabulary-filter`
- `claim-source-tracer`
- `coding-conventions-enforcer`
- `cross-reference-validator`
- `em-dash-eliminator`
- `execution-protocol`
- `latex-style-guard`
- `math-symbol-auditor`
- `meta-commentary-stripper`
- `notation-consistency-checker`
- `numerical-value-formatter`
- `passive-voice-detector`
- `planning-note-logger`
- `silent-omission-protocol`
- `voice-matching-guard`
- `zero-fabrication-guard`
### `ml-engineering/` — 22 skills
> PyTorch, training, validation.
- `ablation-study-runner`
- `baseline-model-zoo`
- `cross-validation-engine`
- `data-leakage-guard`
- `dataset-adapter-builder`
- `distributed-training-setup`
- `early-stopping-configurator`
- `experiment-folder-organizer`
- `hyperparameter-tuner`
- `inference-pipeline-builder`
- `learning-rate-finder`
- `metrics-computation-suite`
- `mixed-precision-trainer`
- `model-checkpoint-manager`
- `model-explainer`
- `modular-ml-architect`
- `pytorch-lightning-scaffold`
- `reproducible-experiment-runner`
- `seed-and-device-resolver`
- `statistical-validation-rigour`
- `train-val-test-splitter`
- `transformer-finetuner`
### `data-engineering/` — 18 skills
> ETL, schemas, lineage.
- `categorical-encoder`
- `csv-json-converter`
- `data-anonymizer`
- `data-drift-monitor`
- `data-lineage-tracker`
- `data-quality-validator`
- `data-schema-enforcer`
- `dataset-card-generator`
- `etl-pipeline-builder`
- `feature-engineering-toolkit`
- `feature-store-recipe`
- `image-dataset-loader`
- `incremental-loader`
- `missing-data-imputer`
- `outlier-detector`
- `tabular-data-sampler`
- `text-preprocessor`
- `time-series-resampler`
### `visualization/` — 18 skills
> Figures, TikZ, posters, dashboards.
- `academic-plotting-pipeline`
- `attention-map-visualizer`
- `color-palette-selector`
- `confusion-matrix-plotter`
- `dashboard-builder`
- `embedding-projector`
- `figure-caption-writer`
- `infographic-summarizer`
- `interactive-plot-builder`
- `multi-panel-figure-composer`
- `network-graph-visualizer`
- `publication-figure-maker`
- `results-table-formatter`
- `roc-pr-curve-plotter`
- `scientific-poster-designer`
- `surface-plotter`
- `tikz-framework-diagrammer`
- `training-curve-visualizer`
### `writing-citation/` — 18 skills
> BibTeX, citations, abstracts, IMRaD, English editing, paraphrasing.
- `annotated-bibliography-builder`
- `bibtex-citation-manager`
- `citation-style-converter`
- `cohesive-device-checker`
- `doi-verifier`
- `english-academic-editor`
- `hedging-language-balancer`
- `imrad-thesis-writer`
- `literature-matrix-builder`
- `outline-to-prose-expander`
- `paragraph-transition-smoother`
- `plagiarism-paraphraser`
- `reading-level-adjuster`
- `reference-list-formatter`
- `research-methodology-designer`
- `structured-abstract-writer`
- `tense-consistency-fixer`
- `zotero-better-bibtex-bridge`
### `ai-text/` — 15 skills
> Detect & humanize AI text; perplexity, burstiness, watermark detection.
- `ai-tell-catalogue`
- `ai-text-detector`
- `ai-text-humanizer`
- `ai-watermark-detector`
- `chatbot-residue-cleaner`
- `citation-hallucination-detector`
- `formatting-by-rule-cleaner`
- `grace-degradation-protocol`
- `inflation-stripper`
- `multi-engine-verification`
- `perplexity-burstiness-scorer`
- `rhythm-by-rule-fixer`
- `severity-classifier`
- `staging-tell-remover`
- `voice-profile-matcher`
### `ai-output-judgement/` — 18 skills
> Judge & verify AI outputs for factuality, hallucination, bias, safety,
> groundedness, faithfulness, alignment, code correctness.
- `alignment-evaluator`
- `bias-auditor`
- `code-output-validator`
- `coherence-fluency-scorer`
- `consistency-checker`
- `evaluation-harness-builder`
- `factuality-checker`
- `faithfulness-scorer`
- `groundedness-verifier`
- `hallucination-detector`
- `llm-as-judge-evaluator`
- `numeric-accuracy-verifier`
- `pii-leak-detector`
- `prompt-injection-detector`
- `reference-accuracy-checker`
- `relevance-scorer`
- `response-quality-scorer`
- `safety-classifier`
### `project-tooling/` — 20 skills
> Packaging, Docker, CI/CD, pytest, docs, READMEs, pyproject.toml,
> Makefiles.
- `changelog-writer`
- `code-of-conduct-generator`
- `contribution-guide-builder`
- `docker-research-container`
- `environment-yaml-builder`
- `github-actions-research-ci`
- `gitignore-builder`
- `issue-template-builder`
- `jupyter-to-script-converter`
- `license-selector`
- `makefile-generator`
- `pr-template-builder`
- `pre-commit-hook-builder`
- `project-zip-packager`
- `pyproject-toml-builder`
- `pytest-scientific-suite`
- `readme-generator`
- `release-notes-generator`
- `requirements-pinner`
- `sphinx-docs-builder`
---
## 0.1.0 (continued) — the five newer themes 🟢
The five newest themes shipped with the initial public release. The planned
names below changed during implementation — these are the actual skills,
counted from the tree (`skills.yaml` is the authority).
### `prompt-engineering/` (15 skills)
- `agent-orchestration-prompter`
- `chain-of-thought-prompter`
- `constitutional-ai-prompter`
- `context-window-optimizer`
- `few-shot-template-builder`
- `multimodal-prompt-designer`
- `output-format-enforcer`
- `prompt-injection-defense`
- `prompt-template-library`
- `prompt-testing-harness`
- `prompt-versioning-system`
- `rag-prompt-designer`
- `react-agent-prompter`
- `system-prompt-architect`
- `tree-of-thoughts-prompter`
### `ethics-compliance/` (12 skills)
- `ai-impact-assessment`
- `algorithmic-audit-reporter`
- `ccpa-compliance-auditor`
- `consent-form-translator`
- `data-minimization-designer`
- `dual-use-research-reviewer`
- `fairness-metric-selector`
- `gdpr-data-protection-assessor`
- `hipaa-compliance-checker`
- `informed-consent-writer`
- `irb-protocol-drafter`
- `research-ethics-checklist-author`
### `devops/` (18 skills)
- `capacity-planner`
- `ci-cd-pipeline-builder`
- `container-image-hardener`
- `disaster-recovery-planner`
- `gitops-deployment-builder`
- `grafana-dashboard-builder`
- `health-endpoint-designer`
- `helm-chart-author`
- `incident-response-planner`
- `kubernetes-manifest-builder`
- `log-aggregation-builder`
- `observability-stack-builder`
- `opentelemetry-instrumenter`
- `prometheus-metrics-designer`
- `secrets-management-builder`
- `service-mesh-configurator`
- `sre-runbook-author`
- `terraform-module-author`
### `teaching-pedagogy/` (13 skills)
- `accessible-content-designer`
- `active-learning-designer`
- `assessment-designer`
- `course-syllabus-designer`
- `curriculum-mapper`
- `exam-question-author`
- `formative-feedback-writer`
- `learning-analytics-dashboard`
- `learning-objective-writer`
- `lesson-plan-builder`
- `microlearning-designer`
- `rubric-builder`
- `universal-design-builder`
### `data-storytelling/` (11 skills)
- `audience-tailor`
- `data-annotation-writer`
- `data-journalism-writer`
- `data-pitch-deck-builder`
- `data-story-storyboarder`
- `executive-dashboard-designer`
- `infographic-crafter`
- `interactive-narrative-builder`
- `metric-translation-writer`
- `narrative-arc-designer`
- `presentation-slide-builder`
## 0.3.0 — 2026-12-24 — The big expansion 🟢
**Total:** 376 themed skills plus the maestro (377 `SKILL.md` files) across 25 themes.
**Scope:** 140 new skills across 11 new themes; routing suite grown to 106 cases;
canonical-URL and dependency-floor maintenance across the tree.
### Added — `agentic-workflows/` (20 skills)
- `agent-behavior-logger`
- `agent-collaboration-protocol`
- `agent-cost-tracker`
- `agent-evaluation-framework`
- `agent-fallback-designer`
- `agent-identity-manager`
- `agent-knowledge-retriever`
- `agent-memory-manager`
- `agent-prompt-templater`
- `agent-session-manager`
- `agent-state-machine-builder`
- `agentic-api-integrator`
- `agentic-red-teaming`
- `agentic-workflow-visualizer`
- `code-execution-sandbox`
- `human-in-the-loop-gate`
- `multi-agent-orchestrator`
- `self-correcting-agent-designer`
- `tool-calling-validator`
- `web-scraping-agent`

### Added — `ai-security-compliance/` (20 skills)
- `adversarial-robustness-tester`
- `agentic-tool-misuse-detector`
- `ai-access-control-designer`
- `ai-bias-fairness-auditor`
- `ai-compliance-mapper`
- `ai-incident-responder`
- `ai-red-team-reporter`
- `ai-security-policy-writer`
- `ai-supply-chain-scanner`
- `data-poisoning-detector`
- `deepfake-media-analyzer`
- `llm-dependency-auditor`
- `llm-jailbreak-simulator`
- `llm-output-sanitizer`
- `llm-threat-modeler`
- `model-extraction-auditor`
- `model-inversion-defender`
- `model-watermark-verifier`
- `prompt-injection-fuzzer`
- `rag-context-poisoning-guard`

### Added — `business-intelligence/` (15 skills)
- `ab-testing-statistician`
- `anomaly-detection-analyst`
- `business-requirement-translator`
- `cohort-analysis-builder`
- `customer-segmentation-analyst`
- `data-storyteller`
- `data-visualization-best-practices`
- `forecasting-modeler`
- `funnel-analysis-designer`
- `kpi-dashboard-designer`
- `metric-definition-curator`
- `roi-calculator`
- `root-cause-analyzer`
- `self-service-analytics-enabler`
- `sql-query-optimizer`

### Added — `cloud-data-architecture/` (20 skills)
- `api-gateway-designer`
- `cdc-pipeline-architect`
- `cloud-cost-optimizer`
- `cloud-security-posture-auditor`
- `data-archival-strategist`
- `data-contract-enforcer`
- `data-lakehouse-designer`
- `data-mesh-architect`
- `data-migration-planner`
- `data-observability-setup`
- `data-pipeline-orchestrator`
- `data-quality-anomaly-detector`
- `data-vault-modeler`
- `data-warehouse-performance-tuner`
- `event-sourcing-architect`
- `infrastructure-as-code-reviewer`
- `metadata-catalog-curator`
- `real-time-feature-engineer`
- `serverless-data-processor`
- `streaming-pipeline-builder`

### Added — `fintech-ai-security/` (4 skills)
- `algorithmic-trading-backtester`
- `explainable-credit-scoring-modeler`
- `fraud-detection-pipeline-designer`
- `pci-dss-compliance-auditor`

### Added — `frontend-ui-ux/` (15 skills)
- `accessibility-implementation`
- `animation-micro-interaction-designer`
- `component-library-architect`
- `cross-browser-compatibility-fixer`
- `design-system-documenter`
- `frontend-build-optimizer`
- `frontend-security-hardener`
- `frontend-testing-strategist`
- `internationalization-localizer`
- `pwa-converter`
- `responsive-design-enforcer`
- `seo-frontend-optimizer`
- `state-management-designer`
- `ui-ux-auditor`
- `web-performance-optimizer`

### Added — `healthcare-ai-compliance/` (4 skills)
- `clinical-nlp-processor`
- `dicom-image-processor`
- `fda-samd-documenter`
- `hipaa-data-handler`

### Added — `legal-tech-ai/` (3 skills)
- `contract-clause-extractor`
- `ediscovery-document-reviewer`
- `legal-citation-verifier`

### Added — `llmops-production/` (20 skills)
- `embedding-drift-monitor`
- `gpu-resource-allocator`
- `llm-caching-strategizer`
- `llm-cost-optimizer`
- `llm-deployment-guardrail`
- `llm-evaluation-harness`
- `llm-feedback-loop-builder`
- `llm-fine-tuning-pipeline`
- `llm-hallucination-tracker`
- `llm-infrastructure-provisioner`
- `llm-latency-profiler`
- `llm-observability-setup`
- `llm-security-scanner`
- `model-registry-manager`
- `model-router-configurator`
- `prompt-versioning-manager`
- `rag-chunking-optimizer`
- `rag-retrieval-evaluator`
- `synthetic-data-generator`
- `vector-db-maintenance`

### Added — `robotics-automation/` (4 skills)
- `edge-ai-model-optimizer`
- `ros2-node-scaffolder`
- `sensor-fusion-pipeline-builder`
- `simulation-environment-builder`

### Added — `software-testing-qa/` (15 skills)
- `accessibility-auditor`
- `api-contract-tester`
- `chaos-engineering-experimenter`
- `dependency-vulnerability-scanner`
- `e2e-test-orchestrator`
- `flaky-test-detector`
- `mock-server-builder`
- `mutation-testing-runner`
- `performance-load-tester`
- `property-based-tester`
- `qa-automation-architect`
- `security-sast-integrator`
- `test-coverage-analyzer`
- `test-data-factory`
- `visual-regression-tester`

### Modified — Maestro
- `maestro/SKILL.md` (and the Arabic and Chinese companions) — the routing
  table, repo layout, and multi-theme chains extended to the 25-theme set;
  `skill_count`/`theme_count` frontmatter updated.
- `maestro/test-cases.md` — 30 new routing cases (76 → 106) covering every
  new theme, with curated disambiguation hints in `scripts/TestMaestro.py`.

### Modified — Tooling and site
- `scripts/GenerateManifest.py`, `scripts/GenerateSiteIndex.py`,
  `scripts/CheckRepo.py` — theme registries extended to the 25-theme scope.
- Every published surface (README, docs set, site pages, MCP server,
  governance files) now counts 376 skills / 25 themes.
- Canonical-URL fix: the Pages origin and repository links use the
  case-sensitive `SkillStack` casing everywhere.
- Dependency floors raised: js-yaml 5, glob 15, @modelcontextprotocol/sdk
  1.32, click 8.5, requests 2.34, matplotlib 3.11, Pillow 13,
  actions/stale v11, actions/setup-node v7.

---

## 0.4.0 — Planned 🟡 (target: Q3 2027)
**Scope:** integrations and live-test infrastructure (carried from the original 0.3.0 draft). No new themes.
### Added — Scripts
- `scripts/McpLiveTest.py` — boots `mcp-server/`, routes the 106 maestro
  test prompts through it, asserts the routed skill matches
  `maestro/test-cases.md`.
- `scripts/SkillBrowser.py` v2 — upgraded with theme coverage bars, tag
  cloud, related-skill sidebar, and a "run the Examples" button.
### Added — Cursor integration
- `integrations/cursor/` — a Cursor project rule that loads
  `maestro/SKILL.md`, plus a `SkillStack: Route` command palette entry.
### Modified
- Trilingual coverage extended to every theme's `README.md`
  (Arabic + Chinese translations ship alongside the English versions).
---
## 1.0 — Considering 🔵 (target: H2 2027)
**Scope:** the multi-surface release.
### Added — Themes
- `pytorch-deep/` (planned ~15 skills) — custom autograd functions, Triton
  kernels, `torch.compile` recipes, FSDP patterns, custom CUDA extensions,
  distributed-checkpoint patterns, profiler-driven optimization.
### Added — Surfaces
- VS Code extension (`integrations/vscode/`).
- GitHub Pages site (`site/`).
- Standalone website (`skillstack.dev`).
### Modified — Governance
- Project transitions from BDFL to a steering committee of 3–5 maintainers (see `docs/GOVERNANCE.md`).
---
## Backlog (no target version)
Themes captured but not yet scheduled (see `docs/ROADMAP.md`):
- Growing the four domain verticals (`healthcare-ai-compliance/`,
  `fintech-ai-security/`, `robotics-automation/`, `legal-tech-ai/`) with
  contributed skills under the standard RFC process.
Per-skill versioning (semver in the frontmatter) is on the backlog; it
would land in v2.0 alongside the steering-committee transition.
(The previously planned `mlops/`, `security/`, and `ai-red-team/` themes
landed inside `llmops-production/` and `ai-security-compliance/` in 0.3.0.)
---
## Change Log Conventions
This file follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
semantics, adapted for a skill library:
- **Added** — new skills, themes, or scripts.
- **Modified** — changes to an existing skill's workflow, inputs,
  outputs, permissions, or tags.
- **Deprecated** — skills or themes scheduled for removal.
- **Removed** — skills or themes actually removed (always paired with a
  prior Deprecated entry and a migration guide in `docs/MIGRATIONS.md`).
- **Fixed** — bug fixes to a skill's `Examples` block that previously
  raised an unhandled exception.
- **Security** — security-relevant fixes (also surfaced in
  `SECURITY.md`).
Dates are `YYYY-MM-DD` and reflect the date the change shipped on `main`,
not the date the PR was opened.
