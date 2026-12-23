---
name: component-library-architect
description: "Design scalable, accessible, and themeable UI component systems: API design, composition patterns, theming architecture, and versioning. Use this skill when asked to build a component library, design component APIs, set up theming with design tokens, or structure a library for multiple products."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [component-library, design-systems, api-design, theming, composition]
related: [frontend-ui-ux/design-system-documenter, frontend-ui-ux/state-management-designer, frontend-ui-ux/accessibility-implementation]
prerequisites: []
outputs: [typescript, markdown, yaml]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Component Library Architect

## When To Use

- Multiple products share UI and a library must serve them all.
- Component APIs need consistent design principles.
- Theming and design tokens need an architecture.
- The library must version without breaking consumers.
- Accessibility must be built in, not bolted on.

## Workflow

1. Design the primitive layer first: tokens, boxes, and typography — unstyled or minimally styled building blocks that never break.
2. Define the component API principles: controlled where useful, composable over configurable, and props that read like a sentence.
3. Choose composition over configuration: slots and children beat a prop for every use case.
4. Architect theming with design tokens: semantic tokens (surface, text-primary) that map to theme values; components reference semantics, never raw colors.
5. Build accessibility into the primitives: roles, keyboard behavior, and focus management ship with the component, not as a prop.
6. Design the variant system: variants for intent (primary, danger), sizes on a scale, and states as data attributes — orthogonal by construction.
7. Version semantically and deprecate visibly: codemods for renames, sunset logs for removals.
8. Set up the quality gates: visual regression per component, axe checks in CI, and API-surface snapshots that fail on accidental prop changes.
9. Document as you build: every component ships with usage examples and a playground link.
10. Run the library like a product: a roadmap, consumer feedback loop, and adoption metrics.

## Inputs

- The products to serve and their divergence.
- The design language and token structure.
- The rendering targets (web, SSR, mobile web).
- Consumer engineering capacity for adoption.

## Outputs

- A layered architecture: primitives, components, patterns.
- Component API conventions with composition patterns.
- A semantic token theming system.
- Quality gates: visual regression, accessibility, API snapshots.

## Key Rules

- Components reference semantic tokens, never raw colors; theming without refactoring depends on it.
- Composition beats configuration: a slot outranks a prop for every future use case.
- Accessibility ships inside the component; an opt-in a11y prop is an admission of failure.
- Variants are orthogonal: intent, size, and state never collapse into one boolean soup.
- API changes go through deprecation with codemods; silent breaking changes burn adopters.
- The API surface is snapshotted in CI; accidental prop changes fail the build.
- Every component ships documented with examples; undocumented components do not exist.
- The library has a roadmap and adoption metrics — it is a product, not a folder.

## Examples

```typescript
// Component API conventions: composition, tokens, and variants.

// Semantic tokens — components never touch raw colors.
type SemanticTokens = {
  "surface.default": string;
  "surface.raised": string;
  "text.primary": string;
  "text.muted": string;
  "border.subtle": string;
  "intent.primary": string;
  "intent.danger": string;
};

// Variants stay orthogonal: intent x size, states as data attributes.
type ButtonProps = {
  intent?: "primary" | "secondary" | "danger";   // meaning
  size?: "sm" | "md" | "lg";                     // scale
  disabled?: boolean;                            // state
  // Composition over configuration: children over an `iconName` prop.
  children: React.ReactNode;
};

// A composable Card: slots instead of cardTitle/cardFooter props.
function Card(props: { children: React.ReactNode }) {
  return <div className="card surface.raised" data-part="card">{props.children}</div>;
}

Card.Header = function CardHeader(props: { children: React.ReactNode }) {
  return <div className="card__header" data-part="card-header">{props.children}</div>;
};

Card.Body = function CardBody(props: { children: React.ReactNode }) {
  return <div className="card__body" data-part="card-body">{props.children}</div>;
};

// Deprecation is visible and mechanical:
// @deprecated Use `size="sm"` instead of `compact`. Removal in v4.
// codemod: rename-prop(compact -> size=sm)
```
