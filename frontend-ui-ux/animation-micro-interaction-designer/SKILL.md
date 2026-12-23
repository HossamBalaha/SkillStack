---
name: animation-micro-interaction-designer
description: "Add purposeful, performant animations that enhance UX: motion principles, CSS and FLIP techniques, reduced-motion support, and interaction feedback. Use this skill when asked to add animations to a UI, design micro-interactions, implement smooth transitions, respect reduced motion, or audit animations for performance."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [animation, micro-interactions, css-transitions, flip, reduced-motion]
related: [frontend-ui-ux/component-library-architect, frontend-ui-ux/web-performance-optimizer, frontend-ui-ux/ui-ux-auditor]
prerequisites: []
outputs: [css, typescript, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Animation and Micro-Interaction Designer

## When To Use

- A UI needs motion that clarifies rather than decorates.
- Transitions between states feel abrupt or broken.
- Animations must respect reduced-motion preferences.
- Animations must stay on the compositor and off the main thread.
- Micro-interactions (hovers, toggles, toasts) need systematic design.

## Workflow

1. Start from purpose: each animation answers a question — where did that come from, what changed, is this loading — decoration animates nothing.
2. Define the motion language: durations (100-300ms for UI), easing curves (standard, decelerate, accelerate), and distance scales; the tokens make motion consistent.
3. Prefer CSS for state transitions: transitions and keyframes run without JavaScript involvement.
4. Use FLIP for layout animations: measure, invert, play — element movement without layout thrash.
5. Animate only compositor-friendly properties: transform and opacity; width, height, and top trigger layout.
6. Design the feedback micro-interactions: hovers acknowledge, toggles confirm, toasts arrive without stealing focus.
7. Respect prefers-reduced-motion: movement reduces to opacity and color changes; nothing essential depends on motion.
8. Choreograph lists and staggers: enter stagger under 30ms per item; more is a movie, not a UI.
9. Test on low-end hardware: the mid-range phone is the real benchmark, not the developer laptop.
10. Audit with the profiler: dropped frames during animation are defects with owners.

## Inputs

- The UI states and transitions needing motion.
- The design language and brand feel.
- Target hardware range.
- Performance constraints.

## Outputs

- A motion language: durations, easings, and distances as tokens.
- CSS-first transitions with FLIP for layout changes.
- Compositor-only property animations.
- Reduced-motion variants and low-end verified performance.

## Key Rules

- Every animation states its purpose; decoration is deleted, not argued about.
- Durations live between 100 and 300 milliseconds for interaction feedback; slower reads as broken.
- Transform and opacity only; animating layout properties is a performance defect.
- prefers-reduced-motion gets a full experience: opacity and color carry the state changes.
- FLIP for movement: elements glide to where layout puts them; layout thrash is measured away.
- Staggers cap at 30ms per item; a 10-item list animates in under 300ms total.
- Feedback acknowledges without interrupting: hovers and toggles never move focus.
- Low-end hardware is the benchmark; smooth on a flagship proves nothing.

## Examples

```css
/* Motion system: tokens, compositor-only, reduced-motion. */

:root {
  --motion-fast: 120ms;
  --motion-base: 200ms;
  --motion-slow: 320ms;
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);      /* UI state changes */
  --ease-decelerate: cubic-bezier(0, 0, 0.2, 1);    /* entering elements */
  --ease-accelerate: cubic-bezier(0.4, 0, 1, 1);    /* exiting elements */
}

/* State feedback: transform and opacity only — never layout. */
.button { transition: transform var(--motion-fast) var(--ease-standard); }
.button:hover { transform: translateY(-1px); }
.button:active { transform: translateY(0) scale(0.98); }

/* List enter: stagger capped at 24ms per item. */
.list-item {
  opacity: 0;
  transform: translateY(8px);
  animation: enter var(--motion-base) var(--ease-decelerate) forwards;
  animation-delay: calc(var(--index) * 24ms);
}
@keyframes enter {
  to { opacity: 1; transform: translateY(0); }
}

/* Toast: acknowledges without stealing focus or shifting layout. */
.toast {
  position: fixed; inset-block-end: var(--space-2);
  opacity: 0; transform: translateY(12px);
  transition: opacity var(--motion-base), transform var(--motion-base);
}
.toast[data-open="true"] { opacity: 1; transform: translateY(0); }

/* Reduced motion: state changes survive as opacity/color only. */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
  .list-item { transform: none; }
  .toast { transform: none; }   /* opacity still carries the change */
}
```
