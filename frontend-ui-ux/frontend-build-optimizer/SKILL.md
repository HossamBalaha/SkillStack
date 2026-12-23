---
name: frontend-build-optimizer
description: "Configure bundlers for minimal bundle sizes and fast builds: code splitting configuration, tree shaking, dependency analysis, and build time budgets. Use this skill when asked to reduce bundle size, speed up builds, configure webpack or Vite, analyze dependencies, or set build performance budgets."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [bundlers, tree-shaking, code-splitting, build-time, dependency-analysis]
related: [frontend-ui-ux/web-performance-optimizer, frontend-ui-ux/state-management-designer, cloud-data-architecture/cloud-cost-optimizer]
prerequisites: []
outputs: [javascript, json, markdown]
difficulty: advanced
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

# Frontend Build Optimizer

## When To Use

- Bundles grew and nobody knows what is inside them.
- Builds take forever and CI queues form.
- Tree shaking is silently defeated by imports.
- Build-time budgets need setting.
- Dependency choices (moment versus date-fns, lodash versus native) need analysis.

## Workflow

1. Baseline the artifacts: initial bundle, per-route chunks, and build time per stage — measure before touching config.
2. Run the bundle analyzer: the top-10 modules by size explain most of the story.
3. Fix the import hygiene: named imports from ES modules, deep imports for libraries that allow them, and no namespace imports of utility libraries.
4. Configure code splitting deliberately: route-level by default, interaction-level for heavy widgets, and vendor chunks only where caching demands.
5. Hunt the silent tree-shaking killers: CommonJS transpiled packages, side effects undeclared in package.json, and dynamic requires.
6. Audit the dependencies: the moment-style full-locale imports and the lodash-everything imports get replaced with modular alternatives.
7. Tune the toolchain: persistent caching, parallel transforms, and incremental builds for local; full clean builds for CI where caching is honest.
8. Set budgets in CI: initial bundle, per-route chunk, and build time — breaches fail the build.
9. Track the trend: bundle size per release on a chart; growth is reviewed, not discovered.
10. Document the rules: the import conventions and dependency criteria live in the repo, next to the lint rules that enforce them.

## Inputs

- The bundler configuration and build pipeline.
- The dependency manifest and lockfile.
- CI infrastructure and its caching.
- The performance budget targets.

## Outputs

- A bundle analysis with per-module attribution.
- Code-splitting configuration by route and interaction.
- Import and dependency hygiene rules enforced by lint.
- CI budgets for size and build time with trend tracking.

## Key Rules

- Measure before configuring; bundle work without analysis is archaeology with a hammer.
- Named imports or the analyzer will explain why tree shaking gave up.
- Dependencies are chosen with the bundle in mind: the modular library beats the convenient monolith.
- Vendor chunks exist for caching strategy, not superstition.
- Side effects are declared in package.json or the optimizer assumes the worst.
- Build time is a budget like bundle size; CI queues are a developer-experience outage.
- CI budgets fail the build; budgets in wikis decorate.
- The size trend is on a chart and reviewed per release.

## Examples

```javascript
// Build configuration: splitting, budgets, and analysis.

// vite.config.js — route-level splitting with manual chunks for caching.
export default {
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes("node_modules")) {
            // Stable vendor chunk: cached across app releases.
            if (id.includes("react") || id.includes("scheduler")) return "vendor-react";
            if (id.includes("chart")) return "vendor-charts";    // heavy, rare
            return "vendor-misc";
          }
        },
      },
    },
    // Budgets enforced at build time — breaches fail the build.
    chunkSizeWarningLimit: 200,     // kB
    reportCompressedSize: true,
  },
};

// package.json — declare side effects so tree shaking keeps working.
// "sideEffects": ["*.css", "./src/polyfills.js"]

// The import hygiene that keeps bundles honest:
// GOOD: named import — tree shaking can see what is used.
//   import { format } from "date-fns";
// BAD: namespace import — the whole library ships.
//   import * as _ from "lodash-es";

// CI check: fail on budget breach, report the trend.
// scripts/check-bundle-size.js reads dist/manifest.json:
//   initial (gzip) <= 170 kB
//   per-route chunk (gzip) <= 60 kB
//   vendor-react (gzip) <= 45 kB
//   build time <= 90 s on CI runners
```
