
# SkillStack

```{admonition} TL;DR
SkillStack is a composable library of **376 skills** across **25 independent themes** that an LLM agent loads on demand, with a **maestro orchestrator** that classifies any task and routes it to the correct skill. There is nothing to install: point your agent at `maestro/SKILL.md`, describe the task, and load the skill it names. Browse the skills on the [project site](https://hossambalaha.github.io/SkillStack/), start with {doc}`getting-started`, and open the {doc}`reference/scripts-reference` catalog when a tooling question comes up. Authors of new skills should read the {doc}`authoring-guide` and {doc}`GOVERNANCE` pages.
```

```{raw} html
<p style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 0.75rem 0 1.25rem;">
  <a href="https://hossambalaha.github.io/SkillStack/"><img alt="Project site" src="https://img.shields.io/badge/site-hossambalaha.github.io%2FSkillStack-1e3a8a?logo=github"></a>
  <a href="https://github.com/HossamBalaha/SkillStack"><img alt="GitHub repo" src="https://img.shields.io/badge/GitHub-HossamBalaha%2FSkillStack-181717?logo=github"></a>
  <a href="https://github.com/HossamBalaha/SkillStack/blob/main/CHANGELOG.md"><img alt="Changelog" src="https://img.shields.io/badge/version-{{ skillstackVersion }}-blueviolet"></a>
  <a href="https://github.com/HossamBalaha/SkillStack/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT_%C2%B7_CC_BY--NC_4.0-yellow"></a>
  <a href="https://github.com/HossamBalaha/SkillStack/blob/main/KNOWN-ISSUES.md"><img alt="Known issues" src="https://img.shields.io/badge/known_issues-11_documented-orange"></a>
  <a href="https://www.buymeacoffee.com/hossammbalaha"><img alt="Buy Me A Coffee" src="https://img.shields.io/badge/Buy_Me_A_Coffee-say_thanks-FFDD00?logo=buy-me-a-coffee&logoColor=black"></a>
</p>
```
> A composable skill library with a maestro orchestrator that routes any task to the correct skill.
SkillStack turns "which prompt/workflow should I load?" into a solved problem. Every skill lives in its own folder as a `SKILL.md` the agent reads on demand — a concrete workflow with When To Use, Inputs, Outputs, Key Rules, and Examples. The maestro at the root classifies the incoming task into one of 25 themes, picks the skill, and hands over. Themes are independent modules: drop, swap, or rename any of them and the rest of the stack still routes, because routing is by folder name, never by ordinal.
## How a task flows through the stack

```{mermaid}
flowchart LR
    A["User task"] --> B["maestro/SKILL.md"]
    B --> C{"Classify into<br/>one of 25 themes"}
    C --> D1["academic-research"]
    C --> D2["ml-engineering"]
    C --> D3["24 more themes"]
    D1 --> E["theme/<br/>skill/SKILL.md"]
    D2 --> E
    D3 --> E
    E --> F["Agent follows<br/>the skill workflow"]
    F --> G{"Need another<br/>artifact?"}
    G -- "yes" --> B
    G -- "no" --> H["Deliverable"]
```
## The documentation map
| | Section | What you will find |
| --- | --- | --- |
| 🚀 | {doc}`getting-started` | Load the maestro, route sample tasks, chain skills, and search from the terminal — the first five minutes. |
| 📖 | {doc}`QUICKSTART` | The condensed quickstart card (the same start, in one page). |
| 🧩 | {doc}`use-cases` | Persona walkthroughs: what each kind of user loads and in what order. |
| 🍳 | {doc}`COOKBOOK` | Twenty complete skill chains, from "patient CSV to publishable classifier" to "verify a RAG system". |
| ✍️ | {doc}`authoring-guide` | The skill contract: frontmatter schema, body sections, the linter, and the review checklist. |
| 🗺️ | {doc}`ROADMAP` | What shipped, what is planned, and how scope is decided. |
| 🏛️ | {doc}`GOVERNANCE` | Roles, decision authority, and how changes get accepted. |
| 🔎 | **Reference** | The {doc}`reference/scripts-reference` catalog, the {doc}`reference/frontmatter-reference` schema, the {doc}`reference/site-reference` pages, and the {doc}`by-tag` index. |
| 📜 | **Policy** | {doc}`SECURITY`, the {doc}`threat-model`, and {doc}`data-privacy` — what the tooling touches and what it never does. |
| 📚 | **Meta** | {doc}`FAQ`, {doc}`COMPARISON`, {doc}`changelog-skills`, and {doc}`Coverage`. |
| 📦 | **Releases** | {doc}`changelog/0.3.0`, {doc}`changelog/0.2.0`, and {doc}`changelog/0.1.0` — the per-release pages. |
## Quick facts (recomputed by script, never typed from memory)
| Fact | Value | Where it is counted |
| --- | --- | --- |
| Skills | **376** themed + 1 maestro | `skills.yaml` ← `scripts/GenerateManifest.py` |
| Themes | **25** | same |
| Routing regression cases | **106** (all 25 themes covered) | `scripts/TestMaestro.py` |
| Documented skill chains | **20** | `docs/COOKBOOK.md` |
| CI gates | lint · manifest · smoke · routing · governance · docs links · site bundle | `.github/workflows/ci.yml` |
## The skills per theme

```{image} _static/chart-themes.svg
:alt: A horizontal bar chart of the skill count for each of the 25 themes, counted from skills.yaml.
:width: 100%
```
The difficulty mix and the permission surface are counted the same way:

```{image} _static/chart-difficulty.svg
:alt: A horizontal bar chart of the beginner, intermediate, and advanced skill counts.
:width: 100%
```

```{image} _static/chart-permissions.svg
:alt: A horizontal bar chart of how many skills grant each of the four permission keys.
:width: 100%
```
## Where things run
| Surface | What you get | Where it lives |
| --- | --- | --- |
| 🌐 **Project site** | The searchable skill browser, the how-tos, and the quickstart — published on every push to the default branch. | [hossambalaha.github.io/SkillStack](https://hossambalaha.github.io/SkillStack/) |
| 📖 **This documentation** | The exhaustive manuals you are reading. | [docs/ on GitHub](https://github.com/HossamBalaha/SkillStack/tree/main/docs) |
| 🧠 **The library** | The 376 skills and the maestro — plain Markdown, no install. | The repository itself |
| 🔌 **MCP server** | `list_skills`, `search_skills`, `get_skill`, `route_task` for any MCP-aware client. | `mcp-server/` |
## Indices
- {ref}`genindex`
- {ref}`search`
## The full table of contents

```{toctree}
:hidden:
:maxdepth: 2

getting-started
QUICKSTART
use-cases
COOKBOOK
authoring-guide
reference/scripts-reference
reference/frontmatter-reference
reference/site-reference
by-tag
GOVERNANCE
ROADMAP
SECURITY
threat-model
data-privacy
FAQ
COMPARISON
changelog-skills
Coverage
changelog/0.3.0
changelog/0.2.0
changelog/0.1.0
```
