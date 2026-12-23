
# Scripts reference

```{admonition} TL;DR
Every helper script under `scripts/` — what it does, its command line, and whether it gates CI. All 23 tools run from the repository root with `python scripts/<Name>.py`; the shared library `_SkillLib.py` powers them all.
```
## The catalog
| Script | Purpose | CLI examples | Gate |
| --- | --- | --- | --- |
| `Skill.py` | The skill CLI: list, search, show, validate. | `list` · `search "bootstrap CI"` · `show ml-engineering/hyperparameter-tuner` · `validate ai-text/ai-tell-catalogue` | — |
| `LintSkills.py` | Frontmatter, sections, line count, banned markers for all 377 `SKILL.md` files. | `LintSkills.py [path]` | CI |
| `GenerateManifest.py` | Regenerates `skills.yaml` from the tree. | `GenerateManifest.py` · `--check` | CI (`--check`) |
| `SmokeTest.py` | Parses every skill; executes self-contained code blocks in an isolated temp dir. | `SmokeTest.py [--keep]` | CI |
| `TestMaestro.py` | The 76-case trilingual routing regression suite (60 English, 8 Arabic, 8 Chinese) over the maestro keyword matcher. | `TestMaestro.py` · `--case 5` · `--verbose` | CI |
| `CheckRepo.py` | Governance gate: required files, YAML parses, version agreement, counts, frontmatter-vs-folder names, forbidden artifacts, banned strings. | `CheckRepo.py` | CI + release |
| `PackRelease.py` | Builds the version-named release archive `skillstack-vX.Y.Z.zip` with a SHA-256 sidecar — the portable `make zip` (Linux, macOS, Windows). | `PackRelease.py [--output-dir <dir>]` | Release (local) |
| `CheckMarkdownLinks.py` | Relative-link integrity for the README and docs set. | `CheckMarkdownLinks.py` | CI |
| `CheckLinks.py` | Live checks of every URL referenced by a skill (HEAD with a GET fallback; fenced examples and placeholders skipped; refused probes are blocked, not broken). | `CheckLinks.py [--timeout 5]` | Optional (network) |
| `VerifyCitations.py` | Verifies every arXiv ID and DOI cited by a skill against the Crossref and arXiv APIs (14 live citations today). | `VerifyCitations.py` | Optional (network) |
| `CoverageReport.py` | Writes `docs/coverage.md` — per-skill line counts, examples, references; `--check` fails when the shipped report is stale. | `CoverageReport.py` · `--check` | Local (`make ci-local`) |
| `SkillHealth.py` | Writes the `docs/health.html` dashboard — deterministic (no wall-clock, no mtimes); `--check` fails when the shipped dashboard is stale. | `SkillHealth.py` · `--check` | Local (`make ci-local`) |
| `GraphvizChains.py` | Renders the skill dependency graph from `related`/`prerequisites`. | `GraphvizChains.py` | — |
| `ExportAnthropic.py` | Exports every skill to Anthropic Agent Skills format under `export/anthropic/`. | `ExportAnthropic.py` | — |
| `ExportCollection.py` | Exports every cited paper as a BibTeX file via Crossref. | `ExportCollection.py` | — |
| `Audit.py` | Append-only local invocation log (`.audit-log.jsonl`, gitignored). | `Audit.py show` · `Audit.py record ...` | — |
| `CacheSkill.py` | Concatenates a skill and its references for context caching into `.cache/`. | `CacheSkill.py <skill> [--all]` | — |
| `SkillBrowser.py` | The optional Streamlit browser (needs `pip install streamlit`). | `streamlit run scripts/SkillBrowser.py` | — |
| `GenerateSiteIndex.py` | Generates the site search index, metadata, sitemap, and service worker — deterministic, version-stamped. | `GenerateSiteIndex.py` · `--check` | CI + Pages (`--check`) |
| `GenerateCharts.py` | Renders the script-counted docs figures into `docs/_static/`. | `GenerateCharts.py` | — |
| `GenerateFavicons.py` | Derives the favicon suite and OG card from the logo geometry; copies the author-supplied funding QR (`docs/assets/support-qr.png`) byte-exact. | `GenerateFavicons.py [--output site/assets]` | — |
| `CheckSite.py` | Site bundle gate: entrypoints, asset resolution, subpath safety, fresh index, identifier quintet. | `CheckSite.py` | CI + Pages |
| `_SkillLib.py` | The shared library: frontmatter parsing, skill walking, URL/DOI/arXiv extraction. (Imported, not run.) | — | — |
## The gate flow

```{mermaid}
flowchart TD
    A["push / pull request"] --> B["ci.yml"]
    B --> C["LintSkills"]
    B --> D["GenerateManifest --check"]
    B --> E["SmokeTest"]
    B --> F["TestMaestro 76/76"]
    B --> G["CheckRepo"]
    B --> H["CheckMarkdownLinks"]
    B --> I["CheckSite"]
    B --> J["node --check mcp-server"]
    C --> K{"all green?"}
    D --> K
    E --> K
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
    K -- "yes" --> L["merge"]
    K -- "no" --> M["fix and re-push"]
```
## Conventions
- **Naming** — `CamelCase.py` filenames, `CamelCase` functions and classes, `camelCase` variables, parenthesized `if` conditions, double-quoted strings, two-space indentation, and a period-terminated comment above each statement.
- **Exit codes** — every gate script exits non-zero on failure; `CheckLinks.py` distinguishes broken (1) from nothing-checked (2), and `TestMaestro.py` fails on ANY routing regression.
- **Determinism** — `GenerateManifest.py`, `GenerateSiteIndex.py`, `CoverageReport.py`, and `SkillHealth.py` produce byte-identical output for the same tree; no wall-clock values are written.
