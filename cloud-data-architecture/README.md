# ☁️ Cloud Data Architecture

> The modern data platform: mesh and lakehouse patterns, streaming pipelines, data contracts, CDC, observability, and cost control.
> This theme contains **20 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `cloud-data-architecture/` theme holds 20 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`api-gateway-designer`](api-gateway-designer/SKILL.md) | Design secure, rate-limited, and monitored API gateways for data products: authentication, quotas, versioning, and analytics | advanced | `api-gateway`, `authentication`, `rate-limiting`, `versioning` | `data-mesh-architect`, `ai-access-control-designer` |
| 2 | [`cdc-pipeline-architect`](cdc-pipeline-architect/SKILL.md) | Implement Change Data Capture for real-time database synchronization: log-based replication, Debezium-style connectors, ordering guarantees, and schema evolution | advanced | `change-data-capture`, `debezium`, `replication`, `ordering` | `streaming-pipeline-builder`, `incremental-loader` |
| 3 | [`cloud-cost-optimizer`](cloud-cost-optimizer/SKILL.md) | Analyze cloud billing data and recommend rightsizing, storage tiering, and commitment purchases with measured savings estimates | intermediate | `cost-optimization`, `rightsizing`, `storage-tiering`, `commitments` | `data-archival-strategist`, `gpu-resource-allocator` |
| 4 | [`cloud-security-posture-auditor`](cloud-security-posture-auditor/SKILL.md) | Audit cloud data storage configurations for public access, encryption, and least-privilege IAM with prioritized remediation | advanced | `cloud-security`, `posture-management`, `iam-audit`, `encryption` | `ai-access-control-designer`, `infrastructure-as-code-reviewer` |
| 5 | [`data-archival-strategist`](data-archival-strategist/SKILL.md) | Define lifecycle policies for moving cold data to cheaper storage tiers with retrieval SLAs, compliance holds, and deletion automation | intermediate | `archival`, `lifecycle-policies`, `storage-tiers`, `retention` | `cloud-cost-optimizer`, `data-lakehouse-designer` |
| 6 | [`data-contract-enforcer`](data-contract-enforcer/SKILL.md) | Define and validate schema and quality contracts between data producers and consumers, with breaking-change detection and compatibility gates in CI | advanced | `data-contracts`, `schema-compatibility`, `breaking-changes`, `quality-sla` | `data-mesh-architect`, `data-schema-enforcer` |
| 7 | [`data-lakehouse-designer`](data-lakehouse-designer/SKILL.md) | Architect unified storage combining data lake flexibility with warehouse performance: table formats, partitioning, compaction, and ACID transactions | advanced | `lakehouse`, `table-formats`, `delta-lake`, `iceberg` | `data-mesh-architect`, `data-warehouse-performance-tuner` |
| 8 | [`data-mesh-architect`](data-mesh-architect/SKILL.md) | Design domain-oriented, decentralized data ownership with self-serve data infrastructure and federated computational governance | advanced | `data-mesh`, `data-products`, `domain-ownership`, `federated-governance` | `data-contract-enforcer`, `metadata-catalog-curator` |
| 9 | [`data-migration-planner`](data-migration-planner/SKILL.md) | Design zero-downtime migration strategies from legacy systems to the cloud: dual-write cutover, backfill sequencing, validation, and rollback plans | advanced | `data-migration`, `zero-downtime`, `cutover`, `backfill` | `cdc-pipeline-architect`, `data-lakehouse-designer` |
| 10 | [`data-observability-setup`](data-observability-setup/SKILL.md) | Monitor data freshness, volume, schema changes, and lineage across pipelines with anomaly alerts that fire before consumers notice | advanced | `data-observability`, `freshness`, `volume-anomalies`, `schema-drift` | `data-quality-anomaly-detector`, `data-drift-monitor` |
| 11 | [`data-pipeline-orchestrator`](data-pipeline-orchestrator/SKILL.md) | Manage complex data pipeline DAGs with dependency resolution, retry policies, backfills, and SLA tracking in Airflow-style orchestrators | advanced | `orchestration`, `dag`, `airflow`, `backfill` | `streaming-pipeline-builder`, `etl-pipeline-builder` |
| 12 | [`data-quality-anomaly-detector`](data-quality-anomaly-detector/SKILL.md) | Apply statistical methods that automatically flag data pipeline failures: expectation checks, distribution monitoring, and anomaly scoring with root-cause routing | advanced | `data-quality`, `anomaly-detection`, `statistical-checks`, `expectations` | `data-observability-setup`, `data-quality-validator` |
| 13 | [`data-vault-modeler`](data-vault-modeler/SKILL.md) | Apply Data Vault 2.0 modeling — hubs, links, and satellites — for scalable, auditable enterprise warehouses that survive source changes | advanced | `data-vault`, `hubs`, `links`, `satellites` | `data-warehouse-performance-tuner`, `data-lakehouse-designer` |
| 14 | [`data-warehouse-performance-tuner`](data-warehouse-performance-tuner/SKILL.md) | Optimize SQL queries, materialized views, clustering keys, and distribution in cloud data warehouses with measured before/after evidence | advanced | `query-optimization`, `clustering-keys`, `materialized-views`, `distribution` | `data-lakehouse-designer`, `sql-query-optimizer` |
| 15 | [`event-sourcing-architect`](event-sourcing-architect/SKILL.md) | Model business state as an immutable sequence of domain events with aggregates, projections, and snapshots for replayable systems | advanced | `event-sourcing`, `domain-events`, `aggregates`, `projections` | `streaming-pipeline-builder`, `data-vault-modeler` |
| 16 | [`infrastructure-as-code-reviewer`](infrastructure-as-code-reviewer/SKILL.md) | Audit Terraform and Pulumi code for cloud data infrastructure against best practices: state management, module design, security defaults, and cost visibility | advanced | `infrastructure-as-code`, `terraform`, `code-review`, `policy-as-code` | `cloud-security-posture-auditor`, `terraform-module-author` |
| 17 | [`metadata-catalog-curator`](metadata-catalog-curator/SKILL.md) | Populate and maintain business glossaries, data dictionaries, and catalogs with ownership, lineage links, and discovery workflows | intermediate | `data-catalog`, `business-glossary`, `data-dictionary`, `discoverability` | `data-mesh-architect`, `data-observability-setup` |
| 18 | [`real-time-feature-engineer`](real-time-feature-engineer/SKILL.md) | Build low-latency feature computation pipelines for online inference: streaming aggregations, online stores, point-in-time correctness, and freshness SLOs | advanced | `real-time-features`, `streaming-aggregation`, `online-store`, `point-in-time` | `feature-store-recipe`, `streaming-pipeline-builder` |
| 19 | [`serverless-data-processor`](serverless-data-processor/SKILL.md) | Design event-driven data transformations using cloud functions: trigger wiring, idempotent handlers, cold-start budgets, and cost modeling | intermediate | `serverless`, `event-driven`, `cloud-functions`, `idempotency` | `streaming-pipeline-builder`, `cloud-cost-optimizer` |
| 20 | [`streaming-pipeline-builder`](streaming-pipeline-builder/SKILL.md) | Build real-time data ingestion and processing pipelines with Kafka and Flink: topic design, exactly-once semantics, watermarking, and backpressure handling | advanced | `streaming`, `kafka`, `flink`, `exactly-once` | `cdc-pipeline-architect`, `data-pipeline-orchestrator` |

## Difficulty Breakdown

Across **20** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 4 skill(s)
- **Advanced** — 16 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`data-mesh-architect` → `data-contract-enforcer` → `data-observability-setup`**
- **`streaming-pipeline-builder` → `data-pipeline-orchestrator` → `data-quality-anomaly-detector`**
- **`data-lakehouse-designer` → `data-warehouse-performance-tuner` → `cloud-cost-optimizer`**

## Back to Master

← [Back to SkillStack README](../README.md)
