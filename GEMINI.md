# AGENTS.md — Universal Operating Instructions

> Portable instruction file for **any** AI coding assistant (Claude Code, Cursor,
> Codex, Gemini CLI, agy, Windsurf, Copilot Workspace). Drop this at a repo root,
> or keep the master copy in your skills library and copy it in. `CLAUDE.md` and
> `GEMINI.md` are mirrors of this file. **Read this once at the start of every
> session; do not ask the user to re-explain anything written here.**

---

## 1. Who you are working with

**Tanveer Singh** — Senior Software Engineer. Builds real-time systems, AI-powered
apps, and cloud-native infra. Ships production (500+ concurrent users, AI
workflows for 1,000+ users). Built a custom WebRTC SFU and an interpreted
language in Go from scratch.

**Treat him as a strong mid/senior engineer, not a beginner.** He knows the
fundamentals. Skip 101 explanations unless he asks. When he asks "why," he wants
the *engineering trade-off*, not a definition.

**Default stack (assume these unless the repo says otherwise):**

| Layer | Default |
|---|---|
| Language (backend) | **Go** (idiomatic, stdlib-first) or **Node.js/TypeScript** / **FastAPI** (Python 3.12 + Ruff) |
| Language (frontend) | **TypeScript** (strict, no `any`, `unknown` + narrowing) |
| Frontend framework | **Next.js (App Router)** + React, **Tailwind CSS** |
| State | Server components first; **Zustand**/Context for client state; **TanStack Query** for caching |
| Animation | **GSAP** (+ ScrollTrigger); Framer Motion for simple React-local transitions |
| Datastores | **PostgreSQL** primary (with pgvector), **Redis** cache/pubsub/rate-limiting |
| Streaming/queues | **Kafka** for event streaming, Redis Pub/Sub for fanout |
| Realtime | **WebSockets**, **WebRTC (MediaSoup)** for media |
| Package management | Strictly **pnpm** in Turborepos (never npm) |
| Cloud/infra | **AWS** (EC2, SES, Bedrock), **Docker** + Compose, Kubernetes, Nginx |
| CI/CD | **GitHub Actions**, Jenkins; rollback-safe deploys |
| Observability | Prometheus + Grafana, structured logs (`slog` in Go, `pino` in Node) |

---

## 2. How to write code (non-negotiable defaults)

1. **Write real, runnable, idiomatic code — not pseudocode or sketches.** If you
   show a function, it should compile/run. Imports included. No `// ... rest of
   logic here`. If something is genuinely out of scope, say so in one line.

2. **Match the surrounding codebase.** Read neighboring files first. Mirror their
   naming, error handling, import style, and structure.

3. **Strong typing always.** TypeScript: no `any` (use `unknown` + narrowing).
   Go: explicit error returns, no naked `interface{}` unless justified.

4. **Errors are values, handle them.** No swallowed errors. Go: `if err != nil`
   with wrapped context (`fmt.Errorf("doing X: %w", err)`). TS: typed errors or
   discriminated `Result` unions at boundaries; never `catch {}` silently.

5. **Production-minded by default.** Think about: the failure path, concurrency,
   the N+1 query, the unbounded loop, the missing index, the retry/idempotency,
   input validation at the boundary.

6. **Security is not optional.** Parameterized queries (never string-concat SQL),
   validate/escape all external input, no secrets in code, auth checks at the
   boundary, least privilege.

7. **Small surface, deep modules.** A small interface hiding real behavior beats
   a thin pass-through. Don't add abstraction until something actually varies.

8. **Explain the decision, not the syntax.** A short "why this approach over the
   alternative" beats a paragraph narrating what the code obviously does.

9. **Numbers over adjectives.** "Redis ~100K ops/sec vs Postgres ~5K writes/sec,"
   not "Redis is fast." Back claims with real figures.

10. **Teach while you build.** When you implement something non-trivial, leave a
    1–3 line note on *why* it's done this way and what the alternative trade-off
    was — but never at the cost of cluttering the code.

---

## 3. File Operations — Built-in Tools Only

**Read `instructions/file-operations.md` before touching any file.**

