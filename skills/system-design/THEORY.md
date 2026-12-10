# Core theory and reference numbers

Loaded on demand from SKILL.md. Numbers are ranges with conditions; label any
number you use as sourced or assumed.

## Core Theory

### CAP Theorem

```
C = Consistency   (all nodes same data)
A = Availability  (always responds)
P = Partition Tolerance (survives network split)

Must have P → choose CP or AP

CP: Returns error rather than stale data
    → PostgreSQL, HBase, ZooKeeper
    → Use for: banking, inventory

AP: Returns stale data rather than error
    → Cassandra, DynamoDB, CouchDB
    → Use for: shopping cart, social feed, DNS
```

### Back-of-Envelope Template

```
Key conversions (memorize these):
  1 day  ≈ 100K seconds
  1 month ≈ 2.5M seconds

Single node, order of magnitude (ranges, not limits; verify with your own
benchmark. Variables: fsync policy, batch size, indexes, storage class, payload):
  PostgreSQL: ~5K TPS on EBS-backed RDS to ~25K+ TPS on local NVMe (pgbench,
              mixed OLTP); batched COPY/multi-row insert is a multiple of that
  Redis:      ~70K-190K ops/sec unpipelined small values (redis.io benchmarks);
              >1M/sec pipelined. Network or client usually limits first
  Kafka:      hundreds of MB/s per 3-broker NVMe cluster (Confluent ~600 MB/s,
              1KB msgs, acks=all, RF=3); LinkedIn's 2M msgs/s was 2014 SATA
  1 day = 86,400 s (100K is a 16% overestimate; say so)
  Latency: RAM ~100ns, NVMe read ~16-100us, same-AZ RTT ~0.5-2ms,
           cross-region 50-150ms, spinning-disk seek ~10ms

Data sizes:
  Tweet = 280B  |  Image = 200KB  |  1min video = 10MB
  UUID = 16B    |  Timestamp = 8B  |  Text (avg) = 100B

Formula:
  QPS  = events_per_day / 100,000
  Storage/year = items_per_day × bytes_per_item × 365
  Servers = peak_QPS / QPS_per_server (use 3x for peak)
```

**Example — Twitter:**
```
DAU: 300M, tweets/day: 600M, reads/day: 60B

Write QPS: 600M / 100K = 6,000/sec  → 2 DB shards
Read QPS:  60B / 100K  = 600K/sec   → 6 Redis nodes
Storage:   600M × 300B = 180GB/day  → 66TB/year
```

### Consistent Hashing

```
Problem: hash(key) % N_servers → server added/removed remaps 67% keys
Solution: Ring (hash space 0→2^32) → only 10-33% keys move

Key insight: Each server gets 150 virtual nodes on ring
→ Even distribution (~33% per server)
→ Used by: Cassandra (256 vnodes), Redis Cluster, DynamoDB

                  0
                  |
           S3(pos 9000)
          /              \
S1(pos 1000)--------S2(pos 5000)

hash("user123") = 2000 → next clockwise = S2
S2 dies → user123 moves to S3 only (other keys unaffected)
```

### Bloom Filter

```
Probabilistic set membership: fast, tiny memory
  Says NO  → DEFINITELY not in set ✅
  Says YES → MIGHT be in set (false positive ~1%)
  Cannot delete items (use Counting BF for deletion)

Memory: 1.2MB represents 1M items at 1% FP rate (vs 20MB HashSet)

Sizing formula:
  m (bits) = -(n × ln(p)) / (ln 2)²
  k (hashes) = (m/n) × ln(2)

Real usage:
  Chrome         → malicious URL check (local, private)
  Cassandra      → SSTable existence (avoids disk reads)
  Medium         → skip already-read articles
  CDN            → cache existence check
```

### Idempotency

```
Problem: Network timeout on payment → user retries → double charged

Fix: Client sends unique requestId with every mutation

Server logic:
  1. Check: redis.get("payment:" + requestId)
  2. If exists → return cached result (no duplicate)
  3. Else → process → store result → return

Where to apply: payments, order creation, any API mutation
Not needed for: reads (already safe to retry)
```

### Rate Limiting Algorithms

```
Token Bucket (most common):
  - Bucket holds N tokens, refills at R tokens/sec
  - Each request consumes 1 token
  - Allows bursts up to bucket capacity
  - Used by: AWS, Stripe

Sliding Window Counter (most accurate, production choice):
  estimatedCount = prevWindowCount × (1 - windowProgress) + currentCount
  - No boundary burst problem
  - Memory efficient (2 counters per user)

Leaky Bucket:
  - Requests queue, process at fixed rate
  - Smooths traffic but adds latency

Use Redis for distributed rate limiting across multiple servers:
  INCRBY rate_limit:{userId}:{window} 1
  EXPIRE rate_limit:{userId}:{window} {windowSeconds}
```

### Key Security Patterns

```
SQL Injection:
  ❌ db.query(`SELECT * FROM users WHERE id = ${userId}`)
  ✅ db.query('SELECT * FROM users WHERE id = ?', [userId])
  Rule: ALWAYS parameterized queries or ORM

XSS:
  ❌ element.innerHTML = userInput
  ✅ element.textContent = userInput  (or React JSX {})
  Add: Content-Security-Policy header, HTTPOnly cookies
  Sanitize: DOMPurify when HTML input is required
```

---

## Response Format Rules

**For concept questions:**
1. One-line definition
2. The problem it solves
3. How it works (ASCII diagram)
4. Real company example with numbers
5. Trade-offs (always include)

**For "design X" questions:**
1. Clarify scope: functional req, non-functional req, scale
2. Back-of-envelope (QPS, storage, bandwidth)
3. High-level diagram
4. Database choice + schema
5. API design
6. Deep dive: hardest component
7. Scaling bottlenecks + solutions

**Always use numbers:**
```
Bad:  "Redis is fast"
Good: "Redis ~100K ops/sec unpipelined vs Postgres ~5-25K TPS (storage-dependent)"
```

**Always show trade-offs:**
```
Sharding pros: handles 100x more data
Sharding cons: cross-shard queries need application-level joins
```
