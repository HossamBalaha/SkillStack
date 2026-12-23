---
name: gpu-resource-allocator
description: "Optimize vLLM and TGI deployment configurations for maximum throughput: batch sizing, KV-cache management, tensor parallelism, and quantization trade-offs. Use this skill when asked to tune a vLLM or TGI deployment, right-size GPU allocation for inference, configure continuous batching and KV cache, or benchmark inference servers under load."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: llmops-production
tags: [gpu, vllm, inference-serving, kv-cache, throughput]
related: [llmops-production/llm-latency-profiler, llmops-production/llm-infrastructure-provisioner, devops/capacity-planner]
prerequisites: []
outputs: [python, yaml, markdown]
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

# GPU Resource Allocator

## When To Use

- A self-hosted LLM deployment wastes GPUs or misses latency targets.
- Throughput must improve without buying more hardware.
- Tensor parallelism, batch size, and KV-cache settings need tuning.
- Quantization trade-offs (quality versus throughput) must be measured.
- Capacity planning needs requests-per-second per GPU estimates.

## Workflow

1. Baseline the deployment: requests per second, p50/p99 latency, token throughput, and GPU utilization at current settings.
2. Compute the KV-cache budget: model size, context length, and concurrency determine memory per request.
3. Tune continuous batching: max batch size and max queued requests against the latency SLO.
4. Evaluate tensor parallelism: throughput gains versus added latency and GPU count for the model size.
5. Benchmark quantization options (FP16, 8-bit, 4-bit) on the eval suite and load test together — quality and throughput in one decision.
6. Right-size context limits: serving 32k contexts when p99 usage is 4k wastes KV-cache memory.
7. Re-run the load test after each change; throughput and latency move together.
8. Compute the cost per million tokens at the chosen configuration.
9. Document the final config with its benchmark evidence and SLO margins.
10. Set utilization alerts: sustained saturation triggers the scaling playbook.

## Inputs

- The deployment: model, server software, GPU type and count.
- Traffic profile: concurrency, input and output length distributions.
- Latency SLOs and quality requirements.
- The eval suite for quantization decisions.

## Outputs

- A tuned server configuration with benchmark evidence per change.
- A throughput-latency curve at the final settings.
- Quantization decision matrix (quality versus throughput versus cost).
- Capacity math: requests per second per GPU and the scaling trigger.

## Key Rules

- Every configuration change is benchmarked before adoption; theory does not tune servers.
- Quality and throughput are decided together for quantization — never throughput alone.
- KV-cache budget math precedes concurrency tuning; memory limits come first.
- Context limits are sized from measured usage distributions, not the model's maximum.
- Latency SLOs bind every throughput win; a config that breaks p99 is rejected.
- Tensor parallelism is benchmarked per model size; small models often lose on it.
- The final config records its benchmark run ID so the numbers are traceable.
- Cost per million tokens is reported with the pricing assumptions.

## Examples

```python
"""KV-cache budget and throughput math for inference servers.

The functions compute memory-per-request, sustainable concurrency, and
requests-per-second per GPU from measured or specified parameters.
"""


def KVCacheBytesPerRequest(layers: int, kvHeads: int, headDim: int,
                           contextTokens: int, dtypeBytes: int = 2) -> int:
    # KV cache: 2 (key and value) * layers * heads * dim * tokens * dtype.
    return 2 * layers * kvHeads * headDim * contextTokens * dtypeBytes


def SustainableConcurrency(totalKVMemory: int, layers: int, kvHeads: int,
                           headDim: int, contextTokens: int) -> int:
    # How many concurrent requests fit in the KV-cache budget.
    perRequest = KVCacheBytesPerRequest(layers, kvHeads, headDim, contextTokens)
    if (perRequest <= 0):
        return 0
    return totalKVMemory // perRequest


def RequestsPerSecond(avgInterTokenLatencyMs: float, outputTokens: int,
                      concurrency: int) -> float:
    # Steady-state throughput for continuous batching.
    if (avgInterTokenLatencyMs <= 0 or outputTokens <= 0):
        return 0.0
    secondsPerRequest = (avgInterTokenLatencyMs / 1000.0) * outputTokens
    return concurrency / secondsPerRequest


def ContextLimitFromUsage(contextUsage: list, percentile: float = 0.99) -> int:
    # Serve the measured tail, not the model's theoretical maximum.
    if (not contextUsage):
        return 4096
    ordered = sorted(contextUsage)
    index = min(len(ordered) - 1, int(percentile * len(ordered)))
    # Round up to the next power-of-two bucket for allocator friendliness.
    limit = 1024
    while (limit < ordered[index]):
        limit *= 2
    return limit
```
