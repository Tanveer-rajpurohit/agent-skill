# Interface Design

When designing a major new seam or comparing alternative interfaces for a chosen deepening candidate, use this parallel exploration pattern (based on Ousterhout's "Design It Twice").

Uses the vocabulary in [LANGUAGE.md](./LANGUAGE.md): **module**, **interface**, **seam**, **adapter**, **leverage**.

## Process

### 1. Frame the problem space

Before spawning sub-agents, write a user-facing explanation of the problem space for the chosen candidate:

- The constraints any new interface would need to satisfy
- The dependencies it would rely on
- A rough illustrative sketch to ground the constraints (not a final proposal)

Show this to the user, then immediately proceed to Step 2.

### 2. Spawn sub-agents

Spawn 3+ sub-agents in parallel using the Agent tool. Each must produce a **radically different** interface for the deepened module.

Give each agent a different design constraint:

- Agent 1: "Minimize the interface: aim for 1 to 3 entry points max. Maximize leverage per entry point."
- Agent 2: "Maximize flexibility: support diverse callers and clean extension."
- Agent 3: "Optimize for the most common caller: make the default path ergonomic."

Each variant outputs:

1. Interface (types, methods, params, invariants, ordering, error modes)
2. Usage example showing how callers use it
3. What the implementation hides behind the seam
4. Dependency strategy and adapters
5. Trade-offs (where leverage is high, where it stays thin)

### 3. Present and compare

Present designs sequentially so the user can absorb each one, then compare them in prose. Contrast by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**.

After comparing, give your own recommendation: which design you think is strongest and why.
