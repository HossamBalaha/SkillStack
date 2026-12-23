---
name: pwa-converter
description: "Transform web applications into Progressive Web Apps: service worker strategy, app manifests, offline behavior, and install prompts. Use this skill when asked to make a site a PWA, implement offline support, write a service worker, add installability, or decide what a PWA adds to a given app."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [pwa, service-workers, offline, web-app-manifest, installability]
related: [frontend-ui-ux/web-performance-optimizer, frontend-ui-ux/seo-frontend-optimizer, frontend-ui-ux/frontend-security-hardener]
prerequisites: []
outputs: [javascript, json, markdown]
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

# PWA Converter

## When To Use

- A web app should work offline or install like a native app.
- A service worker needs writing with a sane caching strategy.
- Offline behavior needs designing (what works, what explains itself).
- Install prompts need implementing without nagging.
- PWA updates need a rollout strategy that does not strand users.

## Workflow

1. Decide what PWA adds to THIS app: offline access, installability, push — or nothing; a PWA without a user benefit is complexity with a badge.
2. Build the manifest completely: name, icons at every required size, theme colors, display mode, and start_url — incomplete manifests quietly fail installability.
3. Write the service worker with explicit strategies: precache the shell, network-first for navigations, stale-while-revalidate for assets, and network-only for APIs.
4. Design the offline experience honestly: what works offline is listed; what does not gets a clear offline state, not a spinny lie.
5. Cache with version discipline: cache names versioned with the release; old caches delete on activate.
6. Handle updates deliberately: detect a new worker, prompt or auto-apply, and never strand users on a half-updated shell.
7. Implement install prompts politely: the prompt fires once after engagement signals, with a dismiss memory.
8. Add background sync for mutations queued offline: the outbox pattern with conflict handling on replay.
9. Test the whole offline matrix: cold offline, warm offline, flaky network, and update-while-open.
10. Measure PWA value: install rate, offline sessions, and engagement versus the web baseline.

## Inputs

- The app and its data access patterns.
- The parts of the app that make sense offline.
- The deployment and release process.
- Push/notification requirements if any.

## Outputs

- A complete manifest with all installability requirements.
- A service worker with per-resource caching strategies.
- An honest offline experience with queued mutations.
- An update and install flow that respects the user.

## Key Rules

- The PWA earns its complexity with a named user benefit; install-for-install's-sake ships bugs, not value.
- Caching strategies are explicit per resource class; one strategy for everything is wrong for something.
- Cache names carry versions; unversioned caches serve ghosts after deploys.
- Offline states are honest: the unavailable says unavailable; a spinner offline is a lie.
- Offline mutations queue in an outbox and replay with conflict handling; silent loss is theft.
- Updates apply deliberately: detect, stage, and swap — users never see the half-updated shell.
- Install prompts fire once, after engagement, and remember dismissal; nagging is a dark pattern.
- The offline matrix is tested in CI or on a schedule; offline paths rot silently.

## Examples

```javascript
// Service worker: per-class strategies, versioned caches, updates.

const VERSION = "app-v1.2.0";
const SHELL_CACHE = `shell-${VERSION}`;
const ASSET_CACHE = `assets-${VERSION}`;

self.addEventListener("install", function (event) {
  event.waitUntil(caches.open(SHELL_CACHE).then(function (cache) {
    // Precache the app shell only — not data, not guesses.
    return cache.addAll(["/", "/app.js", "/styles.css", "/offline.html"]);
  }));
});

self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (names) {
    // Version discipline: old caches delete on activate.
    return Promise.all(names.filter(function (name) {
      return name !== SHELL_CACHE && name !== ASSET_CACHE;
    }).map(function (name) { return caches.delete(name); }));
  }));
});

self.addEventListener("fetch", function (event) {
  const request = event.request;

  // Navigations: network-first, offline fallback to shell/offline page.
  if (request.mode === "navigate") {
    event.respondWith(fetch(request).catch(function () {
      return caches.match("/offline.html");
    }));
    return;
  }

  // Static assets: stale-while-revalidate — fast, eventually fresh.
  if (request.destination === "style" || request.destination === "script"
      || request.destination === "image") {
    event.respondWith(caches.open(ASSET_CACHE).then(function (cache) {
      return cache.match(request).then(function (cached) {
        const refresh = fetch(request).then(function (response) {
          cache.put(request, response.clone());
          return response;
        });
        return cached || refresh;
      });
    }));
    return;
  }
  // Everything else (APIs): network-only — offline gets the honest state.
});

// Update flow: the page listens for a new worker, then swaps cleanly.
self.addEventListener("message", function (event) {
  if (event.data === "skip-waiting") { self.skipWaiting(); }
});
```
