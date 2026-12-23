---
name: edge-ai-model-optimizer
description: "Optimize AI models for edge deployment: quantization, pruning, operator fusion, and latency benchmarking on target hardware. Use this skill when asked to run a model on an edge device, quantize a model for ARM or NPU, reduce model latency or memory, or benchmark edge inference honestly."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: robotics-automation
tags: [edge-deployment, quantization, pruning, onnx, latency-benchmarking]
related: [ml-engineering/inference-pipeline-builder, robotics-automation/simulation-environment-builder, llmops-production/gpu-resource-allocator]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: advanced
estimated_tokens: 1900
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Edge AI Model Optimizer

## When To Use

- A model must run on an edge device (Jetson, Raspberry Pi, NPU).
- Latency or memory exceeds the device budget.
- Quantization needs applying without unacceptable accuracy loss.
- Edge inference needs honest benchmarking.
- A model needs conversion (ONNX, TensorRT, TFLite) for the target runtime.

## Workflow

1. Profile before optimizing: per-layer latency and memory on the TARGET device — the bottleneck on the Jetson is not the bottleneck on the laptop.
2. Set the budgets explicitly: latency p99, memory, and power; optimization without budgets is a hobby.
3. Try quantization first: INT8 post-training quantization is the highest-leverage single change; measure accuracy with the eval suite.
4. Apply quantization-aware training when post-training loses too much accuracy: the training loop simulates the quantized arithmetic.
5. Prune structurally: channel pruning keeps the hardware-friendly shapes; unstructured sparsity helps on paper and nothing on most accelerators.
6. Fuse and convert for the runtime: operator fusion, ONNX graph cleaning, and the target runtime's converter (TensorRT, TFLite, CoreML).
7. Benchmark honestly: warmup runs, many iterations, percentiles reported, and the exact device state (power mode, clocks) recorded.
8. Compare accuracy AND latency together: every optimization lands as a pair of numbers.
9. Respect the thermal reality: sustained performance, not burst; throttling is part of the benchmark.
10. Version the optimized artifacts: model, conversion config, and the benchmark evidence travel together.

## Inputs

- The trained model and its accuracy baseline.
- The target device with its runtime and memory budget.
- The latency and power requirements.
- The evaluation set for accuracy verification.

## Outputs

- A target-device profile with per-layer bottlenecks.
- Quantization configurations with accuracy/latency pairs.
- Converted artifacts for the target runtime.
- Sustained-performance benchmarks with thermal behavior recorded.

## Key Rules

- Profiling happens on the target device; cross-device profiling optimizes the wrong bottleneck.
- Budgets precede optimization; without a number, 'faster' is a feeling.
- INT8 post-training quantization is tried before anything exotic.
- Structural pruning only: unstructured sparsity is a paper result, not an accelerator feature.
- Benchmarks report percentiles after warmup, with the device's power mode recorded.
- Sustained, not burst: thermal throttling is part of the measurement.
- Every artifact carries its accuracy/latency pair and the config that produced it.
- Accuracy verification runs on the full eval set, not a handful of samples.

## Examples

```python
"""Edge optimization: quantization decisions and honest benchmarking.

The functions model the decision loop: quantize, measure the pair,
and benchmark with warmup and percentiles on the target device.
"""

from dataclasses import dataclass
import random
import statistics
import time


@dataclass
class OptimizationCandidate:
    Name: str                  # "fp32", "int8-ptq", "int8-qat", "pruned-50"
    AccuracyPercent: float
    LatencyMsP99: float
    MemoryMb: float


def SelectCandidate(candidates: list, latencyBudgetMs: float,
                    memoryBudgetMb: float, accuracyFloor: float) -> dict:
    # Feasible set first, then highest accuracy within the budgets.
    feasible = [c for c in candidates
                if (c.LatencyMsP99 <= latencyBudgetMs
                    and c.MemoryMb <= memoryBudgetMb
                    and c.AccuracyPercent >= accuracyFloor)]
    if (not feasible):
        return {"selected": None,
                "reason": "no candidate meets the budgets; relax one explicitly"}
    best = max(feasible, key=lambda c: c.AccuracyPercent)
    return {"selected": best.Name, "accuracy": best.AccuracyPercent,
            "latency_p99_ms": best.LatencyMsP99, "memory_mb": best.MemoryMb}


def Benchmark(model, iterations: int = 200, warmup: int = 20,
              powerMode: str = "max-n") -> dict:
    # Honest benchmarking: warmup, percentiles, device state recorded.
    for _ in range(warmup):
        model.infer()
    latencies = []
    for _ in range(iterations):
        start = time.perf_counter()
        model.infer()
        latencies.append((time.perf_counter() - start) * 1000)
    ordered = sorted(latencies)
    return {
        "power_mode": powerMode,
        "iterations": iterations,
        "p50_ms": round(statistics.median(ordered), 2),
        "p95_ms": round(ordered[int(0.95 * iterations) - 1], 2),
        "p99_ms": round(ordered[int(0.99 * iterations) - 1], 2),
        "max_ms": round(ordered[-1], 2),
    }


def SustainedBenchmark(model, seconds: float = 60.0) -> dict:
    # Throttling is part of the measurement: run long enough to heat up.
    latencies = []
    deadline = time.monotonic() + seconds
    while (time.monotonic() < deadline):
        start = time.perf_counter()
        model.infer()
        latencies.append((time.perf_counter() - start) * 1000)
    firstQuarter = statistics.mean(latencies[:len(latencies) // 4])
    lastQuarter = statistics.mean(latencies[-len(latencies) // 4:])
    return {
        "inferences": len(latencies),
        "early_mean_ms": round(firstQuarter, 2),
        "late_mean_ms": round(lastQuarter, 2),
        "thermal_degradation": round(100 * (lastQuarter - firstQuarter)
                                     / max(firstQuarter, 1e-9), 1),
        "note": "sustained numbers, not burst, are the deployment truth",
    }
```
