---
name: data-warehouse-performance-tuner
description: "Optimize SQL queries, materialized views, clustering keys, and distribution in cloud data warehouses with measured before/after evidence. Use this skill when asked to speed up slow warehouse queries, tune clustering and distribution keys, design materialized views, reduce warehouse costs through query optimization, or review a warehouse schema for performance."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [query-optimization, clustering-keys, materialized-views, distribution, warehouse-tuning]
related: [cloud-data-architecture/data-lakehouse-designer, business-intelligence/sql-query-optimizer, cloud-data-architecture/cloud-cost-optimizer]
prerequisites: []
outputs: [sql, python, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Data Warehouse Performance Tuner

## When To Use

- Dashboards and reports run slowly on the warehouse.
- Warehouse credit consumption grows with query volume.
- Clustering, distribution, or sort keys need choosing.
- Materialized views need design and refresh strategy.
- A schema review must include performance, not just modeling.

## Workflow

1. Capture the workload: top queries by time and by credits, with their frequencies and origins.
2. Read the query plans: the plan explains the time; guessing does not.
3. Fix the cheap wins first: SELECT-star elimination, predicate pushdown, and joining on typed, non-function-wrapped keys.
4. Choose clustering keys from the predicates that actually filter: low-cardinality, frequently-filtered columns.
5. Choose distribution or partitioning to minimize data movement: join keys and large-scan patterns decide.
6. Design materialized views for repeated aggregations, with refresh schedules that keep them honest.
7. Fix data skew: monitor partition sizes; a hot key needs salting or isolation.
8. Set result caching and its invalidation: identical queries should not recompute.
9. Measure before and after per change: query time, credits, and the workload mix.
10. Codify the wins: the top-query checklist runs as a lint on new queries in CI.

## Inputs

- Warehouse query history with times, credits, and frequencies.
- The schema and its data distribution statistics.
- Performance targets per workload (dashboard, ETL, ad hoc).
- Cost constraints on warehouse sizing.

## Outputs

- A workload analysis: top queries by time and credits.
- Tuning changes with before/after measurements per change.
- Clustering and distribution decisions with their evidence.
- A query lint checklist wired into CI.

## Key Rules

- The query plan is read before any recommendation; tuning without plans is superstition.
- One change at a time, measured; stacked changes cannot be attributed.
- Clustering keys come from the real predicate distribution, not from the primary key by reflex.
- Distribution minimizes movement for the dominant join, not for the theoretical average.
- Materialized views declare their freshness window; stale views answer questions wrongly.
- Skew is monitored: one hot key can own a whole partition's runtime.
- Credits are reported next to seconds; a faster-but-costlier query needs justification.
- Every win lands in the CI lint so it is not re-broken next sprint.

## Examples

```sql
-- Workload-driven tuning examples with measurement comments.

-- 1. Predicate pushdown: filter before the join, on raw columns.
-- Before: function-wrapped join key forces a full scan + broadcast.
--   SELECT ... FROM orders o JOIN customers c ON UPPER(o.email) = UPPER(c.email);
-- After: join on typed keys; the filter pushes down to the scan.
SELECT o.order_id, c.customer_id
FROM   orders o
JOIN   customers c ON o.customer_ref = c.customer_ref   -- typed, no wrapping
WHERE  o.order_date >= DATE '2026-12-01';               -- sargable predicate

-- 2. Clustering decision (evidence: 82% of queries filter order_date,
--    then customer_ref; cardinality order_date < customer_ref).
-- ALTER TABLE orders CLUSTER BY (order_date, customer_ref);

-- 3. Materialized view for the repeated daily-rollup dashboard.
--    Freshness window: up to 1 hour (refresh hourly) — documented.
CREATE MATERIALIZED VIEW mv_daily_revenue AS
SELECT order_date, region, SUM(amount_cents) AS revenue_cents, COUNT(*) AS order_count
FROM   orders
WHERE  order_status = 'completed'
GROUP  BY order_date, region;

-- 4. Skew handling: the top-1 customer is 30% of rows in the join;
--    isolate the hot key instead of salting everything.
--   WITH hot AS (SELECT ... WHERE customer_ref = 'C-001'),
--        rest AS (SELECT ... WHERE customer_ref <> 'C-001')
--   SELECT ... FROM hot UNION ALL SELECT ... FROM rest;
```
