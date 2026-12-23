---
name: metadata-catalog-curator
description: "Populate and maintain business glossaries, data dictionaries, and catalogs with ownership, lineage links, and discovery workflows. Use this skill when asked to set up a data catalog, write a business glossary, document datasets with ownership and lineage, or improve dataset discoverability across an organization."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [data-catalog, business-glossary, data-dictionary, discoverability, ownership]
related: [cloud-data-architecture/data-mesh-architect, cloud-data-architecture/data-observability-setup, writing-citation/reference-list-formatter]
prerequisites: []
outputs: [yaml, markdown, python]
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

# Metadata Catalog Curator

## When To Use

- Nobody can find the data that exists, or trusts what they find.
- A business glossary needs building with agreed definitions.
- Dataset ownership and stewardship must be recorded.
- A catalog rollout (DataHub, OpenMetadata, or similar) is planned.
- Stale catalog entries are eroding trust in the catalog itself.

## Workflow

1. Start with the critical datasets: the twenty that drive decisions; catalog everything is catalog nothing.
2. Define the glossary terms with business owners: one definition, one owner, synonyms listed, ambiguities resolved in writing.
3. Register each dataset with the minimum viable metadata: owner, steward, description, refresh cadence, classification, and SLA.
4. Link lineage automatically from pipelines; hand-drawn lineage rots in weeks.
5. Tag with a controlled vocabulary: domains, sensitivity, and product tags come from agreed lists.
6. Wire discovery into daily work: the catalog surfaces in the tools people already use, not a separate destination.
7. Assign stewardship with expectations: stewards review their entries quarterly; stale entries lose their verified badge.
8. Automate technical metadata (schemas, stats, freshness) from the pipelines; humans write meaning, not column lists.
9. Run adoption loops: usage tracking shows what people search for and fail to find — gaps get filled first.
10. Govern the vocabulary: new tags and terms go through a lightweight approval, or the taxonomy sprawls.

## Inputs

- The critical dataset inventory and their owners.
- Existing documentation, however scattered.
- The catalog platform choice (or requirements to choose).
- Compliance classifications in use.

## Outputs

- A business glossary with owned, unambiguous definitions.
- Catalog entries for critical datasets with stewardship and SLAs.
- Automated lineage and technical metadata wiring.
- A stewardship process with quarterly reviews and freshness badges.

## Key Rules

- Critical datasets first; a catalog of everything is a catalog of nothing.
- Every term has one owner and one definition; ambiguity is resolved, not averaged.
- Technical metadata is automated from pipelines; humans write meaning.
- Lineage is generated, never hand-drawn.
- Stewards review quarterly; stale entries lose their verified status visibly.
- Tags come from a controlled vocabulary with a lightweight approval path.
- Discovery meets people in their tools; a separate destination is a dead destination.
- Search failures drive the backlog: what people cannot find gets documented first.

## Examples

```python
"""Catalog curation: entry quality scoring and staleness detection.

CurateScore measures metadata completeness; StaleEntries flags what
needs a steward review before it loses the verified badge.
"""

from dataclasses import dataclass
import time


REQUIRED_FIELDS = ["owner", "steward", "description", "refresh_cadence", "classification", "sla"]


@dataclass
class CatalogEntry:
    DatasetId: str
    Fields: dict
    LastReviewedAt: float
    LineageConnected: bool = False


def CurateScore(entry: CatalogEntry) -> dict:
    # Completeness against the minimum viable metadata set.
    present = [f for f in REQUIRED_FIELDS if (entry.Fields.get(f))]
    missing = [f for f in REQUIRED_FIELDS if (not entry.Fields.get(f))]
    score = len(present) / len(REQUIRED_FIELDS)
    return {
        "dataset": entry.DatasetId,
        "score": round(score, 2),
        "missing": missing,
        "lineage_connected": entry.LineageConnected,
    }


def StaleEntries(entries: list, maxAgeDays: int = 90) -> list:
    # Quarterly review enforcement for the verified badge.
    now = time.time()
    cutoff = now - maxAgeDays * 86400
    return [e.DatasetId for e in entries if (e.LastReviewedAt < cutoff)]


def GlossaryQuality(terms: list) -> dict:
    # terms: [{"term": str, "owner": str, "definition": str, "synonyms": list}]
    issues = []
    seen = {}
    for term in terms:
        if (not term.get("owner")):
            issues.append({"term": term["term"], "issue": "no owner"})
        if (len(term.get("definition", "")) < 20):
            issues.append({"term": term["term"], "issue": "definition too thin"})
        for synonym in term.get("synonyms", []):
            if (synonym in seen and seen[synonym] != term["term"]):
                issues.append({"synonym": synonym, "issue": f"claimed by {seen[synonym]} and {term['term']}"})
            seen[synonym] = term["term"]
    return {"terms": len(terms), "issues": issues}


def SearchGapReport(searches: list, catalog: dict) -> list:
    # What people search for and fail to find drives the backlog.
    gaps: dict = {}
    for query, found in searches:
        if (not found):
            gaps[query.lower()] = gaps.get(query.lower(), 0) + 1
    return sorted(gaps.items(), key=lambda pair: -pair[1])[:10]
```
