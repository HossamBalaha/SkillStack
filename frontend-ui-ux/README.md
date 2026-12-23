# 🎨 Frontend UI/UX

> Interfaces that work for everyone: component libraries, responsive layouts, accessibility, performance, security hardening, and design systems.
> This theme contains **15 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `frontend-ui-ux/` theme holds 15 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`accessibility-implementation`](accessibility-implementation/SKILL.md) | Code ARIA attributes, keyboard navigation, and focus management directly into components with correct semantics and tested interactions | advanced | `aria`, `keyboard-accessibility`, `focus-management`, `semantics` | `accessibility-auditor`, `component-library-architect` |
| 2 | [`animation-micro-interaction-designer`](animation-micro-interaction-designer/SKILL.md) | Add purposeful, performant animations that enhance UX: motion principles, CSS and FLIP techniques, reduced-motion support, and interaction feedback | intermediate | `animation`, `micro-interactions`, `css-transitions`, `flip` | `component-library-architect`, `web-performance-optimizer` |
| 3 | [`component-library-architect`](component-library-architect/SKILL.md) | Design scalable, accessible, and themeable UI component systems: API design, composition patterns, theming architecture, and versioning | advanced | `component-library`, `design-systems`, `api-design`, `theming` | `design-system-documenter`, `state-management-designer` |
| 4 | [`cross-browser-compatibility-fixer`](cross-browser-compatibility-fixer/SKILL.md) | Resolve rendering and behavior inconsistencies across browsers: feature detection, progressive enhancement, polyfill strategy, and testing matrices | intermediate | `cross-browser`, `feature-detection`, `polyfills`, `progressive-enhancement` | `responsive-design-enforcer`, `visual-regression-tester` |
| 5 | [`design-system-documenter`](design-system-documenter/SKILL.md) | Create comprehensive documentation for UI components and design systems: usage guidelines, props APIs, accessibility notes, and living examples | intermediate | `documentation`, `design-systems`, `usage-guidelines`, `api-docs` | `component-library-architect`, `publication-figure-maker` |
| 6 | [`frontend-build-optimizer`](frontend-build-optimizer/SKILL.md) | Configure bundlers for minimal bundle sizes and fast builds: code splitting configuration, tree shaking, dependency analysis, and build time budgets | advanced | `bundlers`, `tree-shaking`, `code-splitting`, `build-time` | `web-performance-optimizer`, `state-management-designer` |
| 7 | [`frontend-security-hardener`](frontend-security-hardener/SKILL.md) | Implement Content Security Policy, prevent XSS and CSRF in web apps, and harden client-side code against injection and data exposure | advanced | `csp`, `xss-prevention`, `csrf`, `content-security-policy` | `component-library-architect`, `cloud-security-posture-auditor` |
| 8 | [`frontend-testing-strategist`](frontend-testing-strategist/SKILL.md) | Define the right mix of unit, component, integration, and E2E tests for frontend applications: what to test at each level, testing library principles, and CI wiring | advanced | `frontend-testing`, `testing-strategy`, `testing-library`, `component-tests` | `qa-automation-architect`, `state-management-designer` |
| 9 | [`internationalization-localizer`](internationalization-localizer/SKILL.md) | Implement i18n and l10n best practices: message extraction, pluralization, date and number formatting, RTL support, and locale testing | advanced | `i18n`, `l10n`, `pluralization`, `rtl` | `design-system-documenter`, `seo-frontend-optimizer` |
| 10 | [`pwa-converter`](pwa-converter/SKILL.md) | Transform web applications into Progressive Web Apps: service worker strategy, app manifests, offline behavior, and install prompts | advanced | `pwa`, `service-workers`, `offline`, `web-app-manifest` | `web-performance-optimizer`, `seo-frontend-optimizer` |
| 11 | [`responsive-design-enforcer`](responsive-design-enforcer/SKILL.md) | Ensure layouts adapt flawlessly across device viewports: fluid grids, container queries, breakpoints, and viewport testing matrices | intermediate | `responsive-design`, `breakpoints`, `fluid-layouts`, `container-queries` | `component-library-architect`, `cross-browser-compatibility-fixer` |
| 12 | [`seo-frontend-optimizer`](seo-frontend-optimizer/SKILL.md) | Implement semantic HTML and structured data for search visibility: crawlability, meta and Open Graph tags, JSON-LD schema, and technical SEO for SPAs | intermediate | `seo`, `structured-data`, `json-ld`, `crawlability` | `accessibility-implementation`, `web-performance-optimizer` |
| 13 | [`state-management-designer`](state-management-designer/SKILL.md) | Choose and implement state management appropriate to app complexity: state taxonomies, local versus server state, and migration from over-engineered stores | advanced | `state-management`, `state-taxonomy`, `server-state`, `data-fetching` | `component-library-architect`, `frontend-testing-strategist` |
| 14 | [`ui-ux-auditor`](ui-ux-auditor/SKILL.md) | Evaluate interfaces against heuristic principles — visibility, consistency, error handling, cognitive load — and produce prioritized, actionable improvements | intermediate | `usability-audit`, `heuristics`, `ux-review`, `cognitive-load` | `accessibility-implementation`, `accessibility-auditor` |
| 15 | [`web-performance-optimizer`](web-performance-optimizer/SKILL.md) | Improve Core Web Vitals through lazy loading, code splitting, resource hints, and bundle analysis with measured field and lab data | advanced | `core-web-vitals`, `lcp`, `cls`, `code-splitting` | `frontend-build-optimizer`, `responsive-design-enforcer` |

## Difficulty Breakdown

Across **15** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 6 skill(s)
- **Advanced** — 9 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`component-library-architect` → `accessibility-implementation` → `design-system-documenter`**
- **`web-performance-optimizer` → `frontend-build-optimizer` → `frontend-testing-strategist`**
- **`responsive-design-enforcer` → `cross-browser-compatibility-fixer` → `seo-frontend-optimizer`**

## Back to Master

← [Back to SkillStack README](../README.md)
