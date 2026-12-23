---
name: citation-style-converter-lite
description: Convert bibliographies and inline citations between IEEE, APA, Chicago, Vancouver, and MLA while keeping citekeys and the bibliography in sync. Triggers on "retarget to another journal", "IEEE to APA", "biblatex style switch", "renumber references".
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: writing-citation

lite: true
full_version: citation-style-converter/SKILL.md
language: en
---

# Citation Style Converter (Lite)

> Condensed version. Load `citation-style-converter/SKILL.md` for the full workflow.

Re-targets a manuscript to a different citation style: normalize to a canonical `.bib`, switch the biblatex style and
inline macros, and verify no entry was dropped or duplicated.

## Top 3 Workflow Steps

1. Identify the source style from the inline citations and a sample entry; identify the target style from the
   journal's author guide.
2. Normalize to a canonical `.bib` (parse author, year, title, container, pages, DOI), then switch the biblatex
   style (`style=ieee`, `style=apa`, `style=chicago`) and the inline macros (`\cite`, `\citep`/`\citet`,
   `\autocite`).
3. Re-render, confirm the ordering rule (alphabetical for APA/MLA/Chicago; citation order for IEEE/Vancouver), and
   diff source vs. target to prove no entry was dropped or duplicated.

## Top 3 Key Rules

1. **Citekeys never change** — the style changes around them; a dropped or duplicated entry is a conversion defect.
2. **Ordering follows the style** — IEEE/Vancouver renumber by citation order; APA/MLA/Chicago sort alphabetically.
3. **Emit the pair** — the converted `.tex`, the new `.bib`, and a side-by-side style comparison so the diff is
   reviewable.
