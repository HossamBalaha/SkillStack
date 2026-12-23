---
name: internationalization-localizer
description: "Implement i18n and l10n best practices: message extraction, pluralization, date and number formatting, RTL support, and locale testing. Use this skill when asked to internationalize an app, manage translation files, handle plurals and dates per locale, support RTL languages, or prepare a product for new markets."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [i18n, l10n, pluralization, rtl, locale-formatting]
related: [frontend-ui-ux/design-system-documenter, frontend-ui-ux/seo-frontend-optimizer, frontend-ui-ux/cross-browser-compatibility-fixer]
prerequisites: []
outputs: [typescript, json, markdown]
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

# Internationalization and Localizer

## When To Use

- An app must ship in more than one language.
- Translations need managing without string soup.
- Pluralization, dates, and numbers must format per locale.
- RTL languages (Arabic, Hebrew) must work.
- A product enters a new market and needs localization prep.

## Workflow

1. Externalize all user-facing strings from day one: message ids in code, translations in resource files — retrofitting i18n is a rewrite.
2. Choose the message format with features: ICU MessageFormat handles plurals, gender, and select; template strings do not.
3. Extract messages automatically: the extraction step finds strings in code and syncs resource files; new strings fail CI until translated.
4. Handle pluralization by the rules: CLDR plural categories (zero, one, few, many, other) per locale — Polish 'few' is not English 'other'.
5. Format dates, numbers, and currency with the platform's Intl APIs: never hand-format; locale rules are unbounded trivia.
6. Design for text expansion: English to German grows 35 percent; buttons and layouts flex or they break.
7. Support RTL structurally: logical CSS properties (margin-inline-start) and `dir` handling; mirrored layouts come from logical properties, not duplicated stylesheets.
8. Never concatenate translated fragments: translate complete sentences with placeholders; concatenated pieces produce grammar wreckage in half the locales.
9. Add pseudo-localization to CI: rendered strings padded and accented expose hardcoded text and clipped layouts before any translator is hired.
10. Test with real locales: the top-traffic locales run the E2E smoke set; locale bugs are layout and logic bugs wearing a costume.

## Inputs

- The app and its user-facing surfaces.
- The target locales and their scripts (LTR/RTL).
- The translation workflow (in-house, agency, or crowd).
- Traffic priorities for locale rollout.

## Outputs

- An i18n architecture: message extraction and resource files.
- ICU messages with proper pluralization per locale.
- Locale-aware formatting via Intl, plus RTL-safe layout.
- Pseudo-localization in CI and locale E2E coverage.

## Key Rules

- Strings are externalized from day one; retrofitting internationalization costs more than the rewrite it postpones.
- ICU MessageFormat for plurals and select; naive templates produce wrong sentences in most of the world's languages.
- Complete sentences with placeholders, never concatenated fragments — grammar does not compose.
- Intl APIs for dates, numbers, and currency; hand-rolled formatting is a museum of wrong assumptions.
- Layouts flex for 35 percent text expansion; fixed widths are pre-broken for German.
- Logical CSS properties make RTL structural, not a second stylesheet to maintain.
- Pseudo-localization runs in CI; hardcoded strings and clipped layouts fail before translators are paid.
- The top locales run the E2E smoke set; untranslated crashes are still crashes.

## Examples

```json
{
  "orders.title": {
    "description": "Page title; the count is the user's open orders",
    "message": "Your orders"
  },
  "orders.count": {
    "description": "Pluralized order count; CLDR categories required",
    "message": "{count, plural, =0 {No open orders} one {# open order} other {# open orders}}"
  },
  "orders.arrives": {
    "description": "Delivery date; uses the locale's date format",
    "message": "Arrives {date, date, long}"
  },
  "orders.total": {
    "description": "Order total in the account currency",
    "message": "Total: {total, number, ::currency/EUR}"
  }
}
```
