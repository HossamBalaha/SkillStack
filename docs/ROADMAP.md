
# SkillStack — Public Roadmap

```{admonition} TL;DR
What shipped, what is planned next, and the scope rules that decide what gets added. The library itself (236 skills, 14 themes) shipped complete in 0.1.0; 0.2.0 shipped the site, the docs system, and the automation; 0.3.0 targets integrations and live testing.
```
> What's shipped, what's planned, what's on the maybe-pile.
> Dates are targets, not commitments. Subscribe to GitHub Releases for
> actual ship dates.
>
> 236 skills · 14 themes · by Hossam Magdy Balaha.
---
## Status Legend
- 🟢 **Released** — shipped on `main`, tagged, in `CHANGELOG.md`.
- 🟡 **Planned** — accepted on the roadmap, scope drafted, target version
  assigned.
- 🔵 **Considering** — actively discussed, scope not yet stable.
- ⚪ **Backlog** — captured for the future, no concrete plan yet.
---
## 0.1.0 — Released 2026-11-02 🟢
**Scope:** the initial public release of the library at its full size.
- 236 skills organized into 14 independent theme folders (the five
  newest themes — `prompt-engineering`, `ethics-compliance`, `devops`,
  `teaching-pedagogy`, `data-storytelling` — landed in this release).
- 1 maestro orchestrator (`maestro/SKILL.md`) with the 14-theme routing
  table, conflict resolver, fallback chain, and confidence-scoring
  heuristic; trilingual (`SKILL.md`, `SKILL.ar.md`, `SKILL.zh.md`).
- 16 CamelCase Python helper scripts under `scripts/` (linter, manifest
  generator, skill CLI, citation verifier, link checker, coverage report,
  graph renderer, audit logger, cacher, exporters, skill health, maestro
  test suite, smoke test).
- 50-prompt routing regression suite in `maestro/test-cases.md`.
- MCP server wrapper under `mcp-server/`.
- Doc set: `README.md`, quickstart, cookbook, FAQ, comparison, authoring
  guide, coverage report.
The 14 shipped themes:
| # | Theme | Skills | Covers |
| --- | --- | --- | --- |
| 1 | `academic-research` | 20 | research planning & writing |
| 2 | `style-integrity` | 18 | LaTeX, prose, coding conventions |
| 3 | `ml-engineering` | 22 | PyTorch, training, validation |
| 4 | `data-engineering` | 18 | ETL, schemas, lineage |
| 5 | `visualization` | 18 | figures, TikZ, posters |
| 6 | `writing-citation` | 18 | BibTeX, editing, paraphrasing |
| 7 | `ai-text` | 15 | detect & humanize AI text |
| 8 | `ai-output-judgement` | 18 | judge & verify AI outputs |
| 9 | `project-tooling` | 20 | packaging, Docker, CI/CD |
| 10 | `prompt-engineering` | 15 | prompt patterns & testing |
| 11 | `ethics-compliance` | 12 | IRB, GDPR, HIPAA, dual-use |
| 12 | `devops` | 18 | K8s, Terraform, observability |
| 13 | `teaching-pedagogy` | 13 | course design, rubrics, UDL |
| 14 | `data-storytelling` | 11 | narratives, dashboards, pitches |
---
## 0.2.0 — Released 2026-12-23 🟢
**Scope:** the docs, site, and automation release.
- **The project site** — a static GitHub Pages site with a searchable
  browser over all 236 skills, 20 how-to recipes, and the quickstart;
  deployed automatically on every relevant push.
- **The documentation system** — Sphinx + Furo + MyST with Mermaid
  diagrams rendered as diagrams, TL;DR admonitions on every page,
  script-counted figures, and the reference catalogs (scripts,
  frontmatter, site).
- **The automation** — CI gates (lint, manifest, smoke, routing,
  governance, docs links, site bundle, MCP syntax), a validated Pages
  deploy, a tag-gated release pipeline with the version gate, CodeQL,
  Dependabot, stale triage, and structured issue intake.
- **The correction** — every skill/theme count in the tree now matches the
  code (the pre-0.2.0 docs described the 168-skill, 9-theme draft);
  `scripts/CheckRepo.py` enforces the numbers in CI.
- **The protection** — the dual license (skills CC BY-NC 4.0, tooling
  MIT), the IP notice, the attribution file, and the disclaimer.
- **The routing suite grew to 76 cases** covering all 14 themes (five
  themes previously had zero regression coverage) and now includes 8 Arabic and
  8 Chinese cases against the trilingual hint tables — passing 76/76.
