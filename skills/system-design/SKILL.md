---
name: system-design
description: >
  Use when designing or reviewing a backend system or architecture and the
  answer needs a decision, not a lecture: "design X", "how would you build
  X", scaling a bottleneck, choosing between Postgres/Redis/Kafka/SQS/etc.,
  capacity or QPS/storage estimates, cache or sharding strategy, consistency
  vs availability trade-offs, failure modes and retries, or writing an ADR.
  Gives a requirements-first workflow, a failure checklist and an ADR format.
---

# System Design

Decide with numbers and trade-offs. Start from the simplest thing that works
on the stack already in use (usually Postgres + a cache), find the real
bottleneck, and only then add parts. Stack defaults: see the user's `your global agent instructions file`.

## Hard rules

1. **One question at a time.** If requirements are missing, ask 3 to 6
   numbered questions covering: users and peak load, read:write ratio,
   consistency need, latency SLO, data size and retention, team size.
   Accept shorthand answers. Skip questions the prompt already answers.
2. **2 or 3 options, one recommendation.** Every real decision gets a
   trade-off table and a pick with the reason. Include "do nothing yet".
3. **Every number is tagged** `sourced` (with where) or `assumed`. Give
   ranges and the conditions that move them, never a bare "X is fast".
4. **No code before the design is agreed**, unless the user asked for code.
5. **Simplest first.** Name the first bottleneck and what breaks first;
   do not pre-build for 100x.

## Workflow

1. **Requirements**: 3 functional, 3 to 5 quantified non-functional.
2. **Capacity worksheet** (only if numbers change the design):
   DAU x actions/day / 86,400 = avg QPS; peak = 2 to 3x avg;
   storage/yr = items x bytes x replication x index overhead x 365;
   bandwidth in/out; cache working set; connection count.
   Then a table: resource | demand | conservative per-node ceiling | headroom.
3. **Entities, API, data flow.** Short.
4. **Baseline design** with an ASCII diagram.
5. **Deep dive** on the 2 or 3 riskiest parts the requirements expose.
6. **Failure review** with the checklist below, then the ADR.

## Failure-mode checklist

- Dependency slow or down: timeouts, retry with jitter and a cap, circuit
  breaker, bulkhead. Retries multiply load: check for retry storms.
- Overload: bounded queues, back-pressure, load shedding, rate limits.
- Duplicates and ordering: idempotency keys; transactional outbox for
  Postgres to Kafka; consumers assume at-least-once.
- Partial failure across services: saga or compensation; poison messages,
  DLQ, consumer lag alerts.
- Hot keys and hot partitions; thundering herd on cache expiry;
  Postgres connection exhaustion (use a pooler such as PgBouncer).
- Data: backups with a tested restore, replication lag, failover time,
  backward-compatible migrations.
- Observability: SLIs and an SLO with an alert on the SLO, not on CPU.
- Deploy safety: canary, rollback path.
- What breaks first at 10x, and the trigger to revisit.

## ADR format (end of any real decision)

Title, date, status | Context (requirements + scale, tagged numbers) |
Options (2 to 3, pros, cons, rough cost, incl. do-nothing) | Decision and
one-line reason | Consequences (easier, harder, revisit when X) |
Reversibility (cheap or costly to undo) | Unverified assumptions.

## Reference files (load only what the task needs)

| Need | File |
|---|---|
| CAP, consistent hashing, bloom filter, idempotency, rate limiting, security, **reference numbers** | `THEORY.md` |
| Caching, CDN, sharding, replicas, load balancing | `SCALING.md` |
| Microservices, Kafka, event sourcing, CQRS, SAGA | `PATTERNS.md` |
| Classic "design Twitter/Uber/..." walkthroughs | `INTERVIEW.md` |

Numbers in `THEORY.md` are order-of-magnitude. For a real decision, say they
need a benchmark on the user's own hardware and schema.

## Sources (ideas paraphrased; only the first allows adaptation)

system-design-primer (CC BY 4.0, Donne Martin); Azure Cloud Design Patterns;
AWS Well-Architected (reversible decisions, ADRs); Google SRE book
(overload, cascading failures); Redis and Confluent published benchmarks.
