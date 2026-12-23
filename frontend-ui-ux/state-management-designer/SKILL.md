---
name: state-management-designer
description: "Choose and implement state management appropriate to app complexity: state taxonomies, local versus server state, and migration from over-engineered stores. Use this skill when asked to choose a state management approach, structure app state, migrate away from a bloated store, or decide what state lives where."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [state-management, state-taxonomy, server-state, data-fetching, architecture]
related: [frontend-ui-ux/component-library-architect, frontend-ui-ux/frontend-testing-strategist, frontend-ui-ux/frontend-build-optimizer]
prerequisites: []
outputs: [typescript, markdown]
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

# State Management Designer

## When To Use

- A new app needs a state architecture chosen deliberately.
- An existing store became a dumping ground and needs untangling.
- Server state and client state are conflated and failing.
- State updates race or cascade mysteriously.
- The team debates Redux versus Context versus the framework store for the third time.

## Workflow

1. Classify the state first: server data (owned by the backend), URL state (shareable), session state (client-only), and ephemeral UI state.
2. Give each class its natural home: server data to a cache library, URL to the router, session to a small store, ephemeral to components.
3. Start minimal: local component state and lifted state carry a surprising distance; a global store joins when prop drilling demonstrably hurts.
4. Model server state as a cache, not a copy: staleness, revalidation, and invalidation are the cache's problems, not the store's.
5. Define the update discipline: single-direction data flow, actions named for what happened, and derived state computed, never stored.
6. Normalize nested entities where lookups happen; keep the denormalized shape for pure display.
7. Plan optimistic updates with rollback: the UI responds instantly and reconciles with the server truth.
8. Migrate the bloated store incrementally: extract one domain at a time, behind the same component API.
9. Test the state logic as pure functions: reducers and selectors are unit-testable without rendering.
10. Document the state map: which class lives where — the map prevents the next dumping ground.

## Inputs

- The app's data flows and their complexity.
- The framework and its built-in primitives.
- The existing store (if migrating) and its pain points.
- Team familiarity with candidate approaches.

## Outputs

- A state taxonomy mapping every class to its home.
- A minimal-start architecture with the scaling path.
- Server-state caching with invalidation and optimistic updates.
- A migration plan extracting domains incrementally.

## Key Rules

- State is classified before it is stored; a global store for URL state is an architecture smell.
- Server state is a cache: revalidation and invalidation are solved problems — use the cache library.
- The simplest thing that works ships first; the store is earned by demonstrated prop-drilling pain, not by anticipation.
- Derived state is computed, never stored twice; two sources of truth means one is wrong.
- Actions name events in the past tense ('orderSubmitted'), not DOM whispers ('buttonClicked').
- Optimistic updates ship with rollback; hope is not a reconciliation strategy.
- Store logic is pure and unit-tested without rendering; components stay thin.
- Every migration step leaves the app working; big-bang store rewrites are how state projects die.

## Examples

```typescript
// State taxonomy: each class in its natural home.

// 1. SERVER STATE — a cache with revalidation, not a copy in a store.
type OrdersQuery = {
  data: Order[] | undefined;         // cached server truth
  isStale: boolean;                  // revalidate when true
  invalidate: () => void;            // called after mutations
};

// 2. URL STATE — the router owns it; shareable by design.
//    /orders?status=open&sort=created  <- filter state lives here,
//    not in a store: refresh and share both work for free.

// 3. SESSION STATE — small, client-only, one store slice.
type SessionSlice = {
  theme: "light" | "dark";
  sidebarOpen: boolean;
};

// 4. EPHEMERAL UI STATE — component-local, dies with the component.
//    const [isHovered, setIsHovered] = useState(false);

// Derived state is computed, never stored:
function selectOpenOrders(orders: Order[] | undefined): Order[] {
  return (orders ?? []).filter(function (order) {
    return order.status === "open";
  });
}

// Optimistic update with rollback:
async function submitOrder(order: DraftOrder, cache: OrdersQuery) {
  const previous = cache.data;
  cache.mutateOptimistic(function (orders) {
    return [...(orders ?? []), orderAsPending(order)];
  });
  try {
    await api.submitOrder(order);
    cache.invalidate();              // reconcile with server truth
  } catch (error) {
    cache.mutateOptimistic(function () { return previous; });   // rollback
    throw error;
  }
}
```
