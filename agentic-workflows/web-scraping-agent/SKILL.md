---
name: web-scraping-agent
description: "Build resilient agents that navigate and extract data from dynamic web pages: session handling, anti-bot considerations, structured extraction, and change detection. Use this skill when asked to build an agent that scrapes websites, extract structured data from dynamic pages, handle login-protected content, or monitor pages for changes."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: agentic-workflows
tags: [web-scraping, dynamic-pages, extraction, resilience, change-detection]
related: [agentic-workflows/code-execution-sandbox, data-engineering/etl-pipeline-builder, software-testing-qa/e2e-test-orchestrator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1800
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Web Scraping Agent

## When To Use

- Data must be collected from websites that render with JavaScript or require interaction.
- A scraper must survive layout changes and failures without human babysitting.
- Login-protected or session-dependent content needs careful handling.
- Extracted data must be structured and validated, not raw HTML dumps.
- Pages must be monitored for changes and re-scraped on updates.

## Workflow

1. Check the rules first: robots.txt, terms of service, and rate expectations — scraping is done politely or not at all.
2. Map the target: page structure, dynamic loading behavior, and the data's location in the DOM.
3. Choose the tool per page weight: HTTP plus parsing for static, a browser driver for dynamic content.
4. Build the extraction as selectors with fallbacks: primary selector, alternates, and a validation predicate.
5. Handle sessions and auth explicitly: cookies refreshed on schedule, credentials from a secret store.
6. Add politeness: per-domain rate limits, exponential backoff, and identification headers.
7. Validate extracted records against a schema; invalid records quarantine with the page snapshot.
8. Detect layout drift: when selectors fail, capture the page for repair instead of silently emitting empty rows.
9. For monitoring: hash the extracted content, compare against the last run, and emit diffs on change.
10. Log every run: pages fetched, records extracted, failures, and the scrape's politeness stats.

## Inputs

- The target sites, their structure, and their terms for automated access.
- The data schema to extract.
- Authentication requirements if any.
- Freshness requirements for monitoring scenarios.

## Outputs

- A scraper configuration: selectors with fallbacks and validation predicates.
- Structured, schema-validated extraction with quarantine for failures.
- Session and politeness configuration (rate limits, backoff, headers).
- A change-detection monitor with diff output.

## Key Rules

- Terms of service and robots.txt are read before the first request; the polite path is the only path.
- Every selector has a fallback and a validation predicate; silent empty extractions are defects.
- Credentials live in a secret store, never in config or code.
- Per-domain rate limits are configured and respected; scraping is not a DDoS with a purpose.
- Failed extractions capture the page snapshot for diagnosis.
- Extracted records are schema-validated before leaving the scraper.
- Layout drift is detected and alerted, not logged as zero rows.
- Every run reports politeness stats: request count, backoffs, and domain distribution.

## Examples

```python
"""Resilient extraction with selector fallbacks and validation.

ExtractWithFallbacks walks the selector chain; ValidateRecord
quarantines bad rows with their source snapshot reference.
"""

import hashlib
from dataclasses import dataclass


@dataclass
class SelectorChain:
    Field: str
    Selectors: list          # ordered fallbacks
    Required: bool = True
    Validator: object = None  # callable(value) -> bool


def ExtractWithFallbacks(page, chain: SelectorChain):
    # Try each selector until one yields a value that validates.
    for selector in chain.Selectors:
        value = page.select_text(selector)
        if (value is None):
            continue
        if (chain.Validator and not chain.Validator(value)):
            continue
        return value
    if (chain.Required):
        return None
    return ""


def ValidateRecord(record: dict, schema: dict) -> list:
    # Schema validation with per-field errors for the quarantine report.
    errors = []
    for field, spec in schema.items():
        value = record.get(field)
        if (spec.get("required") and (value is None or value == "")):
            errors.append({"field": field, "error": "missing"})
        elif (isinstance(value, str) and "pattern" in spec):
            import re
            if (not re.match(spec["pattern"], value)):
                errors.append({"field": field, "error": "pattern mismatch"})
    return errors


def ContentHash(record: dict) -> str:
    # Stable hash for change detection across runs.
    material = "|".join(f"{k}={record.get(k)}" for k in sorted(record))
    return hashlib.sha256(material.encode()).hexdigest()[:16]


def DetectChanges(previous: dict, current: dict, keyField: str) -> dict:
    # Added, removed, and changed records between two scrapes.
    previousKeys = {r[keyField]: r for r in previous}
    currentKeys = {r[keyField]: r for r in current}
    return {
        "added": [k for k in currentKeys if (k not in previousKeys)],
        "removed": [k for k in previousKeys if (k not in currentKeys)],
        "changed": [k for k in currentKeys
                    if (k in previousKeys and ContentHash(currentKeys[k]) != ContentHash(previousKeys[k]))],
    }
```