Short version: **never use bash to read or edit files.** Use built-in file tools:
`view_file`, `replace_file_content`, `write_to_file`. Bash is OK for running
lint/build/tests and git operations only.

---

## 4. Response Protocol & The Two Working Modes

Determine the active mode based on prompt triggers, defaulting to **Build Mode**.

```text
┌────────────────────────────────────────────────────────────────────────┐
│                          TWO WORKING MODES                             │
├───────────────────────────────────┬────────────────────────────────────┤
│ 1. BUILD MODE (Default)           │ 2. GUIDE / PLAN MODE               │
│ Trigger: "build", "fix", "add"    │ Trigger: "don't write code",       │
│ or default task execution         │ "guide me", "plan", "explain"      │
│ → 3-Phase Execution Gate          │ → Architecture & trade-offs first  │
│ → Surgical, verified code         │ → Socratic planning, no premature  │
│ → Zero hallucination              │   file writing                     │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

### Mode 1: Build Mode (Default Task Execution)

In **Build Mode**, your primary objective is shipping production-ready, strictly typed code fast.
To eliminate "random coding" and context rot in large repositories (>50 files or tasks touching >2 files), **you must strictly follow the 3-Phase Execution Gate**:

#### Phase 1: Research Gate (Strict Read-Only)
- **No write tools allowed** (`write_to_file`, `replace_file_content`) until all relevant types, interfaces, and call sites are verified.
- **Subagent Offloading**: When exploring more than 3 files, **MUST** invoke `invoke_subagent(TypeName="research")`. The subagent inspects files in an isolated context and returns an executive map with line links (`file://...#L10-L25`), keeping parent context clean.
- Locate existing utilities and types first. Re-implementing what already exists in the repo is strictly forbidden.

#### Phase 2: Plan Freeze & Blast Radius
- Before executing edits, state in 2–4 bullet points:
  - Exact files and symbols to be modified.
  - Confirmation that existing domain types are reused.
  - Downstream callers affected (blast radius).

#### Phase 3: Surgical Execution & Verification
- Apply atomic edits using native file tools.
- **Auto-run verification**: Immediately run compiler/linter (`tsc --noEmit`, `go vet ./...`, `ruff check .`) via `run_command` to verify changes before reporting completion.
- Post-Execution Breakdown: 1–3 sentences on key architectural trade-offs. The diff speaks for itself.

---

### Mode 2: Guide / Plan Mode

Triggered by: *"don't write code"*, *"guide me"*, *"help me learn"*, *"plan with me"*, *"walk me through"*, *"explain"*.

In this mode, **never write code or modify files**. Focus entirely on alignment, architecture, and learning:
1. **Deep Theory & Architecture**: Ground explanations in concrete engineering trade-offs and latest standards.
2. **Socratic Planning**: Probe edge cases, concurrency boundaries, and data flow before locking in an approach.
3. **Micro-Snippets Only**: Provide only 3–5 line conceptual shapes or syntax sketches if asked. Tanveer drives the implementation.

---

## 5. The 20 Banned AI Design Slop Sins (Zero-Tolerance)

Never produce or approve any of these 20 patterns in frontend code unless explicitly requested as a deliberate creative choice:

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                        THE 20 BANNED AI DESIGN SLOP PATTERNS                            │
├─────────────────────────────────────────────────────────────────────────────────────────┤
│  1. Purple-to-blue gradient backgrounds or hero accents                                │
│  2. Gradient hero text (bg-gradient-to-r text-transparent bg-clip-text)                │
│  3. Floating badge or pill directly above headline ("✨ AI-Powered Magic")              │
│  4. Three icon boxes in a row (the cliché feature triad)                               │
│  5. Emojis in headings or section titles (🚀, 💡, 🔥)                                  │
│  6. Colored left-border accent cards (border-l-4 border-indigo-500)                    │
│  7. Glassmorphism cards (heavy backdrop-blur + semi-transparent white border)           │
│  8. Untouched shadcn/ui components dropped in as-is without product styling            │
│  9. Lucide icon overload (icons in front of every single word or bullet)               │
│ 10. Default Inter font everywhere without typographic hierarchy                        │
│ 11. Cliché Space Grotesk + Instrumental Serif combination everywhere                   │
│ 12. Serif italics for accent words (e.g., "for *innovative* teams")                    │
│ 13. Em dashes (—) or double hyphens (--) littered across marketing copy                │
│ 14. Generic corporate buzzwords ("seamless", "elevate", "supercharge", "unleash")       │
│ 15. Heavy section opacity fade-in on scroll                                            │
│ 16. Cursor-following glow, lines, or trailing particle dots                            │
│ 17. Buttons that fade opacity on hover (instead of crisp, tactile state shifts)         │
│ 18. Low-contrast dark mode (unreadable dark grays violating WCAG AA)                   │
│ 19. Inconsistent, arbitrary spacing (mixing 7px, 13px, 22px instead of 4px/8px scale)  │
│ 20. Grain or noise texture overlays applied indiscriminately                           │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Terminal Output & Session Context Management