---
## 0.3.0 — Planned 🟡 (target: Q1 2027)
**Scope:** integrations and live-test infrastructure.
- **MCP live-test suite.** A Node + Python harness that boots the
  `mcp-server/`, routes the 76 maestro test prompts through it, and
  asserts the routed skill matches `maestro/test-cases.md` — an
  end-to-end companion to the keyword-matcher suite in
  `scripts/TestMaestro.py`.
- **Native Cursor integration.** A first-class Cursor setup that loads
  `maestro/SKILL.md` as a project rule and adds a `SkillStack: Route`
  command palette entry.
- **Streamlit browser v2.** Upgrade `scripts/SkillBrowser.py` with theme
  coverage bars, tag cloud, related-skill sidebar, and a "run the
  Examples" button that delegates to `SmokeTest.py` on the selected
  skill.
- **Trilingual theme READMEs.** Every theme's `README.md` translated to
  Arabic and Chinese, matching the trilingual maestro.
No new themes in 0.3.0; theme count stays at 14.
---
## 1.0 — Considering 🔵 (target: H2 2027)
**Scope:** the multi-surface release.
- **VS Code extension.** A bundled extension that ships the maestro, the
  browser, and a side-panel "Route this task" button. Syntax-highlighted
  `SKILL.md` preview, one-click copy of the routed skill's path.
- **Standalone website.** A marketing site at `skillstack.dev` with the
  hero infographic, the 14-theme circle, the maestro explainer, and a
  "Try SkillStack in your agent" call-to-action.
- **`pytorch` skill pack.** A new theme (`pytorch-deep`) covering custom
  autograd functions, Triton kernels, `torch.compile` recipes, FSDP
  patterns. Planned ~15 skills.
Theme count after 1.0: **15 themes** (14 + `pytorch-deep`).
---
## Backlog ⚪
Items captured but not yet scheduled:
- **Theme: `mlops`.** Model registry, feature-store ops, drift alerting,
  shadow-deploy patterns. Distinct from `devops` and `ml-engineering`.
- **Theme: `security`.** Threat-modeling skills, SBOM generation, secret
  scanning, dependency-vuln triage. Distinct from `ethics-compliance`.
- **Native Claude Code / Cursor / Continue integrations** for each theme.
- **Skill versioning.** Per-skill semver in the frontmatter, with a
  `migration.md` per skill when its workflow changes shape.
- **Skill composition graph.** A UI for browsing skill chains as a DAG (extends `scripts/GraphvizChains.py` with
  interactivity).
- **Trilingual expansion.** After Arabic + Chinese, add Spanish, French,
  German, Japanese.
- **Skill ratings.** Opt-in usage telemetry (locally stored) that ranks
  skills by invocation frequency, with a "most-used" leaderboard in the
  skill browser.
- **AI-red-team theme.** Skills for red-teaming LLMs: adversarial prompt
  generation, jailbreak catalogs, automated jailbreak discovery,
  model-extraction attack patterns.
None of these have a target version. Open an issue on the SkillStack repo
to discuss scope before drafting an RFC.
---
## How To Propose A New Theme Or Skill
1. **Open a discussion** in GitHub Discussions under the "Ideas" category.
   Sketch the theme's purpose, its 8–20 candidate skills, and why the
   existing themes don't cover it.
2. **Wait for community feedback** (30-day review window, see
   {doc}`governance`).
3. **Draft an RFC** as a GitHub issue labelled `rfc`. Include the proposed
   theme folder name, the candidate skill list, overlaps with existing
   themes, and the routing-table diff for `maestro/SKILL.md`.
4. **Maintainer decision.** The BDFL (Hossam) accepts, rejects, or asks
   for revisions.
5. **Implement.** Once accepted, the new theme lands in a feature branch
   and ships in the next minor release (`0.3.0`, `1.0`, …).
---
## How A Theme Gets Deprecated
1. The BDFL opens an issue labelled `deprecation` with a 6-month notice.
2. A migration guide is added to `docs/` showing how to move each skill
   to the surviving themes (or to a new home outside SkillStack).
3. The maestro routing table is updated to mark the theme as
   `deprecated: true` with the sunset date.
4. At sunset, the theme folder is moved to `_archived/<theme>/` and the
   manifest is regenerated.
No theme has been deprecated yet. See {doc}`governance` for the full
deprecation policy.
---
## Release Cadence
| Version | Target | Status | Theme count | Skill count |
|---------|------------|-------------|-------------|-------------|
| 0.1.0 | 2026-11-02 | Released | 14 | 236 |
| 0.2.0 | 2026-12-23 | Released | 14 | 236 |
| 0.3.0 | Q1 2027 | Planned | 14 | ~245 |
| 1.0 | H2 2027 | Considering | 15 | ~265 |
Dates are **targets**, not commitments. Subscribe to GitHub Releases for
actual ship dates.
