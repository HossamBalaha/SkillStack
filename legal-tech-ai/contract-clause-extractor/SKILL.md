---
name: contract-clause-extractor
description: "Extract and classify clauses from legal contracts — termination, liability, indemnification, payment — with defined obligations, parties, and dates, plus confidence-flagged review workflows. Use this skill when asked to analyze contracts, extract key clauses, build a clause extraction pipeline, compare clause language across agreements, or flag unusual terms for lawyer review."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: legal-tech-ai
tags: [contract-analysis, clause-extraction, obligations, document-ai, review-workflows]
related: [legal-tech-ai/ediscovery-document-reviewer, ai-output-judgement/factuality-checker, data-engineering/text-preprocessor]
prerequisites: []
outputs: [python, json, markdown]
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

# Contract Clause Extractor

## When To Use

- Contracts must be analyzed for key terms at scale.
- Clause types (termination, liability, renewal) need classification.
- Obligations, parties, and dates need structuring per clause.
- Unusual or aggressive clause language needs flagging.
- A lawyer-review workflow needs a confidence-based triage.

## Workflow

1. Segment the document structurally first: headings, numbered sections, and articles — clause boundaries follow the document's own structure.
2. Classify clauses into the taxonomy: termination, renewal, liability, indemnification, confidentiality, payment, IP, governing law.
3. Extract the clause details: the obligation, the parties bound, deadlines, thresholds (liability caps), and conditions.
4. Normalize cross-references: 'as set forth in Section 12' resolves to the target clause's identity.
5. Score confidence per extraction: low-confidence clauses route to human review with the span highlighted.
6. Compare against the playbook: standard positions per clause type for the organization; deviations from standard get flagged with the delta.
7. Build the review queue: high-risk deviations first, sorted by counterparty value.
8. Track definitions: capitalized terms resolve through the definitions section; extraction uses the defined meaning, not the surface text.
9. Validate on a labeled corpus of the contract types in scope; precision per clause type is reported.
10. Record provenance: every extracted field cites the exact span and page — a number without provenance is unusable in review.

## Inputs

- The contract corpus with its document types (MSA, NDA, SOW, lease).
- The clause taxonomy and the organization's playbook positions.
- A labeled validation set or annotation capacity.
- The review workflow's capacity and risk tolerance.

## Outputs

- A clause extraction pipeline with the organization's taxonomy.
- Structured clause records with obligations, parties, and dates.
- Playbook deviation flags with the delta stated.
- A confidence-sorted review queue with span-level provenance.

## Key Rules

- Every extracted field cites its source span; uncited extraction is inadmissible in review.
- Definitions resolve before classification: defined terms carry their defined meaning into clause analysis.
- Confidence scores route work: low confidence goes to humans with the span highlighted, never silently guessed.
- Playbook comparisons state the delta in the organization's language.
- Validation reports precision per clause type; aggregate precision hides the clause that fails.
- The taxonomy matches the organization's contracts; a generic taxonomy extracts generic nonsense.
- Cross-references resolve; unresolved references are flagged, not dropped.
- Extraction assists review; the tool never concludes legal positions.

## Examples

```python
"""Contract clause extraction with taxonomy, confidence, and provenance.

ClassifyClause maps spans to the taxonomy; ExtractDetails binds
parties, deadlines, and caps; the review queue sorts by risk.
"""

import re
from dataclasses import dataclass


CLAUSE_TAXONOMY = [
    "termination", "renewal", "liability", "indemnification",
    "confidentiality", "payment", "intellectual-property",
    "governing-law", "warranty",
]


CLAUSE_SIGNALS = {
    "termination": ["terminate", "termination", "wind-down", "cessation"],
    "liability": ["liability", "liable", "damages", "cap"],
    "indemnification": ["indemnify", "indemnification", "hold harmless"],
    "payment": ["invoice", "net 30", "net 60", "fees", "payment"],
    "renewal": ["renew", "renewal", "auto-renew", "evergreen"],
}


@dataclass
class ExtractedClause:
    Span: tuple               # (start, end) character offsets
    Text: str
    ClauseType: str
    Confidence: float
    ProvenancePage: int
    Details: dict


def ClassifyClause(text: str) -> tuple:
    # Signal-based classification with the confidence it deserves.
    scores = {}
    lowered = text.lower()
    for clauseType, signals in CLAUSE_SIGNALS.items():
        scores[clauseType] = sum(lowered.count(signal) for signal in signals)
    if (not any(scores.values())):
        return ("unknown", 0.0)
    bestType = max(scores, key=lambda t: scores[t])
    total = sum(scores.values())
    return (bestType, round(scores[bestType] / total, 2))


LIABILITY_CAP = re.compile(r"liability[^.]{0,120}?\$([\d,]+)([km]?)", re.IGNORECASE)
DEADLINE = re.compile(r"\b(\d+)\s+(day|month)s?\b", re.IGNORECASE)


def ExtractDetails(clauseText: str, definedTerms: dict) -> dict:
    # Bind the concrete numbers; resolve defined terms to their meaning.
    details = {}
    cap = LIABILITY_CAP.search(clauseText)
    if (cap):
        amount = int(cap.group(1).replace(",", ""))
        multiplier = {"k": 1_000, "m": 1_000_000}.get(cap.group(2).lower(), 1)
        details["liability_cap_usd"] = amount * multiplier
    deadline = DEADLINE.search(clauseText)
    if (deadline):
        details["notice_period"] = f"{deadline.group(1)} {deadline.group(2)}s"
    for term, meaning in definedTerms.items():
        if (re.search(rf"\b{re.escape(term)}\b", clauseText)):
            details.setdefault("defined_terms_used", {})[term] = meaning
    return details


def ReviewQueue(clauses: list, playbook: dict, contractValue: float) -> list:
    # Confidence-gated, deviation-sorted: humans see what matters.
    queue = []
    for clause in clauses:
        standard = playbook.get(clause.ClauseType)
        if (standard and standard.get("position") not in clause.Text.lower()):
            queue.append({"risk": "playbook-deviation", "clause": clause.ClauseType,
                          "confidence": clause.Confidence, "value": contractValue})
        elif (clause.Confidence < 0.6):
            queue.append({"risk": "low-confidence", "clause": clause.ClauseType,
                          "confidence": clause.Confidence, "value": contractValue})
    return sorted(queue, key=lambda item: (item["risk"] != "playbook-deviation",
                                           item["confidence"],
                                           -item["value"]))
```
