# Intellectual Property & Ideas Protection Notice

**Project:** SkillStack — the composable skill library with a maestro orchestrator
**Author & rights holder:** Hossam Magdy Balaha (h3ossam@gmail.com)
**Effective:** 2026 (applies to every release, tag, and distribution from the first commit forward)

---

## 1. Plain-language summary

SkillStack is **open source, not open merchandise**.

The **skill content** — every `SKILL.md`, its workflow, key rules, examples, tags, and the maestro's routing design — is published for study, teaching, personal, academic, and other **non-commercial** use under [CC BY-NC 4.0](./LICENSE): you may read it, run it, learn from it, fork it privately, and share it with proper attribution.

The **code and tooling** — the scripts, the MCP server, the docs system, the site — are published under the [MIT License](./LICENSE) so engineers can reuse them freely.

The **ideas** behind the library — the composability model, the maestro routing architecture, the theme taxonomy, the skill-authoring conventions, and the curriculum of 376 skills summarized in §4 — are **not** licensed for commercial re-expression. Openness of the implementation is a donation of *access*, not a donation of *authorship*, and it is never a waiver of the authorship itself.

Stated plainly, because it is the most misunderstood point about this repository: **the library is open for learning; it is not a free commercial product line.** Reading these files grants understanding, not a license to repackage the same work — or a light rewording of it — into another product, service, paid course, or dataset. Creativity is investment: the author invested years of research practice and design decisions into these workflows, and this notice reserves that investment while still letting everyone learn from and teach with the open implementation.

If you want to use the skill content commercially — in a product, a service, a paid course, a benchmark, or a derivative work — you need separate written permission first (§8).

---

## 2. The two layers, precisely

| Layer | What it covers | License | Commercial use |
| --- | --- | --- | --- |
| **Skill content** | All `SKILL.md`, `LITE.md`, `SKILL.ar.md`, `SKILL.zh.md` files under the 25 theme folders and `maestro/` | CC BY-NC 4.0 | Not permitted without written permission |
| **Code and tooling** | `scripts/`, `mcp-server/`, `docs/`, `site/`, build files, configuration | MIT | Permitted with attribution |
| **Ideas and design** | The composability model, routing architecture, theme taxonomy, conventions, and skill curriculum (§4) | Reserved — no license granted | Not permitted without written permission |

---

## 3. What you MAY do with the skill content (no permission needed)

* Use SkillStack personally, in academia, in classrooms, in research, and in any non-commercial project.
* Load the skills into your own AI agents, assistants, and pipelines for non-commercial work.
* Quote, excerpt, and teach from the skills with attribution.
* Fork the repository privately and adapt skills to your own needs.
* Share verbatim or adapted copies under the same CC BY-NC 4.0 terms, with credit preserved.
* Use the MIT-licensed tooling (scripts, MCP server, generators) in any project, including commercial ones, under MIT.

## 4. What is reserved (permission required)

The following are the original, authored elements of this work. They are disclosed so the library can be learned from; disclosure here is not a waiver:

1. The **maestro orchestration design** — the front-door router, the theme classification table, the confidence-scoring heuristic, the fallback chain, and the conflict-resolver decision tree.
2. The **theme taxonomy** — the 14-theme organization of the skill space and the boundary definition of each theme.
3. The **skill-authoring conventions** — the six-section skill contract (When To Use → Workflow → Inputs → Outputs → Key Rules → Examples, with an optional References section), the frontmatter schema, and the lint rules that enforce them.
4. The **skill curriculum** — the specific selection, decomposition, and interconnection of 376 skills, including the `related`/`prerequisites` graph and the documented skill chains.
5. The **composability model** — the drop-any-theme guarantee, non-numbered routing by folder name, and the chain discipline.

Clean-room reimplementation of *general ideas* (for example: "skills can be markdown files an agent loads on demand") is not restricted by this notice — copyright has never protected ideas, only expression. What is reserved is the *specific expression and curation* of this work: copying or closely paraphrasing the skill texts, the taxonomy, or the curriculum into a competing product, or repackaging this library as your own.

## 5. Attribution requirements

When you share or adapt the skill content, you must:

1. Credit **"Hossam Magdy Balaha — SkillStack"** with a link to the repository (`https://github.com/HossamBalaha/SkillStack`).
2. State the license (CC BY-NC 4.0) and link to it.
3. Indicate whether and what you changed.
4. Keep this notice and the repository `NOTICE` with redistributed copies.

## 6. Trademarks and names

"SkillStack", the SkillStack logo, and the maestro name are project names of the author's work. Third-party product names referenced inside skills (frameworks, libraries, services) belong to their respective owners and are referenced by name for interoperability and education only — see the `NOTICE` trade-names section.

## 7. Enforcement and good faith

The author reserves the right to enforce this notice where it is violated. If you are unsure whether your use is commercial, or you found a use of this work you believe needs permission, write first (§8) — good-faith inquiries are always answered, and permissions are often granted for worthy causes with proper credit.

## 8. Contact for permissions

* **Email:** h3ossam@gmail.com
* **Repository issues (non-confidential):** `https://github.com/HossamBalaha/SkillStack/issues`
* **Author portfolio:** `https://hossambalaha.github.io/`

---

*This notice is part of the repository's governance set. It does not replace the `LICENSE`; it explains and reinforces it. Where any conflict appears between this notice and the license text, the license text governs the legal terms and this notice governs the author's intent.*
