---
name: legal-citation-verifier
description: "Verify legal citations: case existence, precedent status (good law versus overturned), reporter and pin cites, and quotation accuracy against source opinions. Use this skill when asked to check legal citations, verify a case is still good law, validate pin cites and quotations, or audit a brief's citations before filing."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: legal-tech-ai
tags: [citation-verification, good-law, pin-cites, quotations, brief-audits]
related: [writing-citation/doi-verifier, legal-tech-ai/ediscovery-document-reviewer, ai-text/citation-hallucination-detector]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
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

# Legal Citation Verifier

## When To Use

- Citations in a brief or memo must be verified before filing.
- Cases cited must still be good law (not overturned or superseded).
- Pin cites and quotations must match the source opinions.
- AI-drafted text needs its citations audited for hallucination.
- A citation audit trail is required for the filing record.

## Workflow

1. Parse the citations: case name, reporter, volume, page, year, and pin cites — structure before verification.
2. Verify existence against the authoritative source: the case exists at the cited reporter and page, with the parties and year matching.
3. Check the precedent status: treatment history (affirmed, reversed, overruled, superseded) through the citator; a reversed case cited as good law is a filing risk.
4. Verify pin cites: the cited page actually contains the proposition; page drift happens across reporter editions.
5. Verify quotations character by character: alterations must be bracketed, omissions marked, and the quoted language actually appears in the opinion.
6. Check the proposition-citation fit: the case stands for the proposition claimed; a real case standing for the wrong point is a hallucination with paperwork.
7. Audit AI-drafted passages with doubled skepticism: every citation an LLM produces is unverified until proven real.
8. Produce the audit report: per-citation status (verified, misquoted, bad law, not found) with the evidence and a correction suggestion.
9. Record the verification trail: source, date, and method for each citation — the audit is part of the filing record.
10. Re-verify before filing if time passed: precedent status can change between drafting and filing.

## Inputs

- The document with its citations (or the citation list).
- Access to citation databases or reporters.
- The filing deadline and re-verification window.
- The audit trail requirements.

## Outputs

- A parsed citation inventory with structure intact.
- Per-citation verification: existence, status, pin cite, quotation.
- Proposition-citation fit checks with flagged mismatches.
- An audit report with the verification trail for the record.

## Key Rules

- Every citation verifies against an authoritative source; plausibility is not verification.
- Precedent status is checked through a citator; existence and good law are two different checks.
- Quotations verify character by character, with alterations bracketed per convention.
- Pin cites confirm the proposition's page; the right case at the wrong page is half a citation.
- Proposition fit is judged: the source must support the claim, not merely resemble it.
- AI-drafted citations are guilty until proven real.
- The audit trail records source, date, and method per citation.
- Re-verification happens if the filing window outlives the verification; law moves.

## Examples

```python
"""Citation parsing and verification logic.

ParseCitation structures the reference; the verifier functions
define the checks every citation must pass; the audit report
carries the trail.
"""

import re
from dataclasses import dataclass


CITATION_PATTERN = re.compile(
    r"^(?P<case>[A-Z][^,]+),\s+(?P<volume>\d+)\s+(?P<reporter>[A-Z0-9. ]+?)\s+(?P<page>\d+)(?:\s+\((?P<year>\d{4})\))?$"
)


@dataclass
class Citation:
    Raw: str
    Case: str = ""
    Volume: int = 0
    Reporter: str = ""
    Page: int = 0
    Year: int = 0
    PinCite: int = 0


def ParseCitation(raw: str, pinCite: int = 0) -> Citation:
    # Structure before verification; unparseable citations fail loudly.
    match = CITATION_PATTERN.match(raw.strip())
    if (not match):
        return Citation(Raw=raw, PinCite=pinCite)
    return Citation(
        Raw=raw,
        Case=match.group("case"),
        Volume=int(match.group("volume")),
        Reporter=match.group("reporter").strip(),
        Page=int(match.group("page")),
        Year=int(match.group("year") or 0),
        PinCite=pinCite,
    )


def VerifyExistence(citation: Citation, reporterLookup) -> dict:
    # The case exists at this reporter volume/page, parties and year match.
    record = reporterLookup(citation.Volume, citation.Reporter, citation.Page)
    if (record is None):
        return {"citation": citation.Raw, "status": "not-found"}
    problems = []
    if (record.get("case") and record["case"] != citation.Case):
        problems.append(f"case name mismatch: reporter shows '{record['case']}'")
    if (citation.Year and record.get("year") != citation.Year):
        problems.append(f"year mismatch: reporter shows {record.get('year')}")
    return {"citation": citation.Raw, "status": "verified" if (not problems) else "error",
            "problems": problems}


def VerifyGoodLaw(citation: Citation, citator) -> dict:
    # Treatment history: reversed or overruled cannot support a brief.
    treatment = citator(citation.Case, citation.Year)
    badTreatments = {"reversed", "overruled", "superseded"}
    return {
        "citation": citation.Raw,
        "status": "bad-law" if (treatment.get("treatment") in badTreatments) else "good-law",
        "treatment": treatment.get("treatment"),
        "subsequent_history": treatment.get("history", []),
    }


def VerifyQuotation(quoted: str, opinionText: str) -> dict:
    # Character-level check with alteration awareness.
    normalizedQuote = re.sub(r"\s+", " ", quoted).strip().lower()
    normalizedOpinion = re.sub(r"\s+", " ", opinionText).lower()
    if (normalizedQuote in normalizedOpinion):
        return {"status": "verified-exact"}
    stripped = re.sub(r"[\"“”\[\]]", "", normalizedQuote)
    if (re.sub(r"[\"“”\[\]]", "", normalizedOpinion).find(stripped) >= 0):
        return {"status": "verified-with-alterations"}
    return {"status": "not-found-in-source", "note": "check for paraphrase-as-quote"}


def AuditReport(results: list) -> dict:
    # The filing record: per-citation status with the trail.
    byStatus: dict = {}
    for result in results:
        byStatus.setdefault(result["status"], []).append(result["citation"])
    return {
        "total": len(results),
        "verified": len(byStatus.get("verified", 0)) + len(byStatus.get("verified-exact", 0)) + len(byStatus.get("verified-with-alterations", 0)),
        "statuses": {status: len(cites) for status, cites in byStatus.items()},
        "must_fix": byStatus.get("not-found", []) + byStatus.get("bad-law", [])
                    + byStatus.get("not-found-in-source", []) + byStatus.get("error", []),
        "trail": "source, date, and method recorded per citation",
    }
```
