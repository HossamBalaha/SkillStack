# ⚙️ LLMOps Production

> Operating LLMs in production: evaluation harnesses, prompt versioning, cost optimization, vector store maintenance, guardrails, and GPU serving.
> This theme contains **20 skills**. Each skill folder holds a `SKILL.md` whose YAML frontmatter
> declares `name`, `description`, `difficulty`, `tags`, and `related` — load any skill on demand and
> follow its `related` pointers when a task chains.

## Theme Overview

The `llmops-production/` theme holds 20 independent skills. Skills are loaded on demand: the maestro routes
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
| 1 | [`embedding-drift-monitor`](embedding-drift-monitor/SKILL.md) | Track cosine-similarity shifts in embedding spaces to detect corpus, query, and model drift in RAG and retrieval systems | advanced | `drift`, `embeddings`, `monitoring`, `rag-health` | `vector-db-maintenance`, `data-drift-monitor` |
| 2 | [`gpu-resource-allocator`](gpu-resource-allocator/SKILL.md) | Optimize vLLM and TGI deployment configurations for maximum throughput: batch sizing, KV-cache management, tensor parallelism, and quantization trade-offs | advanced | `gpu`, `vllm`, `inference-serving`, `kv-cache` | `llm-latency-profiler`, `llm-infrastructure-provisioner` |
| 3 | [`llm-caching-strategizer`](llm-caching-strategizer/SKILL.md) | Design exact and semantic caching layers for LLM responses: cache keys, TTL policies, invalidation, and hit-rate measurement | advanced | `caching`, `semantic-cache`, `invalidation`, `hit-rate` | `llm-cost-optimizer`, `llm-observability-setup` |
| 4 | [`llm-cost-optimizer`](llm-cost-optimizer/SKILL.md) | Analyze token usage, prompt bloat, and model routing to cut LLM spending without hurting quality | intermediate | `cost-optimization`, `token-usage`, `model-routing`, `caching` | `model-router-configurator`, `llm-caching-strategizer` |
| 5 | [`llm-deployment-guardrail`](llm-deployment-guardrail/SKILL.md) | Implement rate limiting, input validation, circuit breakers, and content filters around LLM APIs to keep deployments safe and available | advanced | `guardrails`, `rate-limiting`, `circuit-breaker`, `input-validation` | `llm-output-sanitizer`, `model-router-configurator` |
| 6 | [`llm-evaluation-harness`](llm-evaluation-harness/SKILL.md) | Build custom evaluation suites for LLM applications combining LLM-as-a-judge scoring, BLEU and ROUGE overlap, and semantic similarity metrics | advanced | `evaluation`, `llm-as-judge`, `bleu`, `rouge` | `evaluation-harness-builder`, `prompt-versioning-manager` |
| 7 | [`llm-feedback-loop-builder`](llm-feedback-loop-builder/SKILL.md) | Design flows that capture explicit ratings and implicit signals from users and route them into evaluation sets, prompt improvements, and fine-tuning data | advanced | `feedback-loops`, `user-signals`, `preference-data`, `rlhf` | `llm-hallucination-tracker`, `llm-evaluation-harness` |
| 8 | [`llm-fine-tuning-pipeline`](llm-fine-tuning-pipeline/SKILL.md) | Automate LoRA and QLoRA fine-tuning jobs end to end: dataset preparation, training configuration, evaluation gates, and artifact export | advanced | `fine-tuning`, `lora`, `qlora`, `peft` | `reproducible-experiment-runner`, `llm-evaluation-harness` |
| 9 | [`llm-hallucination-tracker`](llm-hallucination-tracker/SKILL.md) | Log, categorize, and analyze hallucinated outputs in production to feed RAG knowledge-base fixes and model improvements | intermediate | `hallucination`, `factuality`, `feedback-loop`, `error-taxonomy` | `hallucination-detector`, `citation-hallucination-detector` |
| 10 | [`llm-infrastructure-provisioner`](llm-infrastructure-provisioner/SKILL.md) | Deploy scalable LLM serving infrastructure with Terraform and Helm: GPU node pools, inference server deployments, autoscaling, and storage | advanced | `infrastructure`, `terraform`, `helm`, `gpu-clusters` | `gpu-resource-allocator`, `terraform-module-author` |
| 11 | [`llm-latency-profiler`](llm-latency-profiler/SKILL.md) | Profile end-to-end latency in LLM and RAG pipelines, break time into retrieval, queueing, prefill, and decode stages, and drive optimization | advanced | `latency`, `profiling`, `time-to-first-token`, `performance` | `gpu-resource-allocator`, `llm-caching-strategizer` |
| 12 | [`llm-observability-setup`](llm-observability-setup/SKILL.md) | Instrument LLM applications with OpenTelemetry tracing, structured logging, and quality metrics so every generation is traceable and measurable | advanced | `observability`, `opentelemetry`, `tracing`, `structured-logging` | `opentelemetry-instrumenter`, `llm-latency-profiler` |
| 13 | [`llm-security-scanner`](llm-security-scanner/SKILL.md) | Integrate automated LLM security checks into CI/CD: injection test suites, output-policy scans, and dependency audits run on every change to prompts or models | advanced | `security-scanning`, `ci-cd`, `injection-regression`, `policy-checks` | `prompt-injection-fuzzer`, `llm-deployment-guardrail` |
| 14 | [`model-registry-manager`](model-registry-manager/SKILL.md) | Version, tag, and promote ML and LLM artifacts across staging and production with lineage, approval gates, and rollback | intermediate | `model-registry`, `versioning`, `promotion`, `lineage` | `llm-fine-tuning-pipeline`, `gitops-deployment-builder` |
| 15 | [`model-router-configurator`](model-router-configurator/SKILL.md) | Configure dynamic routing that sends queries to different LLMs based on complexity, cost, and latency with measured fallback paths | advanced | `model-routing`, `complexity-classification`, `fallbacks`, `cost-performance` | `llm-cost-optimizer`, `llm-evaluation-harness` |
| 16 | [`prompt-versioning-manager`](prompt-versioning-manager/SKILL.md) | Track, A/B test, and roll back prompt templates with semantic versioning, change logs, and measured release gates | intermediate | `prompt-versioning`, `ab-testing`, `rollback`, `change-management` | `llm-evaluation-harness`, `prompt-versioning-system` |
| 17 | [`rag-chunking-optimizer`](rag-chunking-optimizer/SKILL.md) | Test and select text splitting strategies — fixed-size, sentence, semantic, and hierarchical chunking — against retrieval accuracy for a corpus | advanced | `rag`, `chunking`, `text-splitting`, `retrieval-accuracy` | `rag-retrieval-evaluator`, `vector-db-maintenance` |
| 18 | [`rag-retrieval-evaluator`](rag-retrieval-evaluator/SKILL.md) | Measure recall, precision, and MRR of the retrieval component independently of generation, with labeled relevance sets and slicing by query type | advanced | `retrieval-evaluation`, `recall`, `mrr`, `relevance-sets` | `rag-chunking-optimizer`, `llm-evaluation-harness` |
| 19 | [`synthetic-data-generator`](synthetic-data-generator/SKILL.md) | Create high-quality, privacy-preserving synthetic datasets for model fine-tuning and evaluation with schema fidelity, statistical realism, and privacy guarantees | advanced | `synthetic-data`, `privacy`, `fine-tuning`, `data-generation` | `test-data-factory`, `data-anonymizer` |
| 20 | [`vector-db-maintenance`](vector-db-maintenance/SKILL.md) | Manage vector database operations: index rebuilds, metadata filtering schemes, garbage collection of stale embeddings, and capacity planning | advanced | `vector-database`, `indexing`, `metadata-filtering`, `garbage-collection` | `rag-chunking-optimizer`, `embedding-drift-monitor` |

## Difficulty Breakdown

Across **20** skills in this theme, the difficulty distribution is:

- **Beginner** — 0 skill(s)
- **Intermediate** — 4 skill(s)
- **Advanced** — 16 skill(s)

Beginner skills are safe to load cold. Intermediate skills assume familiarity with the theme's domain.
Advanced skills expect the operator to have read the prerequisites first.

## Skill Chains in This Theme

Skills rarely run in isolation. The chains below are the natural sequences inside this theme:

- **`llm-evaluation-harness` → `prompt-versioning-manager` → `llm-cost-optimizer`**
- **`rag-chunking-optimizer` → `rag-retrieval-evaluator` → `vector-db-maintenance`**
- **`llm-observability-setup` → `llm-hallucination-tracker` → `llm-feedback-loop-builder`**

## Back to Master

← [Back to SkillStack README](../README.md)
