---
name: data-archival-strategist
description: "Define lifecycle policies for moving cold data to cheaper storage tiers with retrieval SLAs, compliance holds, and deletion automation. Use this skill when asked to archive old data, design data lifecycle policies, move cold data to archive tiers, or manage retention and deletion across storage systems."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [archival, lifecycle-policies, storage-tiers, retention, deletion]
related: [cloud-data-architecture/cloud-cost-optimizer, cloud-data-architecture/data-lakehouse-designer, ethics-compliance/gdpr-data-protection-assessor]
prerequisites: []
outputs: [yaml, python, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Data Archival Strategist

## When To Use

- Storage costs grow with data nobody touches anymore.
- Cold data needs tiering with defined retrieval expectations.
- Compliance holds must override deletion automation safely.
- Retention policies differ per data class and need a single source of truth.
- Deletion must actually delete: everywhere, including archives.

## Workflow

1. Classify data by access temperature from usage metrics: hot (daily), warm (monthly), cold (yearly), frozen (compliance only).
2. Set retrieval expectations per class: hot is milliseconds, frozen is hours — consumers agree to the class, not the other way around.
3. Write the lifecycle policy per dataset: transitions, conditions, and the responsible owner.
4. Map compliance holds: legal or regulatory holds block deletion and are tracked in a hold register.
5. Automate transitions: lifecycle rules move data without humans moving files.
6. Automate deletion: expired data deletes on schedule with a certificate of deletion for auditable classes.
7. Preserve query paths: archived data stays addressable through the catalog with its tier marked.
8. Test retrievability: archived data is periodically sampled and restored to prove the path works.
9. Report the savings: tier distribution and monthly cost, before and after.
10. Review the policies yearly: classes shift, and yesterday's hot data is tomorrow's frozen.

## Inputs

- Access logs or age statistics for the data estate.
- Compliance retention schedules per data class.
- Retrieval expectations from data consumers.
- Storage platform tiering capabilities.

## Outputs

- A data temperature classification from measured usage.
- Lifecycle policies per dataset with owners and transitions.
- A hold register integrated with deletion automation.
- Retrieval tests and deletion certificates for audit classes.

## Key Rules

- Temperature classes come from measured access patterns, not age guesses.
- Consumers sign up to the retrieval SLA of the class; class changes are negotiated, not imposed.
- Compliance holds override deletion everywhere, and the hold register is the authority.
- Deletion is verified: certificates for audit classes, spot checks for the rest.
- Archived data stays discoverable in the catalog, tier-labeled.
- Lifecycle rules are code, versioned like everything else.
- Retrieval from archive is tested periodically; an untested restore path is a rumor.
- Policies are reviewed yearly — data temperature drifts.

## Examples

```python
"""Lifecycle policy evaluation: tiers, holds, and deletion.

ClassifyByUsage maps access statistics to temperature; PolicyAction
respects the hold register before anything deletes.
"""

from dataclasses import dataclass


@dataclass
class UsageStats:
    DatasetId: str
    AccessesLast30d: int
    AccessesLast365d: int
    AgeDays: int


def ClassifyByUsage(stats: UsageStats) -> str:
    # Temperature from measured access, not intuition.
    if (stats.AccessesLast30d >= 30):
        return "hot"
    if (stats.AccessesLast365d >= 12):
        return "warm"
    if (stats.AccessesLast365d >= 1):
        return "cold"
    return "frozen"


TIER_TRANSITIONS = {
    "hot": "standard storage",
    "warm": "infrequent-access tier",
    "cold": "archive tier",
    "frozen": "deep archive with compliance lock",
}


def PolicyAction(stats: UsageStats, retentionDays: int, holds: set) -> dict:
    # Decide the lifecycle action; holds block deletion absolutely.
    temperature = ClassifyByUsage(stats)
    if (stats.DatasetId in holds):
        return {"dataset": stats.DatasetId, "action": "hold", "tier": TIER_TRANSITIONS[temperature],
                "note": "legal hold active; deletion suspended"}
    if (stats.AgeDays > retentionDays):
        return {"dataset": stats.DatasetId, "action": "delete_with_certificate", "age_days": stats.AgeDays}
    return {"dataset": stats.DatasetId, "action": "transition", "tier": TIER_TRANSITIONS[temperature]}


def RetentionDaysForClass(dataClass: str, schedule: dict) -> int:
    # The retention schedule is the single source of truth.
    return schedule.get(dataClass, schedule.get("default", 2555))


def RestoreTest(archiveSamples: list) -> dict:
    # Periodic retrievability proof for the audit trail.
    results = [{"dataset": s["dataset"], "restored_ok": s["restore_seconds"] < 48 * 3600}
               for s in archiveSamples]
    return {"tested": len(results),
            "passed": sum(1 for r in results if (r["restored_ok"])),
            "all_ok": all(r["restored_ok"] for r in results)}
```
