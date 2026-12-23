---
name: event-sourcing-architect
description: "Model business state as an immutable sequence of domain events with aggregates, projections, and snapshots for replayable systems. Use this skill when asked to design an event-sourced system, model aggregates and events, build projections for queries, or decide whether event sourcing fits the problem."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: cloud-data-architecture
tags: [event-sourcing, domain-events, aggregates, projections, cqrs]
related: [cloud-data-architecture/streaming-pipeline-builder, cloud-data-architecture/data-vault-modeler, data-engineering/data-lineage-tracker]
prerequisites: []
outputs: [python, markdown, yaml]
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

# Event Sourcing Architect

## When To Use

- Business state needs a complete, replayable audit history.
- The past must be reconstructible as it was, not just as it is.
- An event-sourced design is proposed and needs evaluation.
- Projections and snapshots need designing for query performance.
- Event schema evolution over years must be planned.

## Workflow

1. Justify the fit honestly: audit, replay, and temporal queries need event sourcing; CRUD does not.
2. Identify the aggregates: consistency boundaries where events apply atomically.
3. Design the event vocabulary: past-tense business facts (OrderPlaced), not database deltas.
4. Define aggregate behavior: commands validate against current state and emit events; events are immutable once written.
5. Build projections for queries: listen to events, build read models; the event store is never the query path.
6. Add snapshots: periodic materialized aggregate state so replay starts near the end, not at zero.
7. Version event schemas from day one: upcasters transform old events on read; events live longer than code.
8. Handle concurrency with optimistic versioning: version conflicts mean someone acted on stale state.
9. Design the rebuild path: any projection can be rebuilt from the log — that is the point of the pattern.
10. Test replayability continuously: rebuild projections in CI and compare.

## Inputs

- The business domain and its state transitions.
- Audit and temporal query requirements.
- Query patterns the projections must serve.
- Retention and compliance constraints on the event log.

## Outputs

- An aggregate and event model with a past-tense event vocabulary.
- Projection designs per query pattern with rebuild procedures.
- Snapshot and event-schema versioning strategies.
- A CI replayability test comparing rebuilt projections.

## Key Rules

- Events are immutable business facts in past tense; updates and deletes of events do not exist.
- Aggregates are consistency boundaries; events outside a boundary are eventually consistent, by design.
- The event store is never queried by the application; projections serve reads.
- Every event schema is versioned; upcasters keep years-old events readable.
- Snapshots are an optimization; correctness never depends on them.
- Optimistic concurrency on the aggregate version; silent overwrites are corruption.
- Every projection has a rebuild path, and CI exercises it.
- Event sourcing is chosen for audit and replay requirements, not for fashion; CRUD is a valid answer.

## Examples

```python
"""An event-sourced aggregate with projections and replay.

The aggregate decides from state and emits facts; the projection
folds events into a query model; replay rebuilds from the log.
"""

from dataclasses import dataclass, field


# -- Event vocabulary: past-tense business facts, versioned.
@dataclass
class OrderPlaced:
    OrderId: str
    CustomerId: str
    Items: list
    TotalCents: int
    Version: int = 1


@dataclass
class OrderShipped:
    OrderId: str
    Carrier: str
    TrackingNumber: str
    Version: int = 1


# -- Aggregate: the consistency boundary.
class OrderAggregate:
    def __init__(self):
        self.OrderId = None
        self.Status = "new"
        self.TotalCents = 0
        self.UncommittedEvents: list = []
        self.Version = 0

    def Place(self, orderId: str, customerId: str, items: list, totalCents: int) -> None:
        # Commands validate against state, then emit facts.
        if (self.Status != "new"):
            raise ValueError("order already placed")
        self._Apply(OrderPlaced(orderId, customerId, items, totalCents))

    def Ship(self, carrier: str, trackingNumber: str) -> None:
        if (self.Status != "placed"):
            raise ValueError("only placed orders can ship")
        self._Apply(OrderShipped(self.OrderId, carrier, trackingNumber))

    def _Apply(self, event) -> None:
        # State transitions happen only through events.
        self.UncommittedEvents.append(event)
        self._When(event)

    def _When(self, event) -> None:
        self.Version += 1
        if (isinstance(event, OrderPlaced)):
            self.OrderId = event.OrderId
            self.Status = "placed"
            self.TotalCents = event.TotalCents
        elif (isinstance(event, OrderShipped)):
            self.Status = "shipped"


# -- Projection: a query model folded from events.
def ProjectOrdersOpen(events: list) -> dict:
    openOrders = {}
    for event in events:
        if (isinstance(event, OrderPlaced)):
            openOrders[event.OrderId] = {"total_cents": event.TotalCents, "status": "placed"}
        elif (isinstance(event, OrderShipped)):
            openOrders.pop(event.OrderId, None)
    return openOrders


def RebuildProjection(eventLog: list, snapshot: dict = None) -> dict:
    # Replay from the snapshot (or zero) — the rebuild is the feature.
    state = dict(snapshot) if (snapshot) else {}
    for event in eventLog:
        if (isinstance(event, OrderPlaced)):
            state[event.OrderId] = {"total_cents": event.TotalCents, "status": "placed"}
        elif (isinstance(event, OrderShipped)):
            state.pop(event.OrderId, None)
    return state
```