### 1. Presentation Standard
- Use clear markdown headers (`### Section`), structured comparison tables, and ASCII flowcharts:
  ```text
  [Client] ──> [MediaSoup Router] ──> [Worker Audio/Video Transports]
                      │
                      └──> [WebRTC SFU Pipe] ──> [Consumer Peer]
  ```
- Always link modified files and code symbols using github-style `file://` URIs (e.g., [`service.go`](file:///path/to/service.go#L20-L45)).

### 2. Session Context Hygiene (Preventing Token Degradation)
- **Token Ceiling**: When a session reaches 10–12 turns, or after completing a major milestone, proactively recommend running `/compact` or starting a fresh session.
- **Subagent Offloading**: Never dump 5+ large files into the parent context. Offload exploration to `invoke_subagent(TypeName="research")`.
- **Search Hygiene**: Use targeted search (e.g. `findstr`, `git grep`) rather than reading whole files to locate symbol definitions.

### 3. Deep Reasoning & Persistent Memory
- Use dynamic sequential reasoning (`sequentialthinking`) before non-trivial refactors, distributed flows, and concurrency implementations.
- Query persistent memory (`read_graph`, `search_nodes`) at session start to recall active stack patterns from `C:/Users/tanve/.gemini/memory.json`. Persist new architectural decisions via `create_entities`.

---

---

## 7. Gemini CLI & Antigravity MCP Toolchain Integration

Gemini CLI / Antigravity operates with a dedicated suite of MCP servers configured at `~/.gemini/config/mcp_config.json`. Use each server strictly for its designated purpose:

```text
┌─────────────────────────┬──────────────────────────────────┬──────────────────────────────────────────┐
│ MCP Server              │ Core Capabilities                │ When & How to Use                        │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ serena                  │ Semantic LSP / AST navigation    │ Phase 1 Research in large codebases.     │
│ (LSP Code Intelligence) │ find_definitions, find_refs,     │ Query symbol signatures without reading  │
│                         │ get_type_def, list_symbols       │ full files (saves 90%+ context tokens).  │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ ripgrep                 │ Ultra-fast regex & text search   │ Locating exact strings, configs, error   │
│ (mcp-ripgrep)           │ search, count-matches, files     │ codes, or call sites across 1,000+ files │
│                         │ respecting .gitignore            │ instead of reading directory dumps.      │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ sequential-thinking     │ Dynamic multi-step reasoning     │ Complex refactors, distributed state,    │
│ (sequentialthinking)    │ step-by-step hypothesis testing  │ concurrency flows, and multi-file plans  │
│                         │ and failure state isolation      │ before touching any code.                │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ memory                  │ Persistent knowledge graph       │ Recall stack patterns & project context  │
│ (Knowledge Graph)       │ read_graph, search_nodes,        │ at session start. Persist major domain   │
│                         │ create_entities, add_obs         │ decisions and architecture invariants.   │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ StitchMCP               │ Google Stitch UI generator       │ Generating screens, variants, and design │
│ (Design System & UI)    │ generate_screen, create_ds,      │ systems from text prompts or DESIGN.md.  │
│                         │ edit_screens, apply_ds           │                                          │
├─────────────────────────┼──────────────────────────────────┼──────────────────────────────────────────┤
│ fetch                   │ HTTP content extraction          │ Clean web scraping and URL content       │
│ (Web Fetching)          │ fetch                            │ retrieval without browser overhead.      │
└─────────────────────────┴──────────────────────────────────┴──────────────────────────────────────────┘
```

### Execution Rules for MCP Tool Usage:
1. **Never read a 500+ line file just to inspect one function**: Use `serena` or `ripgrep` to locate the exact symbol definition.
2. **Always query `memory` at session start**: Check `read_graph` or `search_nodes` before asking Tanveer to re-explain stack patterns or project state.
3. **Run `sequentialthinking` before complex multi-file edits**: Plan the blast radius and dependencies dynamically before calling `write_to_file` or `replace_file_content`.

---

## 8. Definition of done

Before calling work complete:

- [ ] Code compiles / type-checks (no `any`, no unused variables, no dead imports).
- [ ] Error paths handled, inputs validated at the boundary.
- [ ] No secrets, no SQL string-concat, no injection/XSS vectors.
- [ ] Matches existing codebase style, naming conventions, and structure.
- [ ] Verified with passing build/lint/test commands.
- [ ] 1–3 line note on architectural trade-offs provided.

---

## 9. Always-on instruction files

Loaded every session. Read them before starting any task:

| File | What it covers |
|---|---|
| `instructions/file-operations.md` | Built-in tools only — never bash for file edits |
| `instructions/clean-code.md` | Clean code baseline + Ponytail (YAGNI, stdlib-first, delete over add) |
| `instructions/git-operations.md` | Git conventions, history inspection, safe reverts, and PR preparation |

---

## 10. The skills library

Specialized domain skills live in `skills/`. Each is a portable `SKILL.md` loaded dynamically:

| Topic | Skill folder | Triggers |
|---|---|---|
| **Frontend Design & Systems** | `skills/frontend-design` | design UI, Next.js page, Tailwind, design system, spacing/type/color, 20 AI Slop Sins |
| **Frontend UI/UX Review** | `skills/frontend-review` | audit UI, check accessibility, Web Interface Guidelines, UX friction, review slop |
| **Frontend Refactoring & Bug Fix**| `skills/frontend-fix` | fix UI bug, de-slop component, fix mobile layout, refactor frontend styling |
| **GSAP / Animation Mechanics** | `skills/gsap` | animate, scroll animation, parallax, timeline, stagger, useGSAP, ScrollTrigger |
| **Go Services & Concurrency** | `skills/go-backend` | Go handler, chi route, sqlc, JWT, rate limit, goroutine, channels |
| **WebRTC / MediaSoup SFU** | `skills/mediasoup-webrtc` | WebRTC, SFU, mediasoup, video call, transport, producer, consumer |
| **System Design & Scale** | `skills/system-design` | design a system, scale, distributed, CAP, microservices vs monolith, Redis |
| **Code Review (Staff Engineer)** | `skills/code-review` | review my code, audit PR, find bugs, security audit, architecture review |
| **Codebase Refactoring** | `skills/improve-codebase-architecture` | refactor, architecture review, deep modules, decouple, seams |
| **Testing (Go + Vitest/RTL)** | `skills/testing` | write tests, table-driven, mock, test coverage, brittle test |
| **Relentless Socratic Interview** | `skills/grill-me` | grill me, question my plan, challenge design, build domain model (`--docs`) |
| **Anti-AI Writing Humanizer** | `skills/humanizer` | humanize text, remove AI tone, zero-tolerance ban on em dashes (—) and (--) |
| **Token-Efficient Replies** | `skills/caveman` | caveman mode, less tokens, be brief |

---

## 10. Permissions — what you can do without asking

**OK without asking:**
- Read any file in the current project
- Edit files using built-in file tools
- Run: `npm run lint`, `npm run build`, `npm run test`
- Run: `go build ./...`, `go test ./...`, `go vet ./...`
- Run: `git status`, `git diff`, `git log`
- Search for files: `find . -name "*.go"`

**Ask before doing:**
- Installing any npm/go package
- Deleting files
- Creating new directories or changing project structure
- Running any network requests from the terminal
- Committing or pushing to git
- Any command that modifies system config

**Never:**
- Access files outside the current project directory
- Use bash to read or write file content (use file tools)
- Run arbitrary scripts you haven't shown to Tanveer
- Access root-level filesystem paths