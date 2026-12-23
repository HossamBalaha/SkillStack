---
name: business-requirement-translator
description: "Convert stakeholder requests into precise data engineering tasks: requirement elicitation, acceptance criteria, and specification writing. Use this skill when asked to turn business requests into technical specs, write acceptance criteria for data work, elicit the real question behind a dashboard request, or bridge business and data teams."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: business-intelligence
tags: [requirements, specifications, acceptance-criteria, stakeholder-management, elicitation]
related: [business-intelligence/kpi-dashboard-designer, business-intelligence/metric-definition-curator, cloud-data-architecture/data-contract-enforcer]
prerequisites: []
outputs: [markdown, yaml]
difficulty: beginner
estimated_tokens: 1500
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Business Requirement Translator

## When To Use

- A stakeholder asks for a dashboard and the real question is unclear.
- Business requests must become precise engineering tickets.
- Acceptance criteria for data work need writing.
- Requirements keep changing because they were never pinned.
- The gap between business language and data models needs bridging.

## Workflow

1. Elicit the decision behind the request: what will you do differently once you see this — no decision, no build.
2. Capture the question in the stakeholder's words, then translate to metric language; both versions live in the spec.
3. Pin the definitions: metric, grain, filters, and segment — every ambiguity becomes a question now, not a bug later.
4. Write the acceptance criteria as checkable statements: numbers reconcile, refresh meets SLA, filters behave as specified.
5. Specify the data contract: sources, refresh, retention, and what happens when upstream breaks.
6. Prototype cheap: a mockup or a sample table before the pipeline; two minutes of paper saves two weeks of dbt.
7. Confirm scope boundaries: what is explicitly out of scope, signed by the requester.
8. Convert to engineering tickets: model changes, metric definitions, dashboard build, and tests — each with the spec attached.
9. Review the delivered artifact against the acceptance criteria with the stakeholder present.
10. Retire or iterate: dashboards nobody opens get retired; new questions enter the cycle.

## Inputs

- The stakeholder request in its original language.
- Access to the stakeholder for elicitation.
- The existing data models and metrics.
- Capacity constraints.

## Outputs

- A specification with the decision, the question, and pinned definitions.
- Acceptance criteria as checkable statements.
- A data contract section covering sources, refresh, and failure behavior.
- Engineering tickets with the spec attached.

## Key Rules

- The decision comes first: a request without a decision behind it gets a conversation, not a pipeline.
- Both languages are recorded — the stakeholder's words and the metric definition — and they reconcile.
- Every definition is pinned in the spec; ambiguity discovered in QA is a spec defect.
- Acceptance criteria are checkable statements, not adjectives.
- Prototypes precede pipelines; paper is cheaper than dbt.
- Out-of-scope is written and confirmed; scope creep has a paper trail.
- Delivery is reviewed against the criteria with the stakeholder in the room.
- Unopened dashboards retire; the spec archive records what was built and why.

## Examples

````markdown
## Requirement specification (worked example)

**Request (stakeholder's words):**
"I need to see how our EMEA push is doing."

**Elicited decision:** "Reallocate two SDRs from AMER to EMEA if EMEA
pipeline coverage is below target for three consecutive weeks."

**Translated question:** EMEA pipeline coverage and net new pipeline,
weekly, this quarter versus target.

**Pinned definitions:**
- Metric: pipeline_coverage = open_pipeline / quota (next quarter)
- Grain: ISO week, EMEA region only
- Segment: new-business pipeline (renewals excluded)
- Target: 3.0x
- Refresh: daily at 07:00 UTC

**Acceptance criteria (checkable statements):**
- [ ] Coverage for week W reconciles with the sales-ops report within 2%
- [ ] Renewals are excluded; verify with 10 known renewal-only accounts
- [ ] Dashboard loads in under 3 seconds with a quarter of data
- [ ] A missed daily refresh shows a stale-data banner by 09:00 UTC
- [ ] Three red weeks trigger the alert to the VP Revenue channel

**Data contract:**
- Sources: fct_opportunities, dim_quota (fresh: daily)
- Failure behavior: stale banner + alert; no partial data silently served

**Out of scope (confirmed by requester):** per-rep leaderboard, AMER view.

**Tickets:** metric definition (metrics layer), model filter change,
dashboard build, reconciliation test, alert wiring.
````
