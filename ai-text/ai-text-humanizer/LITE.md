---
name: ai-text-humanizer-lite
description: Rewrite AI-sounding text to natural voice while preserving every fact, citation, date, name, and number verbatim. Triggers on "humanize this", "reads as machine-generated", "restore burstiness", "ai-text-detector flagged my draft".
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-text

lite: true
full_version: ai-text-humanizer/SKILL.md
language: en
---

# AI Text Humanizer (Lite)

> Condensed version. Load `ai-text-humanizer/SKILL.md` for the full workflow.

Strips AI tells by category, restores burstiness and varied openings, and keeps every fact byte-for-byte — verified
by re-running `ai-text-detector` on the output.

## Top 3 Workflow Steps

1. Run `ai-text-detector` on the input and group the tells: staging, inflation, rhythm, formatting, chatbot
   residue — then apply the matching specialized remover per group.
2. Rewrite for burstiness (vary sentence length, no two consecutive sentences with the same opening) while
   preserving verbatim every name, date, number, citation, DOI, URL, and quoted passage.
3. Re-run `ai-text-detector` on the rewrite; if still flagged iterate ONCE, then stop — and emit a diff summary of
   every tell removed.

## Top 3 Key Rules

1. **Facts survive byte-for-byte** — numbers, dates, names, citations, DOIs, and quotes must be identical after the
   rewrite; if a claim cannot be verified, omit or mark `[Verify Source]`, never fabricate.
2. **Voice overrides rules** — a genuine author habit (even an em-dash habit) stays; no meta-commentary ever
   appears inside the prose body.
3. **At most two passes** — a 70% improvement beats over-fitting; looping forever degrades the text.
