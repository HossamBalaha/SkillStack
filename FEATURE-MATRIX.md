# Feature Matrix

> The code-first inventory: every user-facing feature mapped to the file that implements it, with the counts recomputed from the tree (never typed from memory — `scripts/CheckRepo.py` enforces the headline numbers in CI).
>
> 376 skills · 25 themes · 1 maestro · by Hossam Magdy Balaha.

---

## The library

| Feature | Implementation | Counted value |
| --- | --- | --- |
| The skill library | `<theme>/<skill>/SKILL.md` across 25 theme folders | 376 skills |
| The maestro orchestrator | `maestro/SKILL.md` | 1 (plus `SKILL.ar.md`, `SKILL.zh.md`) |
| Condensed skill variants | `<skill>/LITE.md` | 10 skills |
| Translated skill companions | `<skill>/SKILL.ar.md` / `SKILL.zh.md` | 15 files |
| Machine-readable manifest | `skills.yaml` ← `scripts/GenerateManifest.py` | 376 entries |
| Theme routing table | `maestro/SKILL.md` §Theme Routing Table | 25 rows |
| Conflict resolver | `maestro/SKILL.md` §Skill Conflict Resolver | 11 documented overlaps |
| Documented skill chains | `docs/COOKBOOK.md` | 20 recipes |

## The toolchain (`scripts/`)

| Tool | What it does | Gate? |
| --- | --- | --- |
| `Skill.py` | The CLI: `list`, `search`, `show`, `validate` | — |
| `LintSkills.py` | Frontmatter + sections + line-count lint for every skill | CI |
| `GenerateManifest.py` | Regenerates `skills.yaml`; `--check` fails on staleness | CI |
| `SmokeTest.py` | Parses every skill and executes self-contained code blocks in an isolated temp dir | CI |
| `TestMaestro.py` | The 60-case routing regression suite (all 25 themes covered) | CI |
| `CheckRepo.py` | Governance gate: files, YAML, versions, counts, banned strings, artifacts | CI + release |
| `CheckMarkdownLinks.py` | Relative-link integrity for README + docs | CI |
| `CheckLinks.py` | Live URL check for skills (skips fenced examples; blocked ≠ broken) | Optional (network) |
| `VerifyCitations.py` | arXiv/DOI verification against Crossref and arXiv APIs | Optional (network) |
| `CoverageReport.py` | Regenerates `docs/Coverage.md` | — |
| `SkillHealth.py` | Regenerates the `docs/health.html` dashboard | — |
| `GraphvizChains.py` | Renders the skill dependency graph | — |
| `ExportAnthropic.py` | Exports skills to Anthropic Agent Skills format | — |
| `ExportCollection.py` | Exports every cited paper as BibTeX via Crossref | — |
| `Audit.py` | Append-only local invocation log | — |
| `CacheSkill.py` | Concatenates a skill + references for context caching | — |
| `SkillBrowser.py` | Optional Streamlit browser | — |
| `GenerateSiteIndex.py` | Generates the site search index, metadata, sitemap, service worker | CI (`--check`) + Pages |
| `GenerateCharts.py` | Renders the script-counted docs figures | — |
| `GenerateFavicons.py` | Derives the favicon suite, OG card, and QR from one geometry | — |
| `CheckSite.py` | Site bundle gate: entrypoints, assets, subpath safety, identifier quintet | CI + Pages |

## Surfaces

| Surface | Implementation | Where it lives |
| --- | --- | --- |
| GitHub Pages site | `site/` (static, no build step) | https://hossambalaha.github.io/SkillStack/ |
| Skill browser with instant search | `site/skills.html` + `site/assets/app.js` + generated `skills.json` | Same |
| How-to cookbook | `site/how-tos.html` (20 recipes) | Same |
| Web quickstart | `site/docs-quickstart.html` | Same |
| Sphinx/ReadTheDocs docs | `docs/conf.py` + `docs/*.md` + `.readthedocs.yaml` | ReadTheDocs (build) |
| MCP server | `mcp-server/index.js` (4 tools: `list_skills`, `search_skills`, `get_skill`, `route_task`) | Any MCP client |
| Dev container | `.devcontainer/devcontainer.json` | VS Code / GitHub Codespaces |

## Automation (`.github/`)

| Workflow / config | Purpose |
| --- | --- |
| `workflows/ci.yml` | The gate suite on Python 3.10 + 3.12 (lint, manifest, smoke, routing 60/60, governance, docs links, site bundle, MCP syntax) |
| `workflows/pages.yml` | Validated deploy of `site/` to GitHub Pages |
| `workflows/release.yml` | Tag-gated release: CITATION version gate, `skillstack-vX.Y.Z.zip` + SHA-256 sidecar |
| `workflows/stale.yml` | 60/14 triage; PRs marked but never auto-closed |
| `workflows/codeql.yml` | Weekly + per-push CodeQL over Python and JavaScript |
| `dependabot.yml` | Weekly `github-actions` + `pip` + `npm` updates |
| `ISSUE_TEMPLATE/` | Skill issue, skill request, docs errata intake; blank issues disabled |
| `SECURITY-INSIGHTS.yml` | OSSF posture file — every claim states an enforced mechanism |
| `CODEOWNERS` | Maintainer-led ownership |

## Governance set

| File | Role |
| --- | --- |
| `README.md` | The master index and front door |
| `CHANGELOG.md` | Keep-a-Changelog release history |
| `KNOWN-ISSUES.md` | Honest limits with reasons and workarounds (11 documented) |
| `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` | Contribution process and conduct |
| `SECURITY.md` / `docs/threat-model.md` | Security policy and model |
| `LICENSE` / `NOTICE` / `IP_NOTICE.md` / `ATTRIBUTION.md` | Dual license, attribution, IP protection, credits |
| `DISCLAIMER.md` | Liability and AI-content disclaimers |
| `CITATION.cff` | The single version source + citation entry |
| `FUNDING.yml` | Sponsor platforms |
| `FEATURE-MATRIX.md` | This inventory |
