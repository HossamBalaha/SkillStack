---
name: frontend-security-hardener
description: "Implement Content Security Policy, prevent XSS and CSRF in web apps, and harden client-side code against injection and data exposure. Use this skill when asked to add a CSP, prevent XSS, implement CSRF protection, secure a frontend against injection, or harden client-side authentication flows."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [csp, xss-prevention, csrf, content-security-policy, client-security]
related: [frontend-ui-ux/component-library-architect, cloud-data-architecture/cloud-security-posture-auditor, ai-security-compliance/llm-output-sanitizer]
prerequisites: []
outputs: [javascript, yaml, markdown]
difficulty: advanced
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Frontend Security Hardener

## When To Use

- A web app needs a Content Security Policy.
- XSS vectors (dangerouslySetInnerHTML, innerHTML, eval) need eliminating.
- CSRF protection needs implementing correctly.
- Client-side tokens or data are exposed and need securing.
- Security headers need configuring for a frontend deployment.

## Workflow

1. Inventory the injection surfaces: innerHTML sinks, dangerouslySetInnerHTML, eval-family functions, URL-based sinks, and postMessage handlers.
2. Deploy the CSP in report-only mode first: collect violation reports, fix or allowlist, then enforce.
3. Write the CSP tightly: default-src 'self'; nonces or hashes for inline scripts; no wildcard directives; frame-ancestors for clickjacking.
4. Eliminate XSS by construction: render as text, sanitize only rich text with a configured sanitizer, and never build HTML by concatenation.
5. Implement CSRF where cookies authenticate: tokens per session, SameSite cookies, and Origin verification — defense in depth.
6. Harden postMessage: validate origin on receive, target origin explicitly on send; wildcard targets are removed.
7. Keep secrets out of the client: anything in the bundle is public — API keys move behind a backend proxy.
8. Add the security headers: HSTS, X-Content-Type-Options, Referrer-Policy, and Permissions-Policy per the app's needs.
9. Handle third parties deliberately: every external origin in the CSP is an allowance with a business justification.
10. Monitor violations in production: CSP reports flow to logging with alerting on new violation patterns.

## Inputs

- The frontend codebase and its framework.
- The deployment architecture (CDN, headers control).
- Third-party scripts and their origins.
- Authentication mechanism (cookies versus tokens).

## Outputs

- An enforced CSP with nonce-based inline script policy.
- XSS elimination by construction with a sanitization standard for rich text.
- CSRF protection appropriate to the auth mechanism.
- Security headers and production violation monitoring.

## Key Rules

- CSP ships report-only first; enforcing an untuned CSP is a self-inflicted outage.
- default-src 'self' with nonces; unsafe-inline and unsafe-eval are findings, not conveniences.
- Render as text by default; the sanitizer runs only on rich text with an explicit allowlist config.
- postMessage validates the sender's origin and names the target origin; wildcards are removed.
- Nothing secret ships in the bundle; the client is hostile territory by definition.
- CSRF defense matches the auth: cookies get tokens plus SameSite; bearer headers are already CSRF-resistant.
- Every CSP allowance for a third party has a justification recorded beside it.
- CSP violations are monitored in production; the policy is living, not laminated.

## Examples

```yaml
# Content Security Policy build configuration.
csp:
  mode: "enforce"                      # was report-only for 2 weeks
  report_only_uri: "https://csp-logs.internal/report"
  directives:
    default-src: ["'self'"]
    script-src: ["'self'", "nonce-{RANDOM}"]   # no unsafe-inline, ever
    style-src: ["'self'", "nonce-{RANDOM}"]
    img-src: ["'self'", "data:", "https://cdn.example.com"]
    font-src: ["'self'"]
    connect-src: ["'self'", "https://api.example.com"]
    frame-ancestors: ["'none'"]                # clickjacking
    object-src: ["'none'"]
    base-uri: ["'self'"]
    form-action: ["'self'"]
  third_party_justifications:
    "https://cdn.example.com": "product images; owned CDN, 2026-11-04"

headers:
  strict-transport-security: "max-age=63072000; includeSubDomains; preload"
  x-content-type-options: "nosniff"
  referrer-policy: "strict-origin-when-cross-origin"
  permissions-policy: "camera=(), microphone=(), geolocation=()"

xss_rules:
  inner_html_sinks: "forbidden in review; rich text goes through DOMPurify with the shared config"
  url_sinks: "validate scheme against allowlist (http, https, mailto) before href assignment"
  templating: "framework auto-escaping stays on; raw HTML requires a code-owner comment"

csrf:
  auth_type: "cookies"
  defenses: ["double-submit token per session", "SameSite=Lax", "Origin header verification"]

client_secrets:
  policy: "none in the bundle; anything shipped is public. API keys live behind the backend proxy."
```
