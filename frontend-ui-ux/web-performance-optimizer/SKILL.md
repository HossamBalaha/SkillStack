---
name: web-performance-optimizer
description: "Improve Core Web Vitals through lazy loading, code splitting, resource hints, and bundle analysis with measured field and lab data. Use this skill when asked to speed up a website, improve LCP, CLS, or INP, reduce bundle size, or set up performance monitoring with budgets."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [core-web-vitals, lcp, cls, code-splitting, performance-budgets]
related: [frontend-ui-ux/frontend-build-optimizer, frontend-ui-ux/responsive-design-enforcer, frontend-ui-ux/pwa-converter]
prerequisites: []
outputs: [javascript, markdown, json]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Web Performance Optimizer

## When To Use

- Core Web Vitals fail and search ranking or conversion suffers.
- LCP, CLS, or INP needs diagnosis and improvement.
- Bundles are huge and code splitting needs planning.
- Performance budgets need setting and enforcement.
- Field data and lab data disagree and both need interpretation.

## Workflow

1. Measure field data first (real user monitoring): LCP, CLS, and INP at p75 by device class and page template — field data is the truth lab data approximates.
2. Attribute each metric to its causes: LCP to the largest element's resource chain, CLS to layout-shifting elements, INP to long tasks during interaction.
3. Attack LCP: preload the hero resource, prioritize the critical path, and remove render-blocking chains.
4. Attack CLS: size media containers, reserve space for late-loading embeds, and never insert content above existing content.
5. Attack INP: break long tasks, defer non-critical work, and reduce main-thread work on interaction.
6. Split code by route and interaction: the initial bundle ships the initial view; the rest loads on demand with prefetch for likely paths.
7. Lazy-load below-the-fold media and third parties with facades: embeds load on intent, not on page load.
8. Set performance budgets per template: bundle size, LCP, and TTFB thresholds enforced in CI.
9. Re-measure after each change: lab scores guide, field p75 decides.
10. Monitor continuously: vitals dashboards with alerts on budget breach; performance decays without a ratchet.

## Inputs

- Field data (RUM or search console) per template and device.
- Lab tooling and CI integration points.
- The bundle and dependency inventory.
- Third-party scripts on the pages.

## Outputs

- A field-data diagnosis: p75 vitals per template with causes attributed.
- Prioritized fixes for LCP, CLS, and INP with their mechanisms.
- A code-splitting and lazy-loading plan.
- Performance budgets enforced in CI with monitoring alerts.

## Key Rules

- Field data at p75 is the referee; lab scores are practice metrics.
- Every fix names its metric and mechanism: 'preload hero image to cut LCP by the preload savings', not 'make it faster'.
- One change at a time, re-measured; stacked optimizations cannot be attributed.
- Third parties get facades or exit; a chat widget that owns 40 percent of LCP is a business decision to make explicitly.
- CLS fixes reserve real space; content jumping to load faster is a trade users feel.
- Budgets are enforced in CI, not pinned in wikis; a budget that cannot fail is a decoration.
- INP is diagnosed on interaction paths, not page load; the two are different workloads.
- Vitals are monitored continuously with alerts; performance is a ratchet, not a project.

## Examples

````html
<!-- Core Web Vitals fixes: LCP, CLS, INP mechanisms. -->

<!-- LCP: preload the hero resource and drop the render-blocking chain. -->
<link rel="preload" as="image" href="/hero.avif"
      imagesrcset="/hero-480.avif 480w, /hero-1080.avif 1080w"
      imagesizes="100vw" fetchpriority="high">

<!-- CLS: intrinsic sizing reserves the space before the image loads. -->
<img src="/hero-1080.avif" width="1080" height="608"
     alt="Product overview" decoding="async">

<!-- CLS: late embeds get a sized facade, not a surprise insertion. -->
<div class="video-facade" style="aspect-ratio: 16 / 9"
     data-video-id="abc123">
  <button aria-label="Play video">Play</button>
</div>
<script>
  // INP + CLS: the embed loads on intent, inside the reserved space.
  document.querySelector(".video-facade")?.addEventListener("click", function () {
    import("/lazy/video-embed.js").then(function (embed) {
      embed.mount("abc123");
    });
  }, { once: true });
</script>

<!-- INP: break the long task — defer non-critical work to idle. -->
<script>
  scheduler.postTask ? scheduler.postTask(warmAnalyticsCache, { priority: "background" })
                      : setTimeout(warmAnalyticsCache, 2000);
</script>

<!-- Budgets (enforced in CI): initial JS <= 170KB gzip, LCP <= 2.5s p75. -->
````
