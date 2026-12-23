---
name: data-mesh-architect
description: "Design domain-oriented, decentralized data ownership with self-serve data infrastructure and federated computational governance. Use this skill when asked to design a data mesh, split a monolithic data platform into domains, define data product contracts, or set up federated governance across teams."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-mesh, data-products, domain-ownership, federated-governance, decentralization]
related: [cloud-data-architecture/data-contract-enforcer, cloud-data-architecture/metadata-catalog-curator, data-engineering/data-lineage-tracker]
prerequisites: []
outputs: [markdown, yaml, python]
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

# Data Mesh Architect

## When To Use

- A central data team is the bottleneck for every data need.
- Data ownership must move to the domains that know the data.
- A data mesh adoption (or assessment) is being planned.
- Data products need contracts, SLAs, and discoverability.
- Federated governance must replace the central gatekeeping committee.

## Workflow

1. Map the business domains and their data; a domain owns data it produces as a byproduct of its work.
2. Define what counts as a data product: addressable, discoverable, trustworthy, and self-describing.
3. Write the data product charter per domain: owner, consumers, SLA, refresh cadence, and quality guarantees.
4. Design the self-serve platform: pipelines, storage, catalog, and access control as products domains consume without tickets.
5. Establish federated governance: global policies (security, PII, interoperability) with domain-level execution.
6. Define the interoperability standards: common identifiers, schema conventions, and the contract format.
7. Plan the migration: pick one high-value domain first, prove the operating model, then expand.
8. Build the platform team's backlog from domain friction, not from a platform wish list.
9. Measure adoption: data products in the catalog, cross-domain consumption, and time-to-first-data-product.
10. Run the governance forum: policies are proposed, decided, and enforced with automation, not meetings.

## Inputs

- The organization structure and its business domains.
- Current data platform inventory and its pain points.
- Team capabilities and platform engineering capacity.
- Compliance and governance constraints.

## Outputs

- A domain map with data product candidates and owners.
- Data product charters with SLAs and quality guarantees.
- A self-serve platform design with its product backlog.
- A federated governance model with policy automation.

## Key Rules

- Domains own data they produce; ownership follows the business process, not the storage location.
- A data product without a named owner, SLA, and consumer contract is a dataset, not a product.
- The platform is a product too: its roadmap comes from domain friction metrics.
- Governance is federated: global policies, local execution, automated enforcement.
- Interoperability standards are global; everything else is domain choice.
- Migration is incremental: one domain proves the model before the second starts.
- Central teams become platform and enablement teams; the central data bottleneck is dissolved, not relocated.
- Adoption is measured; a mesh nobody consumes is an org chart exercise.

## Examples

```yaml
# Data product charter for one domain-owned product.
product_id: orders.fulfillment_events.v1
domain: order-management
owner_team: order-data
description: "Order fulfillment lifecycle events, one row per state transition."
consumers: ["analytics.revenue", "ml.delivery_eta", "finance.reconciliation"]
sla:
  freshness: "events available within 5 minutes of occurrence"
  availability: "99.9% monthly"
  support: "business hours, 4-hour response"
quality_guarantees:
  - "no duplicate event ids; dedup at ingestion"
  - "state transitions strictly ordered per order"
  - "amount fields in minor units, currency ISO-4217"
contract:
  schema: "s3://contracts/orders/fulfillment_events.v1.json"
  versioning: "semver; breaking changes ship as v2 in parallel for 90 days"
access:
  classification: "internal"
  grant_path: "catalog request, owner-approved, automated provisioning"
governance:
  pii_fields: ["customer_ref (pseudonymized)"]
  retention: "7 years per finance policy"
observability:
  freshness_metric: "orders.fulfillment_events.lag_seconds"
  quality_dashboard: "grafana/orders-fulfillment-events"
```
