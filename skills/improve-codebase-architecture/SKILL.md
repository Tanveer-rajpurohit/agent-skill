---
name: improve-codebase-architecture
description: >
  Modern codebase architecture review and refactoring workflow: uses git churn
  hotspots, dependency/boundary audits, the Deletion Test, and Ousterhout deep
  module principles to turn shallow, fragile, or tightly coupled code into
  testable, maintainable modules. Use when refactoring, decoupling modules, or
  improving repo architecture.
---

# Improve Codebase Architecture

Identify structural friction in live codebases, find high-leverage consolidation
and deepening opportunities, and execute clean refactors verified against
existing tests. Do not depend on or generate `CONTEXT.md` or `docs/adr/` churn.

## Core Vocabulary
Use the exact terms defined in [LANGUAGE.md](./LANGUAGE.md): **module**,
**interface**, **implementation**, **depth**, **seam**, **adapter**,
**leverage**, and **locality**.

## 1. Hotspot & Friction Scan (Target Where Code Changes)
Do not audit frozen legacy files blindly. Rank high-ROI targets first:
1. **Git churn hotspots**: Run `git log --since="90 days" --name-only --pretty=format:` to see which directories and large files actually change together frequently.
2. **Design rules & boundaries** (if present): Read repo `DESIGN.md`, `package.json` / `go.mod`, and entrypoint routers before proposing moves.
3. **Audit these concrete structural smells**:
   - **Shallow wrappers & pass-throughs**: Apply the **Deletion Test** from [LANGUAGE.md](./LANGUAGE.md). If deleting a wrapper pushes zero real complexity to callers, inline or delete it; if 4+ callers duplicate the same plumbing, pull that work behind one deeper module.
   - **God files & layer leaks**: Handlers or Server Actions mixing HTTP parsing, authorization, raw SQL queries, and third-party API calls in one 500-line file.
   - **Client/server & cyclic coupling (Next.js / Go)**: Circular package imports in Go, client components pulling heavy server/ORM types across the RSC boundary, or shared utilities imported both ways.
   - **Duplicated logic across variants**: Multiple handlers, cards, or validators copying the same control flow instead of sharing one parameterized helper or data table.
   - **Unbound interfaces (YAGNI)**: Single-implementation interfaces or factories with one product (`Ponytail` rule). Collapse them unless two real adapters exist.

## 2. Rank Candidates & Blast Radius
Present 2 to 5 prioritized refactoring candidates in structured form:
- **Priority**: `High ROI` (active churn + clear simplification), `Targeted`, or `Defer`
- **Files & Hotspot Evidence**: Exact paths (`path/to/file.ts:42`) + churn/coupling observation
- **Friction**: Why the current seam hurts testability, clarity, or change locality
- **Proposed Deep Module / Seam**: Small interface + what complexity moves inside
- **Blast Radius**: All callers and tests touched

Stop after presenting candidates and confirm which one to design or execute
first (unless the user already pointed at a specific target).

## 3. Design & Refactor Execution
- **Major new seam (2+ adapters or cross-cutting core)**: Run "Design It Twice" via [INTERFACE-DESIGN.md](./INTERFACE-DESIGN.md) to compare 2 to 3 interface shapes on **depth**, **locality**, and **caller ergonomy** before editing.
- **Localized consolidation / cleanup**: Skip multi-agent ceremonies; verify existing callers cleanly and plan edits directly.
- **Safe execution loop**:
  1. Ensure existing tests cover current behavior (or add a quick characterization test first via `testing`).
  2. Refactor incrementally in one reviewable slice; update every downstream caller cleanly and delete dead code rather than commenting it out.
  3. Run full `verification-loop` (`tsc`/`go vet`, lint, unit/integration tests, diff review) before reporting completion.

## Supporting References (Load on Demand)
- [LANGUAGE.md](./LANGUAGE.md): Precise definitions (`module`, `interface`, `depth`, `seam`, `adapter`) and the Deletion Test.
- [INTERFACE-DESIGN.md](./INTERFACE-DESIGN.md): "Design It Twice" workflow for comparing alternative interfaces on major seams.
