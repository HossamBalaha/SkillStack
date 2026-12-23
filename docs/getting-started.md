
# Getting started

```{admonition} TL;DR
Everything you need for the first ten minutes: what SkillStack is, how to load the maestro, how a task routes, how to chain skills, and how to search from the terminal or the site. No install, no daemon, no API key.
```
## What SkillStack is
SkillStack is a composable library of **376 skills** organized into **25 independent theme folders** that an LLM agent loads on demand. A **maestro orchestrator** at the root classifies any incoming task and routes it to the correct theme and skill — you never guess which skill to load.
The themes are non-numbered and self-contained: drop, swap, or rename any of them and the rest still routes correctly, because the maestro routes by folder name, not by ordinal.
| Step | What you do | Time |
| --- | --- | --- |
| 1 | Point your agent at `maestro/SKILL.md` | 10 seconds |
| 2 | Describe the task in plain language | 10 seconds |
| 3 | The maestro names the theme and skill to load | instant |
| 4 | Your agent loads that skill's `SKILL.md` and follows it | the rest |
## Step 1 — Load the maestro
Open **`maestro/SKILL.md`** first. It is the front door to the entire stack and the only file the agent must read before any task. It contains the 25-theme routing table, the conflict-resolution rules, and the special note on the repo's strict Python style.

```bash
# The single entry point — read this before anything else.
maestro/SKILL.md
```
That is the whole setup. No install, no daemon, no API key. The maestro is plain Markdown the agent reads and follows.
## Step 2 — Route a sample task
The maestro classifies each task into exactly one of 25 themes, then picks the skill inside that theme whose `description` best fits.

```{mermaid}
flowchart LR
    A["Describe the task<br/>in plain language"] --> B["maestro/SKILL.md"]
    B --> C["Classify into one<br/>of the 25 themes"]
    C --> D["Pick the skill whose<br/>description fits best"]
    D --> E["Load theme/skill/SKILL.md"]
    E --> F["Follow the workflow<br/>and produce artifacts"]
```
Three concrete routes:
| You say | The maestro routes to |
| --- | --- |
| "Draft the methods section of my paper in LaTeX" | `academic-research/journal-manuscript-writer` |
| "Verify every DOI in my bibliography is real" | `writing-citation/doi-verifier` |
| "Check if this LLM response contains hallucinated facts" | `ai-output-judgement/hallucination-detector` |
## Step 3 — Chain skills for bigger jobs
When a task spans multiple themes, ask the maestro for an ordered chain: the primary artifact's skill first, then prerequisites and follow-ups. Twenty complete chains are documented in the {doc}`COOKBOOK` — for example:
> "Build a RAG pipeline and check for hallucinations" → `data-engineering/etl-pipeline-builder` → `ml-engineering/inference-pipeline-builder` → `ai-output-judgement/groundedness-verifier` → `ai-output-judgement/hallucination-detector`
## Step 4 — Search when you know the concept
| How | Where |
| --- | --- |
| The searchable site | [hossambalaha.github.io/SkillStack/skills.html](https://hossambalaha.github.io/SkillStack/skills.html) |
| The CLI | `python scripts/Skill.py search "bootstrap CI"` |
| The tag index | {doc}`by-tag` |
| An MCP client (Claude Desktop, Cursor) | the `search_skills` tool — see `mcp-server/README.md` |

```bash
# List every skill, grouped by theme.
python scripts/Skill.py list

# Search by keyword (names, descriptions, tags).
python scripts/Skill.py search "watermark"

# Print a skill's full workflow to stdout.
python scripts/Skill.py show ml-engineering/hyperparameter-tuner
```
## Where to go next
| You want to… | Go to |
| --- | --- |
| Follow a complete recipe | {doc}`COOKBOOK` |
| See what your persona loads | {doc}`use-cases` |
| Author a new skill | {doc}`authoring-guide` |
| Understand how decisions get made | {doc}`GOVERNANCE` |
| Read the limits by design | [KNOWN-ISSUES.md](https://github.com/HossamBalaha/SkillStack/blob/main/KNOWN-ISSUES.md) |
