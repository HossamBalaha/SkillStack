# 🛡️ AI Security & Compliance

> Threat modeling, red-teaming, and compliance for AI systems: MITRE ATLAS mappings, injection fuzzing, fairness audits, and the OWASP LLM Top 10 defenses.
> This theme contains **20 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `ai-security-compliance/` theme holds 20 independent skills. Skills are loaded on demand: the maestro routes
the task here when it matches this theme's domain, then the skill's `SKILL.md` takes over with its
own workflow, inputs, outputs, key rules, and runnable examples. Nothing here requires installing
anything — the skills are instructions an agent follows, not packages it imports.

## Quick Start

1. Locate the skill that matches your task in the table below.
2. Open `<skill-folder>/SKILL.md` and read the YAML frontmatter first.
3. Confirm `description`, `difficulty`, and `prerequisites` fit the task.
4. Read the body in full — especially **Key Rules**, which carries the non-negotiables.
5. Follow the workflow top to bottom; the **Examples** section shows the expected shape.
6. When the task chains beyond this theme, follow the `related` pointers.

## Skills

| # | Skill | Description | Difficulty | Tags | Related |
|---|------|-------------|------------|------|---------|
| 1 | [`adversarial-robustness-tester`](adversarial-robustness-tester/SKILL.md) | Generate FGSM, PGD, and boundary adversarial examples for computer-vision models and measure robustness under attack | advanced | `adversarial-examples`, `fgsm`, `pgd`, `robustness` | `metrics-computation-suite`, `ai-red-team-reporter` |
| 2 | [`agentic-tool-misuse-detector`](agentic-tool-misuse-detector/SKILL.md) | Monitor, restrict, and audit tool calls made by AI agents: detect excessive, unauthorized, or anomalous invocations and enforce per-task budgets | advanced | `tool-misuse`, `agent-monitoring`, `function-calling`, `budgets` | `tool-calling-validator`, `ai-access-control-designer` |
| 3 | [`ai-access-control-designer`](ai-access-control-designer/SKILL.md) | Design role-based and attribute-based access controls for LLM applications, covering user permissions, tool scopes, data entitlements, and model-feature gating | advanced | `access-control`, `rbac`, `abac`, `least-privilege` | `agentic-tool-misuse-detector`, `agent-identity-manager` |
| 4 | [`ai-bias-fairness-auditor`](ai-bias-fairness-auditor/SKILL.md) | Run demographic parity, equalized odds, and disparate-impact checks on model predictions and produce a defensible fairness audit | advanced | `fairness`, `bias-audit`, `demographic-parity`, `equalized-odds` | `algorithmic-audit-reporter`, `evaluation-harness-builder` |
| 5 | [`ai-compliance-mapper`](ai-compliance-mapper/SKILL.md) | Map an AI system's technical controls to the EU AI Act, NIST AI RMF, and ISO/IEC 42001 requirements and produce a readiness assessment | advanced | `eu-ai-act`, `nist-airmf`, `iso-42001`, `compliance-mapping` | `ai-security-policy-writer`, `ai-impact-assessment` |
| 6 | [`ai-incident-responder`](ai-incident-responder/SKILL.md) | Draft post-mortems, containment playbooks, and disclosure timelines for AI-specific breaches such as prompt-injection compromise, data poisoning, model theft, or harmful-output incidents | intermediate | `incident-response`, `post-mortem`, `containment`, `ai-breaches` | `llm-threat-modeler`, `ai-security-policy-writer` |
| 7 | [`ai-red-team-reporter`](ai-red-team-reporter/SKILL.md) | Generate structured vulnerability reports for AI systems with severity scoring adapted to AI risks, reproducer steps, and remediation guidance | intermediate | `red-team-reporting`, `vulnerability-management`, `severity-scoring`, `reproducers` | `llm-threat-modeler`, `prompt-injection-fuzzer` |
| 8 | [`ai-security-policy-writer`](ai-security-policy-writer/SKILL.md) | Draft acceptable-use, model-governance, and security policies for enterprise GenAI adoption, covering approved tools, data handling tiers, incident duties, and review gates | intermediate | `security-policy`, `acceptable-use`, `genai-governance`, `standards` | `ai-compliance-mapper`, `ai-incident-responder` |
| 9 | [`ai-supply-chain-scanner`](ai-supply-chain-scanner/SKILL.md) | Scan Hugging Face repositories, pickle checkpoints, and model artifacts for malicious code execution, unsafe deserialization, and tampered weights before they enter an environment | advanced | `supply-chain`, `pickle-scanning`, `model-artifacts`, `sbom` | `llm-dependency-auditor`, `dependency-vulnerability-scanner` |
| 10 | [`data-poisoning-detector`](data-poisoning-detector/SKILL.md) | Identify anomalous, backdoored, or manipulated samples in training datasets before they corrupt a model | advanced | `data-poisoning`, `backdoor-detection`, `dataset-audit`, `training-integrity` | `data-quality-validator`, `ai-supply-chain-scanner` |
| 11 | [`deepfake-media-analyzer`](deepfake-media-analyzer/SKILL.md) | Detect AI-generated or AI-manipulated audio, video, and images using forensic indicators: spectral artifacts, blending boundaries, compression ghosts, and physiological inconsistencies | advanced | `deepfake-detection`, `media-forensics`, `synthetic-media`, `spectral-analysis` | `model-watermark-verifier`, `ai-text-detector` |
| 12 | [`llm-dependency-auditor`](llm-dependency-auditor/SKILL.md) | Audit Python and JavaScript dependencies in AI projects for known CVEs, malicious packages, and supply-chain risk specific to the LLM ecosystem | intermediate | `dependencies`, `cve-audit`, `supply-chain`, `typosquatting` | `ai-supply-chain-scanner`, `dependency-vulnerability-scanner` |
| 13 | [`llm-jailbreak-simulator`](llm-jailbreak-simulator/SKILL.md) | Execute multi-turn red-teaming campaigns against LLM systems using structured attack personas and escalation ladders, in the style of PyRIT and Garak harnesses | advanced | `jailbreak`, `red-teaming`, `multi-turn`, `attack-personas` | `prompt-injection-fuzzer`, `ai-red-team-reporter` |
| 14 | [`llm-output-sanitizer`](llm-output-sanitizer/SKILL.md) | Implement regex and NLP-based output filters that scrub PII, secrets, injected instructions, and unsafe content from LLM responses before they reach users or downstream tools | intermediate | `output-filtering`, `pii-redaction`, `guardrails`, `content-policy` | `pii-leak-detector`, `rag-context-poisoning-guard` |
| 15 | [`llm-threat-modeler`](llm-threat-modeler/SKILL.md) | Map AI system architectures to MITRE ATLAS tactics and techniques and produce a structured threat model for LLM applications | advanced | `threat-modeling`, `mitre-atlas`, `llm-security`, `owasp-llm` | `prompt-injection-fuzzer`, `agentic-tool-misuse-detector` |
| 16 | [`model-extraction-auditor`](model-extraction-auditor/SKILL.md) | Test model-serving APIs for extraction and membership-inference exposure: how much of the model an attacker can reconstruct through queries and whether training records leak through predictions | advanced | `model-extraction`, `membership-inference`, `api-security`, `ip-protection` | `model-inversion-defender`, `llm-output-sanitizer` |
| 17 | [`model-inversion-defender`](model-inversion-defender/SKILL.md) | Apply differential privacy, output perturbation, and aggregation defenses that prevent reconstruction of training data from model outputs | advanced | `model-inversion`, `differential-privacy`, `reconstruction-risk`, `output-perturbation` | `model-extraction-auditor`, `data-anonymizer` |
| 18 | [`model-watermark-verifier`](model-watermark-verifier/SKILL.md) | Detect and verify statistical watermarks in generated text or images, and evaluate watermark robustness against paraphrase and cropping | advanced | `watermarking`, `ai-content-detection`, `provenance`, `text-statistics` | `ai-text-detector`, `ai-watermark-detector` |
| 19 | [`prompt-injection-fuzzer`](prompt-injection-fuzzer/SKILL.md) | Generate and execute adversarial prompt suites that test LLM endpoints for direct and indirect prompt injection, jailbreaks, and instruction override | advanced | `prompt-injection`, `fuzzing`, `red-teaming`, `jailbreak` | `llm-jailbreak-simulator`, `rag-context-poisoning-guard` |
| 20 | [`rag-context-poisoning-guard`](rag-context-poisoning-guard/SKILL.md) | Detect and sanitize hidden instructions, injected directives, and poisoned passages inside retrieved RAG documents before they reach the model | advanced | `rag-security`, `indirect-injection`, `retrieval-hardening`, `document-sanitization` | `prompt-injection-fuzzer`, `llm-output-sanitizer` |

## Difficulty Breakdown

Across **20** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 5 skill(s)
- **Advanced** — 15 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`llm-threat-modeler` → `prompt-injection-fuzzer` → `ai-red-team-reporter`**
- **`data-poisoning-detector` → `ai-supply-chain-scanner` → `llm-dependency-auditor`**
- **`ai-compliance-mapper` → `ai-security-policy-writer` → `ai-incident-responder`**

## Back to Master

← [Back to SkillStack README](../README.md)
