---
name: clinical-nlp-processor
description: "Process clinical text — notes, discharge summaries, reports — with medical entity extraction, negation and temporality handling, and terminology mapping to standard code systems. Use this skill when asked to extract information from clinical notes, handle medical abbreviations and negations, map text to SNOMED or ICD codes, or build NLP pipelines for health records."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: healthcare-ai-compliance
tags: [clinical-nlp, medical-entities, negation-detection, terminology-mapping, snomed]
related: [healthcare-ai-compliance/hipaa-data-handler, data-engineering/text-preprocessor, ai-output-judgement/factuality-checker]
prerequisites: []
outputs: [python, markdown]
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

# Clinical NLP Processor

## When To Use

- Clinical notes must be structured into extractable data.
- Medical entities (conditions, medications, procedures) need extraction with context.
- Negation ('no evidence of') and temporality ('history of') must be handled correctly.
- Free text needs mapping to SNOMED CT, ICD, or RxNorm codes.
- Clinical abbreviations and their ambiguity need handling.

## Workflow

1. Understand the source genre first: progress notes, discharge summaries, and radiology reports have different conventions and densities.
2. Segment sensibly: sentences and sections (Assessment, Plan, Medications) — section context changes entity meaning.
3. Extract entities with context from the start: mention, span, and the assertion context (negated, hypothetical, historical, family history).
4. Implement negation and temporality detection explicitly: 'no evidence of pneumonia' is the absence of a finding; missing this inverts the clinical meaning.
5. Normalize abbreviations with an abbreviation dictionary for the institution's usage, expanded by context ('RA' is rheumatoid arthritis here, right atrium elsewhere).
6. Map mentions to standard terminologies (SNOMED CT, ICD-10, RxNorm) with the match confidence recorded; unmapped mentions are reported, not dropped.
7. Validate on a manually annotated gold set; report precision and recall per entity type — clinical NLP without validation is a rumor generator.
8. Measure safety-critical errors separately: a missed negation is worse than a missed synonym.
9. Run the de-identification pass before anything leaves the clinical environment.
10. Version the dictionaries and models with the pipeline; clinical language drifts with practice.

## Inputs

- Clinical text corpora with genre mix.
- Terminology sources for mapping (SNOMED, ICD, RxNorm subsets).
- An annotated gold set or annotation capacity.
- De-identification requirements.

## Outputs

- An entity extraction pipeline with assertion context.
- Negation and temporality handling with measured accuracy.
- Terminology mapping with confidence and unmapped reporting.
- Validation results per entity type, with safety-critical errors separated.

## Key Rules

- Negation handling is mandatory: 'no evidence of X' inverted is a clinical error class of its own.
- Assertion context (negated, historical, hypothetical, family) attaches to every mention.
- Abbreviation expansion respects institution and context; a global abbreviation map is wrong somewhere.
- Terminology mapping records confidence and reports unmapped mentions — silent drops corrupt downstream statistics.
- Validation runs per entity type on a gold set; aggregate F1 hides the class that fails.
- Safety-critical errors (missed negation, wrong laterality) are measured and reported separately.
- De-identification precedes any data leaving the clinical environment.
- Dictionaries and models version with the pipeline; clinical language drifts.

## Examples

```python
"""Clinical text processing: assertion context and terminology mapping.

NegationScope finds assertion cues; ExtractEntities attaches the
context; MapToTerminology reports confidence and unmapped.
"""

import re
from dataclasses import dataclass


NEGATION_CUES = ["no evidence of", "denies", "negative for", "ruled out", "no signs of"]
HISTORICAL_CUES = ["history of", "past medical history", "previously", "resolved"]
HYPOTHETICAL_CUES = ["if", "consider", "rule out", "possible", "cannot exclude"]
FAMILY_CUES = ["family history", "mother has", "father has", "sibling with"]


@dataclass
class EntityMention:
    Text: str
    Start: int
    End: int
    Type: str              # "condition", "medication", "procedure"
    Assertion: str = "present"   # present | negated | historical | hypothetical | family


def FindCues(text: str, cues: list) -> list:
    # Cue positions with their trigger phrases.
    found = []
    lowered = text.lower()
    for cue in cues:
        start = 0
        while (True):
            index = lowered.find(cue, start)
            if (index < 0):
                break
            found.append((index, index + len(cue), cue))
            start = index + len(cue)
    return sorted(found)


def AssertionFor(mention: EntityMention, text: str) -> str:
    # A cue before the mention, within its sentence, sets the assertion.
    sentenceStart = text.rfind(".", 0, mention.Start) + 1
    preceding = text[sentenceStart:mention.Start].lower()
    for cue in NEGATION_CUES:
        if (cue in preceding):
            return "negated"
    for cue in HISTORICAL_CUES:
        if (cue in preceding):
            return "historical"
    for cue in HYPOTHETICAL_CUES:
        if (cue in preceding):
            return "hypothetical"
    for cue in FAMILY_CUES:
        if (cue in preceding):
            return "family"
    return "present"


ABBREVIATIONS = {
    "RA": {"rheumatology": "rheumatoid arthritis", "cardiology": "right atrium"},
    "MS": {"neurology": "multiple sclerosis", "cardiology": "mitral stenosis"},
    "PE": {"emergency": "pulmonary embolism", "orthopedics": "pleural effusion"},
}


def ExpandAbbreviation(token: str, specialty: str) -> dict:
    # Institution- and context-sensitive expansion.
    expansion = ABBREVIATIONS.get(token, {}).get(specialty)
    return {"token": token, "specialty": specialty,
            "expansion": expansion or None,
            "ambiguous": token in ABBREVIATIONS and len(ABBREVIATIONS[token]) > 1}


def MapToTerminology(mention: EntityMention, dictionary: dict) -> dict:
    # Confidence recorded; unmapped mentions are reported, never dropped.
    code = dictionary.get(mention.Text.lower())
    return {
        "mention": mention.Text,
        "assertion": mention.Assertion,
        "code": code if (code) else "UNMAPPED",
        "confidence": "exact" if (code) else "none",
        "note": "unmapped mentions feed the dictionary review queue",
    }
```
