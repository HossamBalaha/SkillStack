---
name: llm-fine-tuning-pipeline
description: "Automate LoRA and QLoRA fine-tuning jobs end to end: dataset preparation, training configuration, evaluation gates, and artifact export. Use this skill when asked to fine-tune an LLM with LoRA, build a repeatable training pipeline, configure hyperparameters for QLoRA, or validate a fine-tuned checkpoint before deployment."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [fine-tuning, lora, qlora, peft, training-pipeline]
related: [ml-engineering/reproducible-experiment-runner, llmops-production/llm-evaluation-harness, llmops-production/synthetic-data-generator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 2000
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# LLM Fine-Tuning Pipeline

## When To Use

- A base model needs task-specific adaptation with LoRA or QLoRA.
- Fine-tuning must be repeatable: same data, same config, same result.
- A checkpoint must pass evaluation gates before deployment.
- Training data needs preparation, deduplication, and chat-template formatting.
- Adapters must be exported and versioned for serving.

## Workflow

1. Prepare the dataset: clean, deduplicate, and format with the base model's chat template.
2. Split with contamination checks: near-duplicate detection between train and eval splits.
3. Configure LoRA: rank, alpha, target modules, and dropout — justified by task size, not fashion.
4. Configure QLoRA quantization for memory-constrained hardware; verify the base loads at the chosen precision.
5. Set the training hyperparameters: learning rate, schedule, batch size via gradient accumulation, and warmup.
6. Fix the seed and record the full config; the run must be reproducible from the config alone.
7. Train with checkpoints and early eval; log loss and the task metric every N steps.
8. Evaluate the merged and unmerged checkpoints on the held-out suite; compare against the base model.
9. Export the adapter with its config and evaluation evidence; register it in the model registry.
10. Archive the run: config, metrics, dataset snapshot hash, and adapter for reproducibility.

## Inputs

- A prepared training dataset (or the raw data and a preparation budget).
- The base model and its chat template.
- Hardware constraints (GPU memory) determining LoRA vs QLoRA.
- The evaluation suite and the deployment target.

## Outputs

- A reproducible training pipeline script and config.
- A trained LoRA/QLoRA adapter with evaluation evidence.
- A before/after comparison against the base model on the eval suite.
- A registered artifact: adapter, config, metrics, and dataset hash.

## Key Rules

- The chat template must match the base model exactly; a mismatched template quietly ruins training.
- Train/eval contamination is checked with near-duplicate detection before training starts.
- Every hyperparameter is written in the config; nothing important lives in notebook state.
- Evaluation compares against the base model on the same suite — absolute numbers are not evidence of adaptation.
- The adapter carries its base-model hash; an adapter without its base pin is undeployable.
- Learning rate and rank changes are made one at a time with eval evidence.
- Failed runs are archived with their metrics; negative results guide the next config.
- The final artifact includes the dataset snapshot hash so data provenance survives.

## Examples

```yaml
# QLoRA fine-tuning configuration (single source of truth for the run).
run_name: support-triage-qlora-v3
seed: 42
base_model:
  name: "instruct-base-8b"
  revision: "2026-11-01"
  quantization: "4bit-nf4"
  chat_template: "chatml"
dataset:
  train: "s3://datasets/support-triage/train-2026-12.jsonl"
  eval: "s3://datasets/support-triage/eval-2026-12.jsonl"
  snapshot_hash: "sha256:9f31c2..."
  contamination_check:
    method: "near-duplicate"
    threshold: 0.92
lora:
  r: 16
  alpha: 32
  dropout: 0.05
  target_modules: ["q_proj", "k_proj", "v_proj", "o_proj"]
training:
  learning_rate: 0.0002
  lr_scheduler: "cosine"
  warmup_ratio: 0.03
  per_device_batch: 4
  gradient_accumulation: 8
  epochs: 3
  max_seq_length: 2048
  eval_every_steps: 200
  early_stop_patience: 3
evaluation:
  suite: "triage-evals@2026-11"
  gates:
    - metric: "exact_match"
      min: 0.82
    - metric: "judge_correctness"
      min_delta_vs_base: 0.05
export:
  merge_adapter: false
  registry: "model-registry"
  artifact_prefix: "support-triage"
```
