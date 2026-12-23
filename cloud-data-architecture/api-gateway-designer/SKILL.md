---
name: api-gateway-designer
description: "Design secure, rate-limited, and monitored API gateways for data products: authentication, quotas, versioning, and analytics. Use this skill when asked to expose data through an API gateway, design API authentication and rate limits, plan API versioning and deprecation, or set up API analytics for data products."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [api-gateway, authentication, rate-limiting, versioning, api-analytics]
related: [cloud-data-architecture/data-mesh-architect, ai-security-compliance/ai-access-control-designer, software-testing-qa/api-contract-tester]
prerequisites: []
outputs: [yaml, markdown, python]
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

# API Gateway Designer

## When To Use

- Data products must be served through APIs, not file shares.
- API authentication, quotas, and rate limits need designing.
- API versioning and deprecation policy must be defined.
- Per-consumer analytics are needed for a data product.
- An API gateway platform is being chosen or configured.

## Workflow

1. Define the API surface: resources, representations, and the operations each consumer class needs.
2. Choose authentication per consumer class: API keys for servers, OAuth client credentials for service-to-service, and short-lived tokens for users.
3. Design rate limiting in layers: per key, per consumer class, and global, with burst allowances and clear 429 responses.
4. Set quotas per plan: free, standard, and premium tiers with explicit limits and overage behavior.
5. Design versioning: URI versions for breaking changes, additive evolution within a version.
6. Define the deprecation policy: notice period, sunset headers, and migration guides.
7. Wire analytics: per-key usage, latency percentiles, error rates, and the top endpoints.
8. Add response shaping: pagination, filtering, and field selection so payloads fit consumer needs.
9. Document with OpenAPI: the contract is generated or validated from the spec, never hand-duplicated.
10. Plan for abuse: authentication failures, scraping patterns, and anomalous usage get their own alerts.

## Inputs

- The data products to expose and their consumers.
- Authentication infrastructure available.
- Traffic expectations and abuse scenarios.
- Commercial model (tiers, quotas) if applicable.

## Outputs

- An API design with authentication, rate limits, and quota tiers.
- A versioning and deprecation policy with sunset headers.
- Per-consumer analytics dashboards and alerts.
- An OpenAPI specification as the enforced contract.

## Key Rules

- The OpenAPI spec is the contract; implementations are validated against it in CI.
- Authentication is required by default; anonymous access is an explicit exception with an owner.
- 429 responses carry retry guidance; silent throttling is a support ticket generator.
- Breaking changes ship as new URI versions with a deprecation window.
- Quota tiers are explicit and documented; surprise limits are a trust breach.
- Per-key analytics exist from day one; usage you cannot see, you cannot sell or protect.
- Pagination is mandatory on collection endpoints; unbounded responses are an outage plan.
- Abuse patterns have alerts; the gateway is a security surface, not just plumbing.

## Examples

```yaml
# Gateway policy for a data product API.
api: orders-data-product
authentication:
  default: "required"
  methods:
    server_to_server: "oauth2_client_credentials"
    user_facing: "short_lived_jwt"
  anonymous_exceptions: []          # none: everything authenticates
rate_limiting:
  layers:
    - scope: "per_key"
      burst: 50
      sustained_per_minute: 600
    - scope: "consumer_class"
      classes: {"free": 60, "standard": 600, "premium": 6000}
    - scope: "global"
      sustained_per_minute: 60000
  on_exceeded:
    status: 429
    headers: ["Retry-After", "X-RateLimit-Remaining"]
plans:
  free: {quota_per_month: 10000, overage: "blocked"}
  standard: {quota_per_month: 1000000, overage: "blocked"}
  premium: {quota_per_month: 10000000, overage: "negotiated"}
versioning:
  strategy: "uri"
  current: "v1"
  deprecation:
    notice_days: 180
    sunset_header: "Sunset"
    migration_guide: "https://docs.example.internal/api/migrations/v1-to-v2"
response_shaping:
  pagination: {default_page: 100, max_page: 1000}
  filtering: ["date_range", "status", "customer_ref"]
  field_selection: "sparse fieldsets supported"
analytics:
  per_key: [requests, latency_p95, error_rate, top_endpoints]
  alerts: ["error_rate > 2% for 5m", "auth_failures > 100/min", "quota_80_percent"]
```
