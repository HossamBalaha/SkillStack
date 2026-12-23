---
name: dicom-image-processor
description: "Process DICOM medical imaging data correctly: tag handling, windowing, pixel value transforms, and de-identification of identifying metadata. Use this skill when asked to read or convert DICOM files, apply window/level correctly, build medical imaging pipelines, de-identify DICOM headers, or prepare imaging data for model training."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: healthcare-ai-compliance
tags: [dicom, medical-imaging, windowing, metadata-de-identification, radiology]
related: [healthcare-ai-compliance/hipaa-data-handler, ml-engineering/reproducible-experiment-runner, visualization/publication-figure-maker]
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

# DICOM Image Processor

## When To Use

- DICOM files must be read, converted, or batch-processed.
- Window/level display transforms must be applied correctly.
- DICOM headers need de-identification before research use.
- Imaging data feeds an ML pipeline with correct preprocessing.
- Pixel data and metadata must stay consistent through transforms.

## Workflow

1. Read with a real DICOM library and respect the transfer syntax; never parse the pixel array raw.
2. Check the modality (CT, MR, US, XA) before applying any transform — the rescale semantics differ.
3. Apply rescale slope and intercept to get the true values (Hounsfield units for CT) before any analysis.
4. Implement windowing for display: window center and width from the tags or the task's convention; display transforms never alter stored values.
5. Handle the geometry: slice spacing, orientation vectors, and PatientPosition define the volume; stacking by instance number alone is a classic bug.
6. De-identify the headers: remove the identifying tags (name, IDs, dates, institution) and replace with consistent pseudonyms; keep the tags research needs (modality, body part, acquisition parameters).
7. Preserve provenance: the de-identified file records its de-identification method in the header where the standard allows.
8. Validate batch integrity: every series keeps its frame of reference; corrupted or truncated files are quarantined with their error.
9. Convert with explicit conventions: bit depth, signedness, and endianness stated in the output format.
10. Test with real anonymized samples across modalities; DICOM's optional tags make synthetic-only testing a trap.

## Inputs

- The DICOM files or the study inventory.
- The processing goal (display, research, ML training, archive).
- The de-identification requirements.
- Target formats for conversion if any.

## Outputs

- A DICOM processing pipeline honoring rescale and geometry semantics.
- Correct windowing for display without altering stored data.
- De-identified headers with consistent pseudonymization.
- Batch validation with quarantine for corrupt files.

## Key Rules

- Rescale slope and intercept apply before any analysis; raw stored values are not measurements.
- Window/level is a display transform; the stored pixels never change for a viewer.
- Volume geometry comes from spacing and orientation vectors, not instance-number sorting alone.
- De-identification removes identifiers and records its method; keep the clinical tags research needs.
- Pseudonyms are consistent: one patient maps to one pseudonym across every file in the batch.
- Transfer syntax is respected; a library that fails to decode is information, not an obstacle to route around.
- Every output states bit depth, signedness, and endianness explicitly.
- Testing uses real anonymized samples per modality; optional-tag diversity breaks synthetic-only pipelines.

## Examples

```python
"""DICOM semantics: rescale, windowing, geometry, de-identification.

The functions model the tag-driven transforms every pipeline must
honor, independent of the DICOM library in use.
"""

from dataclasses import dataclass


@dataclass
class DicomHeader:
    Modality: str
    RescaleSlope: float
    RescaleIntercept: float
    WindowCenter: float
    WindowWidth: float
    SliceThickness: float
    ImagePositionPatient: tuple    # (x, y, z)
    ImageOrientationPatient: tuple # row and column direction cosines


def ApplyRescale(storedPixels: list, header: DicomHeader) -> list:
    # True values (e.g., Hounsfield units) = stored * slope + intercept.
    slope = header.RescaleSlope if (header.RescaleSlope) else 1.0
    intercept = header.RescaleIntercept if (header.RescaleIntercept is not None) else 0.0
    return [value * slope + intercept for value in storedPixels]


def WindowForDisplay(truePixels: list, header: DicomHeader) -> list:
    # Display transform only: stored and true values are untouched.
    center, width = header.WindowCenter, header.WindowWidth
    low, high = center - width / 2, center + width / 2
    span = max(high - low, 1e-9)
    return [max(0.0, min(1.0, (value - low) / span)) for value in truePixels]


def SliceNormal(header: DicomHeader) -> tuple:
    # The slice normal is the cross product of the orientation cosines.
    r = header.ImageOrientationPatient[:3]
    c = header.ImageOrientationPatient[3:]
    return (
        r[1] * c[2] - r[2] * c[1],
        r[2] * c[0] - r[0] * c[2],
        r[0] * c[1] - r[1] * c[0],
    )


IDENTIFYING_TAGS = [
    "PatientName", "PatientID", "PatientBirthDate", "PatientAddress",
    "AccessionNumber", "StudyDate", "SeriesDate", "InstitutionName",
    "ReferringPhysicianName", "StationName",
]


def DeidentifyHeader(header: dict, pseudonymMap: dict, sourceKey: str) -> dict:
    # Consistent pseudonymization: one patient, one pseudonym, always.
    pseudonym = pseudonymMap.setdefault(sourceKey, f"ANON{len(pseudonymMap) + 1:06d}")
    cleaned = dict(header)
    for tag in IDENTIFYING_TAGS:
        cleaned.pop(tag, None)
    cleaned["PatientID"] = pseudonym
    cleaned["DeidentificationMethod"] = "custom-safe-harbor-v2"
    return cleaned


def BatchIntegrity(seriesFiles: list) -> dict:
    # One frame of reference per series; corruption quarantines.
    frames = {f.get("FrameOfReferenceUID") for f in seriesFiles}
    corrupt = [f.get("SOPInstanceUID") for f in seriesFiles if (not f.get("PixelData"))]
    return {"consistent_geometry": len(frames) == 1,
            "quarantined": corrupt}
```

## References

- DICOM standard — https://www.dicomstandard.org/
