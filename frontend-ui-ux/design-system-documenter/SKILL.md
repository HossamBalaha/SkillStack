---
name: design-system-documenter
description: "Create comprehensive documentation for UI components and design systems: usage guidelines, props APIs, accessibility notes, and living examples. Use this skill when asked to document a component library, write usage guidelines, build a docs site for a design system, or keep component docs from rotting."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [documentation, design-systems, usage-guidelines, api-docs, living-docs]
related: [frontend-ui-ux/component-library-architect, visualization/publication-figure-maker, project-tooling/readme-generator]
prerequisites: []
outputs: [markdown, typescript, yaml]
difficulty: intermediate
estimated_tokens: 1600
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Design System Documenter

## When To Use

- A component library needs documentation people can actually use.
- Usage guidelines need writing with do and don't examples.
- Component docs rot after every API change.
- A design system docs site needs structuring.
- Accessibility guidance needs documenting per component.

## Workflow

1. Document every component with the four essentials: purpose (when to use, when not), API (props with types and defaults), accessibility notes, and live examples.
2. Write do and don't pairs: a correct example beside a common misuse — the pair teaches faster than any paragraph.
3. Generate the API table from the types: hand-written prop tables rot within one release.
4. Make examples live: code rendered beside its source; a broken example fails CI, not a reader's patience.
5. Document composition patterns: how components combine — the gap between components and products is where docs earn their keep.
6. Include the design rationale: why the default is what it is; rationale survives redesigns, specs do not.
7. Version the docs with the library: every prop change updates the docs in the same commit, enforced by CI.
8. Add migration notes per deprecation: what changed, why, and the codemod that fixes it.
9. Structure the site by task: getting started, components, patterns, tokens — with search that actually works.
10. Measure usage: page analytics show which docs are read; unread docs get rewritten or retired.

## Inputs

- The component library and its source of truth (types).
- The docs infrastructure (or requirements to choose).
- Existing usage patterns from consuming products.
- The audience mix (designers and engineers).

## Outputs

- Per-component docs: purpose, API, accessibility, live examples.
- Do-and-don't example pairs for common misuses.
- Generated API tables from the type source.
- CI enforcement keeping docs and code in lockstep.

## Key Rules

- Every component documents purpose, API, accessibility, and a live example — four sections, no exceptions.
- API tables generate from types; hand-maintained prop tables are pre-rotted.
- Examples are live and fail CI when broken; a screenshot of how it used to look is archaeology.
- Do-and-don't pairs ship for the top misuses; prose without examples is furniture.
- Docs change in the same commit as the API, enforced by CI — drift is a build failure.
- Deprecations document the migration and the codemod; a rename without a path is a break with paperwork.
- Design rationale is recorded; the why outlives the what.
- Docs usage is measured; unread pages get rewritten or removed.

## Examples

````markdown
## Button

**Purpose.** Trigger an action the user initiates. For navigation,
use `Link`. For submitting a form, use `type="submit"`.

**When not to use.** Not for navigation; not for toggling state
(that's `Switch`); not inside another interactive element.

### Do and don't

**Do** — one clear verb per button:
```tsx live
<Button intent="primary" onClick={deleteDraft}>Delete draft</Button>
```

**Don't** — vague labels or icon-only buttons without a name:
```tsx live
<Button><TrashIcon /></Button>            // accessible name missing
<Button>OK</Button>                        // what does OK do?
```

### API

| Prop | Type | Default | Notes |
|---|---|---|---|
| `intent` | `"primary" \| "secondary" \| "danger"` | `"secondary"` | `danger` requires a confirmation flow |
| `size` | `"sm" \| "md" \| "lg"` | `"md"` | |
| `disabled` | `boolean` | `false` | also blocks form submission |
| `loading` | `boolean` | `false` | shows spinner, keeps width stable |

*(This table is generated from `ButtonProps` at build time.)*

### Accessibility

- Reachable and operable by keyboard; visible focus indicator.
- `loading` sets `aria-busy` and keeps the label announced.
- Icon-only buttons require `aria-label`; the lint rule enforces it.

### Design rationale

The default `intent` is `secondary`: primary actions are a
decision, not a default. This is why forms render with exactly one
primary button in our patterns.
````
