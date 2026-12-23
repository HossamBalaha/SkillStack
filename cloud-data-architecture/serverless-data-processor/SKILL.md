---
name: serverless-data-processor
description: "Design event-driven data transformations using cloud functions: trigger wiring, idempotent handlers, cold-start budgets, and cost modeling. Use this skill when asked to build serverless data processing, wire functions to event triggers, make handlers idempotent, or decide when serverless beats containers for data work."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [serverless, event-driven, cloud-functions, idempotency, cost-modeling]
related: [cloud-data-architecture/streaming-pipeline-builder, cloud-data-architecture/cloud-cost-optimizer, data-engineering/etl-pipeline-builder]
prerequisites: []
outputs: [python, yaml, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: false
  execute_code: true
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# Serverless Data Processor

## When To Use

- Data transformations must run on arrival without managing servers.
- Event triggers (object uploads, queue messages) should drive processing.
- Handlers must be idempotent because deliveries retry.
- Cold starts and timeouts matter for the workload.
- Serverless versus containers needs a reasoned decision.

## Workflow

1. Decide serverless honestly: short, stateless, event-triggered work fits; long or stateful work does not.
2. Design the trigger wiring: object storage events, queue subscriptions, or schedules — one event, one purpose.
3. Write the handler as a pure function of the event: parse, transform, write; no hidden state between invocations.
4. Make retries safe: idempotency keys on outputs and duplicate detection on inputs.
5. Handle failures with DLQs: poison events land somewhere visible with their payloads.
6. Set timeouts and memory deliberately; memory often buys CPU on function platforms — sizing is a performance lever.
7. Wire observability: structured logs per invocation, duration, and outcome to the pipeline's telemetry.
8. Model the cost: per-invocation pricing versus a container at the same throughput; include cold starts.
9. Test locally with the platform's event schema; production differences bite at deploy time.
10. Add concurrency limits so a burst cannot fan out into an unbounded bill.

## Inputs

- The event sources and their schemas.
- The transformation logic and its statelessness.
- Volume patterns: steady, bursty, or spiky.
- Latency and cost requirements.

## Outputs

- A trigger wiring design with one purpose per event type.
- An idempotent handler implementation pattern.
- DLQ and failure-handling configuration.
- A cost model versus the container alternative.

## Key Rules

- Handlers are pure functions of the event; hidden state between invocations is a defect.
- Every output carries an idempotency key; retried deliveries produce identical results.
- Poison events go to a DLQ with payload intact; invisible failures are worse than failures.
- Timeouts and memory are set from measurement, not defaults.
- Concurrency limits exist; an unbounded fan-out is a cost incident.
- The serverless-versus-container decision includes the cost model and cold-start budget.
- Structured logs per invocation join the pipeline's telemetry, not a separate island.
- Local tests use the platform's real event schema.

## Examples

```python
"""An idempotent serverless handler for object-arrival events.

The handler is a pure function of the event; idempotency keys
make retried deliveries safe; poison events route to the DLQ.
"""

import hashlib


def IdempotencyKey(bucket: str, key: str, etag: str) -> str:
    # Stable key from the event identity: retries produce the same key.
    material = f"{bucket}/{key}/{etag}"
    return hashlib.sha256(material.encode()).hexdigest()[:24]


def Handler(event: dict, context) -> dict:
    # Parse, transform, write — with duplicate detection.
    try:
        record = event["Records"][0]["s3"]
        bucket = record["bucket"]["name"]
        key = record["object"]["key"]
        etag = record["object"].get("eTag", "")
    except (KeyError, IndexError) as error:
        return {"status": "dlq", "reason": f"malformed event: {error}"}

    idemKey = IdempotencyKey(bucket, key, etag)
    if (context.seen(idemKey)):
        return {"status": "duplicate_ignored", "idempotency_key": idemKey}

    try:
        content = context.read_object(bucket, key)
        transformed = Transform(content)
        context.write_output(f"processed/{key}", transformed, idemKey=idemKey)
    except ValueError as error:
        # Poison payload: quarantine with the event for diagnosis.
        context.send_to_dlq({"bucket": bucket, "key": key, "error": str(error)})
        return {"status": "dlq", "reason": str(error)}

    return {"status": "ok", "idempotency_key": idemKey, "bytes": len(transformed)}


def Transform(content: bytes) -> bytes:
    # Pure transformation: same input, same output, no side effects.
    return content.strip().upper()


def CostModel(invocationsPerMonth: int, avgDurationMs: float, memoryMb: int,
              pricePerGbSecond: float = 0.0000166667, pricePerInvocation: float = 0.0000002) -> dict:
    # Monthly cost versus the per-invocation floor.
    gbSeconds = (memoryMb / 1024) * (avgDurationMs / 1000) * invocationsPerMonth
    return {
        "compute_usd": round(gbSeconds * pricePerGbSecond, 2),
        "request_usd": round(invocationsPerMonth * pricePerInvocation, 2),
        "monthly_usd": round(gbSeconds * pricePerGbSecond + invocationsPerMonth * pricePerInvocation, 2),
    }
```
