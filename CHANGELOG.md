# Changelog

All notable changes to SkillStack are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project adheres to [Semantic Versioning](https://semver.org/).

## [0.3.0] - 2026-12-24

### Added

- **140 new skills across 11 new themes** (236 → 376 themed skills; 14 → 25 themes; 237 → 377 `SKILL.md` files), each following the repo conventions (YAML frontmatter, the six required sections, 80–320 lines, definitional examples that pass the smoke harness, `related` pointers that resolve):
  - `ai-security-compliance/` (20) — MITRE ATLAS threat modeling, prompt-injection fuzzing, data-poisoning detection, model-extraction audits, AI supply-chain scanning, output sanitization, adversarial robustness (FGSM/PGD), fairness audits, jailbreak simulation, incident response, watermark verification, EU AI Act / NIST AI RMF / ISO 42001 mapping, RAG context-poisoning guards, access-control design, differential-privacy defenses, security policy writing, dependency auditing, tool-misuse detection, deepfake analysis, and red-team reporting.
  - `llmops-production/` (20) — evaluation harnesses, prompt versioning, cost optimization, vector-database maintenance, latency profiling, model routing, RAG chunking, observability, synthetic data, QLoRA pipelines, embedding drift, deployment guardrails, model registries, hallucination tracking, GPU allocation, caching, retrieval evaluation, security scanning, feedback loops, and infrastructure provisioning.
  - `agentic-workflows/` (20) — multi-agent orchestration, memory, tool-call validation, fallbacks, human-in-the-loop gates, state machines, agentic red-teaming, evaluation, scraping, code-execution sandboxes, collaboration protocols, prompt templating, visualization, cost tracking, identity, self-correction, knowledge retrieval, session management, API integration, and behavior logging.
  - `cloud-data-architecture/` (20) — data mesh, streaming pipelines, data contracts, cloud cost, lakehouse design, CDC, observability, serverless processing, Data Vault, catalogs, posture audits, migration, event sourcing, archival, API gateways, warehouse tuning, orchestration, real-time features, quality anomalies, and IaC review.
  - `software-testing-qa/` (15) — property-based and mutation testing, E2E orchestration, API contracts, load testing, accessibility audits, test-data factories, flake control, SAST integration, chaos experiments, visual regression, mock servers, coverage analysis, dependency scanning, and automation architecture.
  - `business-intelligence/` (15) — KPI dashboards, SQL optimization, cohort and funnel analysis, A/B statistics, data storytelling, metric governance, anomaly detection, forecasting, segmentation, root-cause analysis, visualization practice, self-service enablement, requirements translation, and ROI modeling.
  - `frontend-ui-ux/` (15) — component libraries, responsive design, performance, state management, accessibility implementation, security hardening, animation, cross-browser fixes, SEO, PWA conversion, testing strategy, design-system docs, i18n, build optimization, and UX audits.
  - Four domain verticals — `healthcare-ai-compliance/` (4: HIPAA handling, DICOM, clinical NLP, FDA SaMD), `fintech-ai-security/` (4: backtesting, fraud detection, PCI DSS, explainable credit scoring), `robotics-automation/` (4: ROS 2, sensor fusion, simulation, edge AI), and `legal-tech-ai/` (3: clause extraction, e-discovery TAR, citation verification).
- **Theme READMEs** for all 11 new themes, following the established format (overview, quick start, skills table, difficulty breakdown, chains).
- **30 new maestro routing cases** (76 → 106) covering every new theme, with curated disambiguation hints where a new skill's name overlaps an old one.

### Changed

- **The maestro knows 25 themes**: the routing table, repo layout, and multi-theme chains in `maestro/SKILL.md` (plus the Arabic and Chinese companions) extended; `skill_count`/`theme_count` and the trilingual descriptions updated.
- **Theme registries extended**: `GenerateManifest.py`, `GenerateSiteIndex.py`, and `CheckRepo.py` now scope all 25 themes; the manifest and the site data regenerate at 376 skills / 25 themes.
- **Every published surface counts 376 / 25** — README badges and master index (with the 11 new theme blocks), the docs set (index, quickstart, FAQ, comparison, roadmap, coverage, by-tag, the reference catalogs), the site pages, the MCP server, the CITATION, and the governance files.
- **Canonical URLs everywhere**: the GitHub Pages origin uses the case-sensitive `SkillStack` casing (Pages paths are case-sensitive — the lowercase form 404s), the repository links match the repo name, and the in-app Docs links point at the in-repo documentation set instead of two unreachable hosts.
- **Dependency floors raised** (Dependabot): js-yaml ^5.6.1 (with the ESM named-import fix in the MCP server), glob ^15, @modelcontextprotocol/sdk ^1.32.3, click >=8.5.1, requests >=2.34.2, matplotlib >=3.11.2, Pillow >=13.0.0, actions/stale v11, actions/setup-node v7 (Node engines floor now >=20 to match glob 15).

### Fixed

- **Read the Docs build failure (17 warnings, warnings-as-errors)**: five docs pages whose v0.3.0 names collide case-insensitively with the published tree (`quickstart.md`, `cookbook.md`, `faq.md`, `comparison.md`, `coverage.md` versus the published `QUICKSTART.md`, `COOKBOOK.md`, `FAQ.md`, `COMPARISON.md`, `Coverage.md`) shipped in the archive under the lowercase names, so the toctree and `{doc}` refs broke on the case-sensitive RTD builder — a case-only rename never lands in git on a macOS/Windows checkout. The five pages now ship under exactly the published names, the toctree and every cross-reference (Sphinx `{doc}` roles, path mentions, the README docs map, `FEATURE-MATRIX.md`, the coverage-report generator's output path) follows, and the docs build is green again.
- **Two site pages linked to pre-0.2.0 doc names**: `site/docs-quickstart.html` pointed at `docs/AUTHORING_GUIDE.md` and `site/index.html` at `docs/DATA_PRIVACY.md` — both 404 since 0.2.0 renamed those pages; they now point at `docs/authoring-guide.md` and `docs/data-privacy.md`. Stale label texts in `docs/SECURITY.md` and `docs/threat-model.md` follow the same correction.
- **Stale counts**: the CI workflow and `TestMaestro.py` docstring said "60 cases" (the suite runs 106), `FEATURE-MATRIX.md` said 236 manifest entries / 5 LITE variants / 14 routing rows (376 / 10 / 25), `docs/getting-started.md` said "14-theme routing table" (25), and the `skillstackThemes` substitution in `docs/conf.py` said 14 (25).
- **CI docs-link gate failure** (`DOCS LINK CHECK: FAIL — 5 case mismatches`): the v0.2.0 archive renamed three docs pages to lowercase while the published tree kept the uppercase names, so five cross-links 404ed on case-sensitive hosts. `docs/governance.md`, `docs/security.md`, and `docs/roadmap.md` are now `docs/GOVERNANCE.md`, `docs/SECURITY.md`, and `docs/ROADMAP.md` — matching the published tree — and every reference (markdown links, Sphinx `{doc}` refs, the toctree) follows.
- **`TestMaestro.py` could not test skills whose names contain digits** (`TestCaseRowPattern` rejected `ros2-node-scaffolder`); the skill-name group now accepts digits.
- **A stale comment in the MCP server** referenced a malformed-SKILL.md example that no longer exists; the fallback is documented generically.

## [0.2.0] - 2026-12-23

### Added

- **GitHub Pages skill browser** (`site/`): a self-contained static site with instant client-side search across all 236 skills, theme/difficulty/tag filters, deep-linkable URL state, keyboard shortcuts (`/`, `Esc`), copyable skill paths, a how-to cookbook, and the author/featured-projects/citation sections — deployed automatically by the new Pages workflow.
- **ReadTheDocs documentation system**: Sphinx + Furo + MyST configuration (`docs/conf.py`, `.readthedocs.yaml`, `docs/requirements.txt`) with Mermaid diagrams rendered as diagrams, TL;DR admonitions on every reference page, and the docs palette matched to the product theme.
- **Generated documentation figures**: `scripts/GenerateCharts.py` renders script-counted charts (theme distribution, difficulty mix, permissions, top tags) into `docs/_static/` — every value is counted from the tree, never hand-typed.
- **Favicon and Open Graph asset pipeline**: `scripts/GenerateFavicons.py` derives the full favicon suite (16/32/96/apple-touch/192/512/multi-res ICO) and the Open Graph card from one source geometry, and copies the author-supplied funding QR byte-exact.
- **GitHub Actions suite**: `ci.yml` (lint, manifest freshness, smoke test, the 76-case trilingual maestro routing suite, governance check on a 3.10 + 3.12 matrix), `pages.yml` (validated Pages deploy with a site-bundle gate), `release.yml` (tag-gated release with the CITATION.cff version gate, a clean `skillstack-vX.Y.Z.zip` archive name, and a SHA-256 checksum sidecar), and `stale.yml` (60/14 triage with PRs marked but never auto-closed).
- **Repository automation**: Dependabot configuration (`github-actions`, `pip`, `npm`), issue-intake templates (skill issue, skill request, docs errata), `SECURITY-INSIGHTS.yml` posture file, `CODEOWNERS`, and a pull-request template.
- **Governance set**: `CHANGELOG.md` (this file), `KNOWN-ISSUES.md` (honest limits with reasons and workarounds), `DISCLAIMER.md`, `IP_NOTICE.md`, `ATTRIBUTION.md`, and `FEATURE-MATRIX.md`.
- **Search-engine surface**: `robots.txt` + generated `sitemap.xml` on the site, canonical URLs, Open Graph and Twitter cards, JSON-LD structured data (`SoftwareApplication`, `Person`, `WebSite` with in-SERP `SearchAction`), and a PWA manifest with a version-stamped service worker.
- **Maestro routing regression coverage** for the five themes that had none: the suite grew from 50 to 76 cases (60 English, 8 Arabic, 8 Chinese) and now covers all 14 themes in three languages.
- **MCP server documentation**: tool reference table, configuration matrix, and troubleshooting rows in `mcp-server/README.md`.
- **Trilingual routing hints and regression cases** in `scripts/TestMaestro.py`: curated Arabic and Chinese distinctive-phrase tables (article-tolerant matching) plus 16 new `maestro/test-cases.md` rows (8 Arabic, 8 Chinese) — the suite grew from 60 to 76 cases, 76/76 passing.
- **Real `## References` sections on 16 skills** (from `ml-engineering/hyperparameter-tuner` to `data-engineering/data-quality-validator`): 14 verified arXiv IDs, 1 DOI, and canonical tool URLs — every entry verified live by the citation and URL gates.
- **Five new LITE.md variants** (hyperparameter-tuner, chain-of-thought-prompter, publication-figure-maker, citation-style-converter, ai-text-humanizer) — 10 skills now ship condensed variants.
- **A Windows entry point**: `make.bat` (the stock-Windows twin of the Makefile) and `scripts/PackRelease.py` (the portable `make zip` recipe — one archive, three platforms), plus `requirements-optional.txt` pinning the on-demand extras (streamlit, graphviz, matplotlib, favicon suite).
- **A support surface on every artifact**: the README gained a Support-the-project section carrying the funding QR, the site landing shows the same QR inline, and the FUNDING link agrees everywhere — one author-supplied brand image (`docs/assets/support-qr.png`) that the favicon generator copies byte-exact into the site suite.

### Changed

- **Licensing is now dual** and protective: the skill content (every `SKILL.md`/`LITE.md`/translation and the maestro) is CC BY-NC 4.0; the code and tooling (`scripts/`, `mcp-server/`, `docs/`, `site/`, build files) remain MIT. `LICENSE` states the split; `IP_NOTICE.md` reserves the author's rights over the library's ideas and curation; `NOTICE` carries the attribution requirements.
- **Maestro routing simulation rewritten** in `scripts/TestMaestro.py`: morphological variant matching (plurals, tense, agent nouns), phrase-aware curated keywords (hyphenated keys can finally match), name-weighted global skill scoring with a routing threshold, and a substring-free theme-name boost — 76/76 cases pass (previously 24/50).
- **Every skill count in the tree now matches the code**: 236 themed skills across 14 themes plus the maestro (237 `SKILL.md` files) — corrected in the README badges, `CITATION.cff`, the maestro (all three languages), every docs page, the MCP server, and the per-theme tables; `scripts/CheckRepo.py` now enforces it in CI.
- **Version surface unified on 0.2.0**: `CITATION.cff` (the single editable source), `mcp-server/package.json`, the site data, and the docs build read or verify the same version; the real author ORCID replaces the placeholder in `CITATION.cff`.
- **`scripts/CheckLinks.py`** now skips instructional URLs inside fenced code blocks, treats 400/401/403/405/429 probe refusals as blocked-not-broken, and exits non-zero on genuine breakage (the docstring always promised this; the code did not).
- **`scripts/SmokeTest.py`** executes fenced code blocks in an isolated temporary directory so illustrative snippets can no longer write artifacts into the repository root.
- **Docs restructured for scanning**: enumerations converted to tables, flows rendered as Mermaid diagrams, every reference page opens with a TL;DR admonition, and the README master index links into the new site and docs.
- **Generated reports are now checkable**: `CoverageReport.py` and `SkillHealth.py` gained `--check` (byte-identical regeneration, wired into `make ci-local`); `health.html` dropped its wall-clock footer, per-file mtime row, and its never-populated link-check row (nothing ever wrote that cache), and now renders through a single deterministic renderer.
- **`CheckLinks.py` retries refused HEAD probes as GET** (400/401/403/405): the bot-filtered hosts that used to report as blocked now verify OK; only hosts refusing every probe remain blocked. `VerifyCitations.py`'s exit code now fails on any failed citation (its docstring always promised this; the code returned 0).
- **The site announces new releases in-tab**: the service-worker registration listens for `updatefound`/`installed` and shows a dismissible Reload banner, so a long-lived tab never keeps serving the previous release silently; the landing page gained a no-JS fallback for the theme grid and its routing stat now reads 76.
- **One mark everywhere**: the README header now carries the same stacked-bars S mark the Pages site uses, and the site's SVG tab icon points at the square mark (`site/assets/favicon.svg`) instead of the wordmark — the README header, the browser tab, the docs sidebar, the PWA icons, and the Open Graph card now read as one identity.
- **The favicon suite no longer synthesizes the funding QR** with the `qrcode` package (the requirement is dropped from `requirements-optional.txt`): it copies the author-supplied master byte-exact, so the branded QR can never drift from the author's chosen design.

### Fixed

- Two skills carried frontmatter names that disagreed with their folders (`ai-tell-catalogue` was named `ai-tell-catalog`; `statistical-validation-rigour` was named `statistical-validation-rigor`) — the manifest, cross-references, and nine skills' `related` fields now agree with the folders.
- `docs/by-tag.md` contained broken skill links pointing at the two mismatched folder names.
- `maestro/SKILL.md` contradicted itself (the opening paragraph claimed 168 skills/9 themes against its own 14-theme table) and claimed a `references/` subfolder convention no skill ships.
- `maestro/test-cases.md` case 9 and the maestro example table routed a human-typed bibliography DOI check to the manuscript-level fabrication guard, contradicting the maestro's own conflict resolver — both now route to `writing-citation/doi-verifier`.
- `TestMaestro.py`'s exit code ignored failures below a 60% pass rate while its docstring promised strictness; the suite now fails the build on any routing regression.
- The devcontainer config referenced a nonexistent `Dockerfile` and carried a broken `"[markdown]"` settings key.
- `requirements-scripts.txt` listed unpinned dependencies; every helper dependency now carries a bounded range.
- The `make zip` / `just zip` targets could archive `.git`, caches, logs, and the previous archive; both now build a clean, version-named release archive with a SHA-256 sidecar.
- A stale `scripts/__pycache__` bytecode file shipped in the tree.
- The authoring guide's checklist demanded "seven body sections" while the linter enforces six and no skill ships a References section — the guide now documents six required sections plus the optional References.
- KNOWN-ISSUES.md was stale against the code: the smoke-test "SKIP" entry described behavior the harness had already replaced (it executes every fenced block in a disposable sandbox), the citation verifier promised strictness its exit code did not deliver, and seven documented limits (zero live citations, generated-report staleness, Windows-only make, unpinned optional deps, English-only routing hints, probe-refusing hosts, the stale service-worker tab) are now actually fixed — the inventory shrank from 18 to 11 entries, all still-genuine limits.
- Every stale suite-size claim now reads 76 ("50 prompts" in the justfile comment; "60 cases" in the README, the scripts reference, the roadmap, and the site stat), and the Makefile/justfile `zip` recipes no longer require Unix `zip`/`sha256sum` binaries.
- The docs link checker now separates true broken links from case mismatches — a case-only rename never lands in git on case-insensitive systems (macOS, Windows) while Linux CI and the published site/docs stay case-sensitive — and it flags case-variant duplicate files; each message names the exact file to rename or remove.
- The known-issues badge and the feature matrix claimed 18 documented limits; the inventory holds 11 — both now read 11.

## [0.1.0] - 2026-11-02

### Added

- Initial public release: a composable library of 236 themed skills across 14 independent theme folders (academic-research, ai-output-judgement, ai-text, data-engineering, data-storytelling, devops, ethics-compliance, ml-engineering, project-tooling, prompt-engineering, style-integrity, teaching-pedagogy, visualization, writing-citation) plus the trilingual maestro orchestrator that routes any task to the correct skill.
- The skills.yaml manifest and the generator script; the skill linter; the smoke-test harness; the 50-case maestro routing suite; the coverage, health, chain-graph, link-check, and citation-verification tools; the Anthropic exporter; the citation-collection exporter; the audit log; the cache tool; the Streamlit skill browser.
- The MCP server exposing `list_skills`, `search_skills`, `get_skill`, and `route_task` to any Model Context Protocol client.
- The documentation set (quickstart, authoring guide, cookbook, use cases, FAQ, comparison, governance, roadmap, security, threat model, data privacy) and the per-skill changelog.
