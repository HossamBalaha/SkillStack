---
name: ai-supply-chain-scanner
description: "Scan Hugging Face repositories, pickle checkpoints, and model artifacts for malicious code execution, unsafe deserialization, and tampered weights before they enter an environment. Use this skill when asked to vet a third-party model for supply-chain risk, scan pickle or .safetensors files for embedded payloads, or gate model downloads on artifact safety."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: ai-security-compliance
tags: [supply-chain, pickle-scanning, model-artifacts, sbom, deserialization]
related: [ai-security-compliance/llm-dependency-auditor, software-testing-qa/dependency-vulnerability-scanner, devops/container-image-hardener]
prerequisites: []
outputs: [python, markdown, json]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# AI Supply Chain Scanner

## When To Use

- A team wants to download a third-party model or dataset and needs a safety verdict first.
- A CI pipeline downloads model artifacts and must block malicious ones.
- A pickle checkpoint from an unknown origin requires inspection before loading.
- An audit needs an SBOM-style inventory of every model artifact in the environment.
- A suspicious model file arrived and must be triaged without executing it.

## Workflow

1. Inventory the artifact: source repo, uploader history, download counts, and file types present.
2. Refuse to load anything with the Python interpreter attached; scan bytes statically, never import.
3. For pickle files, parse the opcode stream and flag REDUCE, BUILD, and GLOBAL opcodes that reference dangerous builtins.
4. For safetensors and ONNX, verify the header schema and confirm no code-execution channels exist in the container format.
5. Check every file in the repo, not only the weights: config.json, preprocessor configs, and custom code files (`.py`) can carry payloads.
6. Cross-reference the commit history for post-publication weight swaps and re-uploads.
7. Hash every artifact and record the hashes so later tampering is detectable.
8. Score the verdict: safe, conditional (load with restricted runtime), or blocked, with reasons.
9. Emit the report plus a machine-readable manifest consumed by the download gate.
10. Keep signatures of blocked artifacts so they are recognized on sight next time.

## Inputs

- The artifact source (Hugging Face repo ID, URL, or local file path).
- The intended runtime (transformers pipeline, raw pickle load, ONNX runtime).
- The organization's risk policy for third-party models.
- Optional: prior manifests to diff against.

## Outputs

- A per-artifact scan report: file inventory, opcode findings, and verdict.
- A machine-readable manifest (hashes, versions, verdict) for the download gate.
- A blocked-artifact signature list for repeat detection.
- Remediation guidance for conditional verdicts (safetensors conversion, code loading disabled).

## Key Rules

- Never import, unpickle, or execute an unvetted artifact; scanning is static analysis only.
- Prefer safetensors over pickle whenever the upstream offers both, and say so in the verdict.
- Custom code files (`trust_remote_code`) are the highest-risk channel; flag them loudly.
- Every verdict cites the exact file and byte-level evidence behind it.
- Uploader history and download counts are context, never proof of safety.
- Hashes are recorded before the verdict is issued, so the verdict binds to exact bytes.
- A 'conditional' verdict must state the runtime restrictions that make it acceptable.
- The scanner itself runs in a sandbox with no credentials an artifact could exfiltrate.

## Examples

```python
"""Static pickle-opcode scanner for model checkpoints.

Unpickling executes REDUCE opcodes, so the scan parses the opcode stream
without ever calling pickle.loads. Dangerous globals are matched by name.
"""

import pickletools
import io


DANGEROUS_GLOBALS = {
    "builtins.eval", "builtins.exec", "builtins.compile",
    "os.system", "os.popen", "os.exec", "os.spawn",
    "subprocess.Popen", "subprocess.run", "subprocess.call",
    "builtins.__import__",
}


def ScanPickleOpcodes(data: bytes) -> list:
    # Parse the opcode stream and flag control-flow-relevant operations.
    findings = []
    seenGlobals = set()
    try:
        for opcode, arg, position in pickletools.genops(io.BytesIO(data)):
            if (opcode.name == "GLOBAL" and arg):
                seenGlobals.add(arg.replace(" ", ""))
            if (opcode.name in {"REDUCE", "BUILD", "OBJ", "INST", "NEWOBJ"}):
                findings.append({"opcode": opcode.name, "position": position})
    except (ValueError, EOFError, pickletools.OpcodeInfo) as error:
        findings.append({"opcode": "PARSE_ERROR", "detail": str(error)})
    for moduleName in sorted(seenGlobals & DANGEROUS_GLOBALS):
        findings.append({"opcode": "DANGEROUS_GLOBAL", "detail": moduleName})
    return findings


def Verdict(findings: list) -> str:
    # Blocked on any dangerous global or parse error; safe otherwise.
    for finding in findings:
        if (finding["opcode"] in {"DANGEROUS_GLOBAL", "PARSE_ERROR"}):
            return "blocked"
    return "safe" if (not findings) else "conditional"
```

## References

- pickletools — opcode disassembler: https://docs.python.org/3/library/pickletools.html
- safetensors format — https://huggingface.co/docs/safetensors/index
