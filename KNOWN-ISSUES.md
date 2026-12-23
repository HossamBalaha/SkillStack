# Known Issues & Deliberate Limits

> Honest inventory of the behaviors a reader might file as defects. Each entry names the design decision behind it and, where one exists, the workaround. Anything listed here is a **documented decision**, not an undiscovered bug. For bugs actually worth filing, use the issue templates.
>
> 376 skills · 25 themes · 1 maestro · by Hossam Magdy Balaha.

---

## Routing & the maestro

| # | Behavior | Why it is this way | Workaround |
| --- | --- | --- | --- |
| 1 | The routing suite (`scripts/TestMaestro.py`) runs a **keyword matcher**, not the real LLM maestro | CI must be deterministic, offline, and fast; a real LLM call per case would be slow, costly, and flaky | The matcher is a regression tripwire: when a skill's description or tags drift, a case fails. The real routing quality comes from the agent reading `maestro/SKILL.md` |
| 2 | No keyword router is exhaustive — an exotic prompt can still misroute | The 106-case suite (90 English, 8 Arabic, 8 Chinese) and the curated hint tables encode only genuinely distinctive words and phrases | Ask the maestro for its top-3 with confidence scores, or search directly: `python scripts/Skill.py search "<query>"` or the [site search](https://hossambalaha.github.io/SkillStack/skills.html) |
| 3 | Two infographic skills exist (`visualization/infographic-summarizer` and `data-storytelling/infographic-crafter`) | They serve different inputs: compressing an existing dense document vs. designing a new one | The maestro's conflict resolver documents the boundary; both remain because both use cases are real |

## Skill content

| # | Behavior | Why it is this way | Workaround |
| --- | --- | --- | --- |
| 4 | `skills.yaml` `EstimatedTokens` values are estimates, not measured counts | They are author-declared order-of-magnitude guides for context budgeting | Treat them as ±30% signals; the site and `Skill.py show` display them as estimates |
| 5 | Only 10 skills ship a `LITE.md` condensed variant, and only the maestro ships Arabic/Chinese translations | Translation and condensation are done on demand for the highest-traffic files (the routing matcher itself now understands Arabic and Chinese prompts) | Request a translation or LITE variant via the "Skill request" issue template |

## Tests & gates

| # | Behavior | Why it is this way | Workaround |
| --- | --- | --- | --- |
| 6 | A few well-known hosts still report as `blocked` in `scripts/CheckLinks.py` | After the GET fallback, only hosts that refuse every probe (bot-walled APIs) remain — `blocked` is a classification, not a failure; the checker only fails on 404/410/5xx/DNS | Blocked ≠ broken; those endpoints are reachable in a browser |
| 7 | The link checker skips URLs inside fenced code blocks | URLs in examples are instructional placeholders, not live references | None needed — that is the correct classification |

## Platforms & environments

| # | Behavior | Why it is this way | Workaround |
| --- | --- | --- | --- |
| 8 | The site's skill-browser search requires JavaScript | A 376-skill instant search over a generated index cannot work meaningfully without client-side JS on a static host | Every page carries a no-JS fallback: the landing page and the browser both link the static quickstart, the how-to cookbook, and the GitHub master index — the README master index is the no-JS skill catalog |

## Releases & versions

| # | Behavior | Why it is this way | Workaround |
| --- | --- | --- | --- |
| 9 | Pushing a `v*` tag whose version does not match `CITATION.cff` fails the release workflow | The citation file, the archive, and the release page must never drift apart | Bump `CITATION.cff` first, then tag: `git tag -a v0.2.1 -m "..." && git push origin v0.2.1` |
| 10 | The release archive is named `skillstack-vX.Y.Z.zip` — no build timestamps | Timestamped artifact names (`X_0.2.0_2026-12-16_0429.zip`) are unsearchable and collide in mirrors | None needed — this is the intended naming |
| 11 | The audit log (`.audit-log.jsonl`) is never committed | It is local session state | Inspect locally: `make audit-show` |

---

*Found something that is NOT on this list and looks unintended? Open an issue with the "Skill issue" or "Docs errata" template — real bugs get fixed, documented decisions get referenced here.*
