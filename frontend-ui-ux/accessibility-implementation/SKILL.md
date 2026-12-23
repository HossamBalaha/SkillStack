---
name: accessibility-implementation
description: "Code ARIA attributes, keyboard navigation, and focus management directly into components with correct semantics and tested interactions. Use this skill when asked to implement accessible components, fix ARIA misuse, manage focus in dialogs and routes, build accessible forms and tables, or write keyboard interactions."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [aria, keyboard-accessibility, focus-management, semantics, wcag-implementation]
related: [software-testing-qa/accessibility-auditor, frontend-ui-ux/component-library-architect, frontend-ui-ux/ui-ux-auditor]
prerequisites: []
outputs: [html, typescript, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Accessibility Implementation

## When To Use

- Components must be accessible at the code level.
- ARIA is being misused and needs correcting.
- Focus management in dialogs, menus, and route changes needs implementing.
- Forms need accessible labels, errors, and announcements.
- Keyboard interactions need implementing to specification.

## Workflow

1. Prefer native semantics first: a real button beats role='button'; ARIA is the fallback, not the default.
2. Implement the name-role-value contract: every interactive element has an accessible name, a correct role, and a meaningful value or state.
3. Code the keyboard interaction to specification: Tab/Enter/Space for buttons, arrows for menus and grids, Escape to dismiss — per the ARIA authoring patterns.
4. Manage focus for overlays: on open move focus to the dialog, trap it inside, and restore it to the trigger on close.
5. Announce dynamic changes with the right politeness: assertive for errors, polite for status — and never both.
6. Build forms accessibly: label association, described errors (aria-describedby), error summary focus, and programmatic association of hints.
7. Make data tables semantic: real th with scope, caption for the name, and aria-sort on sortable headers.
8. Handle focus on route change: move focus to the new page's heading and update the document title.
9. Test what you built: keyboard-only passes, screen reader passes on the big three, and automated axe checks in CI.
10. Bake the patterns into shared components so correctness is inherited, not re-earned per feature.

## Inputs

- The components or features to make accessible.
- The interaction patterns needed (menu, dialog, grid).
- The testing setup for verification.
- The WCAG level being targeted.

## Outputs

- Components with correct semantics, names, and states.
- Keyboard interactions coded to the ARIA patterns.
- Focus management for overlays and route changes.
- Accessible forms and tables with error announcement.

## Key Rules

- Native HTML first; every ARIA role on a native element must justify its existence in a comment.
- Every interactive element passes name-role-value; an unnamed button is invisible to assistive tech.
- Keyboard behavior follows the published interaction patterns; invented keybindings are bugs users cannot report.
- Focus goes into the dialog, stays trapped inside, and returns to the trigger — all three, every time.
- Announcements use the correct politeness level; assertive is for errors, and overuse trains users to ignore it.
- Errors are programmatically associated (aria-describedby) and summarized with focus management.
- Route changes move focus and update the title; silent navigation strands screen reader users.
- Accessibility lives in the shared component, inherited by every feature — not reimplemented per page.

## Examples

````html
<!-- Accessible dialog: semantics, focus, and announcements. -->

<div role="dialog" aria-modal="true" aria-labelledby="dlg-title"
     aria-describedby="dlg-desc" class="dialog">
  <h2 id="dlg-title">Delete deployment?</h2>
  <p id="dlg-desc">This action cannot be undone. Type the deployment
     name to confirm.</p>

  <label for="confirm-name">Deployment name</label>
  <input id="confirm-name" type="text" autocomplete="off"
         aria-describedby="confirm-error" aria-invalid="false">
  <p id="confirm-error" role="alert" hidden></p>

  <button type="button" data-action="cancel">Cancel</button>
  <button type="button" data-action="confirm" disabled>Delete</button>
</div>

<script>
  // Focus management: in, trapped, restored — per the ARIA pattern.
  const dialog = document.querySelector("[role='dialog']");
  const opener = document.activeElement;          // restore target

  function trapFocus(event) {
    const focusables = dialog.querySelectorAll(
      "button, input, [href], [tabindex]:not([tabindex='-1'])"
    );
    const first = focusables[0];
    const last = focusables[focusables.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault(); last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault(); first.focus();
    }
  }

  dialog.addEventListener("keydown", function (event) {
    if (event.key === "Escape") { closeDialog(); }       // dismissable
    if (event.key === "Tab") { trapFocus(event); }
  });

  // On open: focus the first field; on close: restore the opener.
  dialog.querySelector("input").focus();
  function closeDialog() {
    dialog.remove();
    opener.focus();
  }
</script>
````
