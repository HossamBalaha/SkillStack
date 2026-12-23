---
name: data-vault-modeler
description: "Apply Data Vault 2.0 modeling — hubs, links, and satellites — for scalable, auditable enterprise warehouses that survive source changes. Use this skill when asked to design a Data Vault model, convert a third-normal-form or dimensional model to Data Vault, build hubs links and satellites, or decide when Data Vault is the right choice."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-vault, hubs, links, satellites, enterprise-warehouse]
related: [cloud-data-architecture/data-warehouse-performance-tuner, cloud-data-architecture/data-lakehouse-designer, data-engineering/data-lineage-tracker]
prerequisites: []
outputs: [sql, yaml, markdown]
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

# Data Vault Modeler

## When To Use

- An enterprise warehouse must absorb frequent source-system changes without redesign.
- Auditability and full history are compliance requirements.
- A Data Vault (hubs, links, satellites) model is being designed or reviewed.
- Multiple source systems feed one warehouse with conflicting keys and timings.
- Agility in adding new sources matters more than raw query simplicity.

## Workflow

1. Identify the business keys per entity: the stable, source-independent identifiers — never surrogate or technical keys.
2. Model hubs: one per business entity, holding the business key and its hash — nothing else.
3. Model links: relationships between hubs, carrying the relationship's own business meaning and load timing.
4. Model satellites: the descriptive attributes split by source, rate of change, and privacy class.
5. Hash every key and relationship deterministically so loads parallelize and history stays consistent.
6. Load in dependency order: hubs and links first, satellites independently — the model tolerates late-arriving facts.
7. Derive the information marts (dimensional) downstream for query performance; the vault is for audit and agility, not dashboards.
8. Handle multiple sources: same business key from two systems merges in the hub; differing attributes coexist in per-source satellites.
9. Apply effectivity dating on links and satellites: from/to timestamps record when relationships and attributes were true.
10. Review grain discipline: every table has one grain, and satellites never mix change frequencies.

## Inputs

- Source system schemas and their business keys.
- The relationship inventory between entities.
- Attribute classifications: volatility, sensitivity, and ownership.
- Compliance requirements for history and audit.

## Outputs

- A Data Vault model: hubs, links, and satellites with hashing conventions.
- Load ordering and late-arrival handling.
- Downstream information-mart designs for consumption.
- Effectivity dating conventions across links and satellites.

## Key Rules

- Hubs carry business keys only; attributes in a hub are a modeling error.
- Links carry relationships only — no descriptive attributes, ever.
- Satellites split by source, volatility, and sensitivity; mixed-change-frequency satellites are a defect.
- Hashes are deterministic (same input, same hash) and never include volatile attributes.
- The vault serves audit and agility; consumption happens in derived marts.
- Effectivity dating is mandatory on links and satellites — history without dates is trivia.
- Same business key from multiple sources merges in one hub with per-source satellites.
- Grain discipline: one grain per table, stated in the model documentation.

## Examples

```sql
-- Data Vault core pattern: hub, link, satellite.

-- Hub: one row per business key, first seen when.
CREATE TABLE hub_customer (
  customer_hkey     CHAR(64)    NOT NULL,  -- sha256(load_date || 'customer' || customer_id)
  customer_id       VARCHAR(50) NOT NULL,
  load_timestamp    TIMESTAMP   NOT NULL,
  record_source     VARCHAR(100) NOT NULL,
  PRIMARY KEY (customer_hkey)
);

-- Link: a relationship between two hubs with its own identity.
CREATE TABLE link_customer_order (
  customer_order_hkey CHAR(64)  NOT NULL,  -- sha256 over the child keys
  customer_hkey       CHAR(64)  NOT NULL,
  order_hkey          CHAR(64)  NOT NULL,
  load_timestamp      TIMESTAMP NOT NULL,
  record_source       VARCHAR(100) NOT NULL,
  PRIMARY KEY (customer_order_hkey)
);

-- Satellite: descriptive attributes, split by source and volatility.
CREATE TABLE sat_customer_crm_profile (
  customer_hkey     CHAR(64)    NOT NULL,
  load_timestamp    TIMESTAMP   NOT NULL,
  full_name         VARCHAR(200),
  email             VARCHAR(320),
  customer_tier     VARCHAR(20),
  hash_diff         CHAR(64)    NOT NULL,  -- change detection across satellite columns
  record_source     VARCHAR(100) NOT NULL,
  PRIMARY KEY (customer_hkey, load_timestamp)
);

-- Effectivity: when the relationship was true.
CREATE TABLE sat_link_customer_order_effectivity (
  customer_order_hkey CHAR(64)  NOT NULL,
  load_timestamp      TIMESTAMP NOT NULL,
  valid_from          TIMESTAMP NOT NULL,
  valid_to            TIMESTAMP,            -- NULL means currently true
  PRIMARY KEY (customer_order_hkey, load_timestamp)
);
```
