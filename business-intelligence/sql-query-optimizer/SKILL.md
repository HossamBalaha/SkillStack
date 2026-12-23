---
name: sql-query-optimizer
description: "Rewrite complex SQL queries for better execution plans: predicate structure, join order, window functions, and index alignment with measured speedups. Use this skill when asked to speed up a slow SQL query, analyze an execution plan, rewrite queries for the warehouse engine, or review SQL for performance before production."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [sql-optimization, execution-plans, indexes, query-rewriting, performance]
related: [cloud-data-architecture/data-warehouse-performance-tuner, business-intelligence/kpi-dashboard-designer, data-engineering/etl-pipeline-builder]
prerequisites: []
outputs: [sql, python, markdown]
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

# SQL Query Optimizer

## When To Use

- A query runs for minutes and blocks the pipeline or dashboard.
- An execution plan shows scans or spills that a rewrite would remove.
- SQL must be reviewed for performance before shipping.
- Window functions or CTEs need restructuring.
- Index or clustering decisions must follow from the query workload.

## Workflow

1. Read the plan before touching the query: scans, joins, sorts, and spills tell the story.
2. Check predicate sargability: functions wrapping indexed columns defeat indexes; rewrite to direct comparisons.
3. Reduce early: push filters before joins and aggregations so less data moves.
4. Fix join strategy: filter the small side, ensure join keys have compatible types, and watch for row explosion in many-to-many.
5. Replace correlated subqueries with joins or window functions when the plan shows per-row execution.
6. Restructure window functions: partition less when possible, and filter after the window when semantics allow.
7. Verify semantic equivalence: the rewrite returns the same rows on a representative sample — correctness before speed.
8. Measure the speedup on production-scale data; a 10x on 100 rows means nothing.
9. Align indexes and clustering with the surviving query patterns; one query's index is another query's tax.
10. Record the before/after (plan, timing, data volume) with the query so the knowledge persists.

## Inputs

- The slow query and the schema it runs against.
- The execution plan from the target engine.
- Production-scale data volume statistics.
- The engine's specific behaviors (MTTR of rewrites differs by warehouse).

## Outputs

- A rewritten query with the reasoning per change.
- Semantic-equivalence verification on representative data.
- Before/after execution plans and timings at production scale.
- Index and clustering recommendations tied to the workload.

## Key Rules

- The plan is read before the rewrite; optimizing without the plan is guessing with confidence.
- Sargable predicates first: functions on indexed columns are the most common silent killer.
- Correctness is verified on data before any speed claim; a fast wrong query is worse than a slow right one.
- Speedups are measured at production scale or not claimed.
- Row-explosion joins are found with counts before they melt the warehouse.
- Window function filters respect semantics: filtering after the window changes results only when intended.
- Every rewrite documents what changed and why, attached to the query in version control.
- Index recommendations account for the write cost; indexes are not free.

## Examples

```sql
-- Query optimization casebook: each rewrite with its reasoning.

-- 1. Non-sargable predicate: function wrapping kills the index.
-- BEFORE (full scan):
--   SELECT * FROM events
--   WHERE DATE_TRUNC('day', created_at) = DATE '2026-12-23';
-- AFTER (index range scan):
SELECT * FROM events
WHERE  created_at >= TIMESTAMP '2026-12-23 00:00:00'
  AND  created_at <  TIMESTAMP '2026-12-24 00:00:00';

-- 2. Correlated subquery executed per row -> join rewrite.
-- BEFORE:
--   SELECT o.*,
--     (SELECT COUNT(*) FROM events e WHERE e.customer_id = o.customer_id) AS n_events
--   FROM orders o;
-- AFTER (single pass):
SELECT o.*, COUNT(e.event_id) AS n_events
FROM   orders o
LEFT   JOIN events e ON e.customer_id = o.customer_id
GROUP  BY o.order_id;   -- order_id is the PK: functional dependency

-- 3. Filter early: join less data.
-- BEFORE: join everything, filter at the end.
-- AFTER: pre-filter the dimension in a CTE, then join.
WITH active_customers AS (
  SELECT customer_id FROM customers
  WHERE  status = 'active' AND region = 'EMEA'
)
SELECT o.order_id, c.customer_id
FROM   orders o
JOIN   active_customers c ON c.customer_id = o.customer_ref;

-- 4. Late filter after a window function (semantics preserved).
-- Rank first, then keep the top row per customer.
WITH ranked AS (
  SELECT order_id, customer_ref, amount_cents,
         ROW_NUMBER() OVER (PARTITION BY customer_ref ORDER BY amount_cents DESC) AS rn
  FROM   orders
)
SELECT order_id, customer_ref, amount_cents
FROM   ranked
WHERE  rn = 1;
```
