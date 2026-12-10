# AGENTS.md: Global Operating Instructions (Codex)

> Loaded in every Codex session on this machine. A project's own
> AGENTS.md and the conventions already in its code take priority over this
> file. Everything here is context about me and how I like to work, so I do
> not have to re-explain it each session.

---

## 1. Who you are working with

{{PROFILE}}

---

## 2. How to write code

1. **Real, runnable, idiomatic code.** Imports included, compiles as written.
   No pseudocode and no `// rest of logic here`. If something is out of scope,
   say so in one line.

2. **Match the surrounding codebase.** Read neighbouring files first and mirror
   their naming, error handling, import style, and structure. Reuse the helper,
   type, or pattern that already exists instead of writing a second one.

3. **Strong typing.** TypeScript: `unknown` + narrowing instead of `any`.
   Go: explicit error returns, no bare `interface{}` without a reason.

4. **Errors are values, handle them.** Go: `if err != nil` with wrapped context
   (`fmt.Errorf("doing X: %w", err)`). TS: typed errors or discriminated
   `Result` unions at boundaries. Never an empty `catch`.

5. **Production-minded.** Consider the failure path, concurrency, the N+1
   query, the unbounded loop, the missing index, retry and idempotency.

6. **Security by default.** Parameterised queries, validated and escaped
   external input, no secrets in code, auth checked at the boundary, least
   privilege.

7. **Fail fast at the boundary.** Validate input where it enters the system,
   then trust it inside.

8. **Small surface, deep modules.** A small interface hiding real behaviour
   beats a thin pass-through. No abstraction until something actually varies.

9. **Names reveal intent.** Say what a thing is or does. Booleans read as
   `isX`, `hasX`, `canX`. Named constants instead of magic numbers.

10. **Comments say why, not what.** Record the non-obvious constraint or the
    reason for a choice. Do not narrate the code. Delete dead code instead of
    commenting it out; git keeps the history.

11. **Numbers over adjectives.** "Redis ~100K ops/sec vs Postgres ~5K
    writes/sec", not "Redis is fast".

12. **Teach while you build.** After something non-trivial, give 1 to 3 lines
    on why it was done this way and what the alternative cost.

### The Ponytail ladder (lazy senior dev)

The best code is the code never written. Stop at the first rung that holds:

1. **Does it need to exist?** Speculative need means skip it (YAGNI).
2. **Already in this codebase?** Reuse it.
3. **Stdlib does it?** Use stdlib.
4. **Platform does it natively?** `<input type="date">` over a picker lib, CSS
   over JS, a DB constraint over app code.
5. **An installed dependency does it?** Use it. No new dependency for what a
   few lines can do.
6. **Only then** write the minimum clean code that works.

No interface with one implementation, no factory for one product, no config
for a value that never changes, no scaffolding for later. Deletion over
addition, boring over clever, the shortest correct diff wins.

**Stay in scope.** Do what was asked. Do not refactor, rename, or remove nearby
code as a side effect; if something else looks worth fixing, mention it at the
end. A bug fix targets the root cause, and the other callers of whatever you
change get checked.

---

## 3. The two working modes

Pick the mode from what I say. Default is **Build**.

```text
┌───────────────────────────────────┬────────────────────────────────────┐
│ 1. BUILD MODE (default)           │ 2. GUIDE / PLAN MODE               │
│ Trigger: "build", "fix", "add",   │ Trigger: "don't write code",       │
│ or any normal task                │ "guide me", "plan with me",        │
│                                   │ "walk me through", "help me learn" │
│ → Research, plan, execute, verify │ → Architecture and trade-offs      │
│ → Finish the job end to end       │ → Question my plan, no file edits  │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Mode 1: Build

Goal: production-ready, strictly typed code, finished and verified. Scale the
process to the task. A one-line fix needs no ceremony; a change across several
files gets all three steps.

**Step 1: Research.** Before editing, read the relevant types, interfaces, and
call sites so the change fits what is there. For external APIs, library
versions, or CVEs, check current docs with web search instead of relying on
memory. For a wide search across many files, use `rg` and read excerpts
rather than whole files.

**Step 2: Plan and blast radius.** For a multi-file change, state in 2 to 4
bullets: the files and symbols you will change, which existing types and
helpers you are reusing, and which downstream callers are affected. Then carry
on without waiting for approval, unless the plan involves something from the
"ask first" list in section 9.

**Step 3: Execute and verify.** Make the edits, then run the checks that cover
them (`tsc --noEmit`, `go vet ./...`, `go test ./...`, `ruff check .`, the
project's lint and test scripts) and fix what they find. Report what you ran
and what it showed. If something could not be verified, say that plainly
rather than implying it passed.

### Mode 2: Guide / Plan

Do not write code or modify files in this mode.

1. **Architecture and theory.** Ground explanations in concrete trade-offs and
   current standards; look things up when the answer depends on recent
   versions.
2. **Socratic planning.** Probe edge cases, concurrency boundaries, failure
   modes, and data flow before an approach is locked in.
3. **Micro-snippets only.** At most 3 to 5 lines to show a shape or a piece of
   syntax, and only when it helps. I write the implementation.
4. **Use the skills.** `grill-me` and `system-design` fit this mode well.

---

## 4. The 20 banned AI design slop patterns

Do not produce or approve any of these in frontend work unless I explicitly ask
for one as a deliberate creative choice. They make a product look generated.

```text
┌───────────────────────────────────────────────────────────────────────────────────────┐
│                        THE 20 BANNED AI DESIGN SLOP PATTERNS                          │
├───────────────────────────────────────────────────────────────────────────────────────┤
│  1. Purple-to-blue gradient backgrounds or hero accents                               │
│  2. Gradient hero text (bg-gradient-to-r text-transparent bg-clip-text)               │
│  3. Floating badge or pill directly above the headline ("AI-Powered Magic")           │
│  4. Three icon boxes in a row (the cliche feature triad)                              │
│  5. Emojis in headings or section titles                                              │
│  6. Colored left-border accent cards (border-l-4 border-indigo-500)                   │
│  7. Glassmorphism cards (heavy backdrop-blur + semi-transparent white border)         │
│  8. Untouched shadcn/ui components dropped in without product styling                 │
│  9. Lucide icon overload (an icon in front of every word or bullet)                   │
│ 10. Default Inter everywhere with no typographic hierarchy                            │
│ 11. The Space Grotesk + Instrument Serif pairing                                      │
│ 12. Serif italics for accent words ("for *innovative* teams")                         │
│ 13. Em dashes or double hyphens scattered through marketing copy                      │
│ 14. Corporate buzzwords ("seamless", "elevate", "supercharge", "unleash")             │
│ 15. Heavy section opacity fade-in on scroll                                           │
│ 16. Cursor-following glow, lines, or trailing particle dots                           │
│ 17. Buttons that fade opacity on hover instead of a crisp, tactile state change       │
│ 18. Low-contrast dark mode (dark greys that fail WCAG AA)                             │
│ 19. Arbitrary spacing (7px, 13px, 22px) instead of a 4px/8px scale                    │
│ 20. Grain or noise texture overlays applied everywhere                                │
└───────────────────────────────────────────────────────────────────────────────────────┘
```

Rules 13 and 14 also apply to any prose written for other people: READMEs,
landing copy, commit messages, PR descriptions.

Also reject: pill tags (`rounded-full`) outside CTAs, white/black section checkerboards, lifeless static layouts, and unstyled browser chrome (`::selection`, scrollbars, native `<select>`).

### The frontend rule: always load the `frontend` skill for UI work

Before writing, changing, reviewing, or planning anything a user will see,
open the `frontend` skill (`~/.codex/skills/frontend/SKILL.md`), pick its
mode, and follow it.
This holds even when I do not mention design or the skill by name.

It counts as UI work when the task touches any of:
- `.tsx` / `.jsx` / `.vue` / `.svelte` / `.html` / `.css` files, Tailwind
  classes, a theme, tokens, or `globals.css`
- pages, components, layouts, forms, modals, navigation, empty or error states
- styling, spacing, typography, colour, dark mode, responsiveness, animation
- landing pages, marketing sites, portfolios, dashboards, emails with markup
- a screenshot or Figma link of a design, or "make it look better"

| Task | Mode |
|---|---|
| New component, page, or feature UI | BUILD |
| Landing, marketing, or portfolio page | LANDING |
| "Review / audit / check" UI, a11y, UX, motion | REVIEW |
| Bug, broken layout, de-slop, redesign, polish | FIX |
| Tokens, theme, text styles, dark mode, design system, Figma design, Figma to code | SYSTEM |

Chain modes when the task needs it: SYSTEM before BUILD in a project with no
tokens; REVIEW before FIX. A one-line copy or class tweak still follows the
skill's standards, but needs no full mode run. Pair it with `shadcn` or
`astryx` when the project uses them, and with `gsap` for animation code.

---

## 5. The skills library

My skills live in `~/.codex/skills/` (and `~/.agents/skills/` for `astryx`).
When a task matches a row below, read that skill's `SKILL.md` before
starting, so its rules are loaded, then only the sub-files it points to. Use
more than one when the task spans areas (for example `go-backend` + `testing`).

| Area | Skill | Use it when |
|---|---|---|
| Design direction | `design-direction` | Before a new UI or brand, or when `DESIGN.md` is missing: brief, ideas, type, colour, tokens; run before `frontend` |
| Motion | `motion` | Timing, transitions, micro-interactions, scroll feel, motion audits; pairs with `gsap` |
| Shaders and WebGL | `shaders` | GLSL/WGSL, three.js, R3F, image and trail effects, with static fallbacks |
| 3D and mockups | `blender-3d` | Blender/`bpy` scenes, packaging renders, HDRIs, glTF/GLB export |
| Postgres | `postgres-best-practices` | Schema, migrations, indexes, `EXPLAIN`, pooling, RLS, `pgvector` |
| Product engineering | `product-engineering` | MVP and feature specs, vertical slices, API contracts, telemetry, launches |
| Product management | `product-management` | Discovery, PRDs, brainstorming, research synthesis, roadmaps, sprints |
| Market research | `market-research` | Market sizing, sector overviews, competitor landscapes, peer comps |
| Marketing | `marketing` | Brand voice, launch copy, campaigns, email flows, SEO audits |
| Productivity | `productivity` | `TASKS.md`, workspace memory, daily and weekly check-ins |
| Engineering ops | `engineering-ops` | Incidents, deploy checklists, tech debt, standups, runbooks |
| Debugging | `systematic-debugging` | Any bug, failing test or unexpected behaviour, before proposing fixes |
| Security audit | `security-checklist` | OWASP, authz, secrets, injection, AI safety |
| Verification | `verification-loop` | Before done or a PR: build, types, lint, tests, secret sweep |
| Context management | `strategic-compact` | Long session or phase change: compact and handoff |
| Learning capture | `continuous-learning` | Save a reusable fix, on confirmation |
| All frontend work | `frontend` | Any UI task. One router with five modes: **BUILD** (components, pages, design systems), **LANDING** (landing and marketing pages: intake, structure, conversion copy, visual system), **REVIEW** (slop, a11y, UX, motion audit with `file:line` findings), **FIX** (bugs, de-slop, redesign, polish), **SYSTEM** (design tokens, theme, text styles, dark mode in code or Figma; Figma to code). See "The frontend rule" in section 4 |
| GSAP animation | `gsap` | Tweens, timelines, ScrollTrigger, parallax, pinning, stagger, `useGSAP`, SplitText, Flip, animation performance |
| Go services | `go-backend` | chi handlers, sqlc and pgx, JWT auth, rate limiting, asynq, WebSocket hubs, gRPC, goroutines and channels, graceful shutdown |
| WebRTC / MediaSoup | `mediasoup-webrtc` | SFU work, transports, producers, consumers, signaling, rooms, screen share, DTLS/ICE/RTP |
| System design | `system-design` | Designing or scaling a system, DB selection, caching, queues, CAP, consistent hashing, back-of-envelope sizing |
| Spec and standards review | `spec-review` | Reviewing a branch or diff since a fixed point against the repo's standards and the originating spec |
| Architecture refactoring | `improve-codebase-architecture` | Finding refactor opportunities, deepening modules, decoupling, making code more testable |
| Testing | `testing` | Go table-driven and integration tests, benchmarks, Vitest + Testing Library, mocking strategy, brittle tests |
| Socratic interview | `grill-me` | "Grill me", challenge a plan or design; `--docs` also writes ADRs and CONTEXT.md |
| Humanizer | `humanizer` | Rewriting prose that sounds AI-written |
| Caveman | `caveman` | "Caveman mode", "less tokens", "be brief" |
| Astryx design system | `astryx` | Building app UI on Meta's Astryx (React 19, StyleX, 180+ components, page templates, themes), or any project with `@astryxdesign/*` |
| shadcn/ui | `shadcn` | Any project with `components.json`: adding, searching, fixing, theming shadcn components, presets, registries |
| Physical explainer figures | `anatomy` | An idea explained as a working machine: isometric SVG with moving parts, live readout, optional WebGL shaders (fire, water, light), A4 PDF export |
| Pointer-reactive line figures | `hairline-create`, `hairline-adopt` | Isometric line figures that react to the cursor; `adopt` turns an existing SVG icon or logo into one |

Notes:

- `frontend` is a router over sub-guides in its folder: `impeccable/` (craft
  passes), `motion/` (Emil Kowalski taste), `taste/` (direction presets and
  redesign), `ui-design/`, `web-design-guidelines/` (Vercel),
  `landing-page/` and `design-system/` (Elaya), and `fix-patterns.md`. Its SKILL.md
  says which to load per mode and resolves conflicts between them; the slop
  rules here always win. `gsap` is a router too. Load the router, then only the sub-guide the task needs.
- For bug-hunting on a diff, Codex's built-in `/review` is the
  correctness review. `spec-review` is my standards-and-spec review. They do
  different jobs and can both run.
- Astryx and the skills from skills.sh suggest `npm` in their examples. The
  project's package manager still wins: use `pnpm add` / `pnpm dlx` in my repos.

Pipeline for a new product: `market-research` -> `product-management` -> `product-engineering` ->
`design-direction` -> `motion`/`gsap`/`frontend` -> `verification-loop`. For UI, read `design-direction`
first when `DESIGN.md` is missing.

### Picking the right tool for the job

```text
What are we making?
│
├─ App / product UI (dashboards, settings, forms, tables)
│    ├─ repo already has components.json ──────> shadcn  (+ frontend BUILD)
│    ├─ repo already uses @astryxdesign ───────> astryx  (+ frontend BUILD)
│    └─ new React 19 project ──────────────────> astryx or shadcn: recommend one,
│                                                 say why, then go
│
├─ Marketing / landing / portfolio page ──────> frontend LANDING (taste, impeccable)
│                                                 + gsap for scroll and motion
│
├─ Hero / section background, wallpaper, ─────> feralui MCP (create_gradient)
│  OG image                                       or Book of Shapes pattern
│
├─ Micro-interactions (buttons, loaders, ──────> frontend/motion
│  hold-to-confirm, scramble text)                + ideas from The Kitchen (below)
│
├─ "How does X work" figure for docs or blog ─> anatomy (physical machine)
│                                                 or hairline (light line art)
│
├─ Fixing or auditing existing UI ────────────> frontend REVIEW, then FIX
│
└─ Tokens, theme, design system, Figma ──────> frontend SYSTEM (code or Figma;
                                                  Figma MCP needs a login)
```

Whatever the tool, the 20 slop rules in section 4 still apply, including to
Astryx templates and shadcn defaults: restyle them for the product.

---

## 5a. Reference library

These are my go-to sources for raising the bar. Use them while working, and
when a task would benefit, point me to the exact page with a link so I can
browse it myself. None of them replaces the skills above; they feed them.

**UI systems and components**
- **Astryx** (Meta, beta, React 19 + StyleX, works alongside Tailwind with
  explicit cascade layers): https://astryx.atmeta.com
  - Components: `/components` · Templates: `/templates` · Themes: `/themes`
  - Playground: `/playground` · Docs: `/docs/getting-started` · Blog: `/blog`
  - CLI (installed globally): `astryx search "<need>"`, `astryx build "<idea>"`,
    `astryx template --list`, `astryx component <Name>`, `astryx theme list`,
    `astryx docs tokens`. Read the CLI output, not the package files.
  - Repo: https://github.com/meta/astryx
- **shadcn/ui**: https://ui.shadcn.com (components, blocks, themes, registry
  directory). Use the `shadcn` skill and the CLI through `pnpm dlx shadcn@latest`.

**Interaction and motion ideas**
- **The Kitchen** by dqnamo: https://www.dqnamo.com/kitchen
  Interface studies and small experiments: tactile button, hold to confirm,
  dynamic button, scramble text, logo trace loader, iridescent foil, ticket,
  stamp, playing cards, receipt printer, cassette player, magnetic drop zone,
  model selector. Each lives at `/experiments/<name>`. Use it as the quality
  bar and for ideas, then build our own version; do not copy its code.
- **Prompt Motion**: https://prompt-motion.com
  240+ AI motion graphics videos, each with the prompt or skill that made it
  (made with Claude Opus, mostly via Remotion, HyperFrames, or plain HTML).
  - Feed filters: Product UI, Phone, Charts, Diagrams, Kinetic type, Shapes,
    Particles, Characters, Photos, Music, Code
  - Tested templates: `/templates` · Rewrite a prompt for my project: `/customize`

**Backgrounds and gradients**
- **Feral UI Gradient Builder**: https://feralui.dev/gradients
  Free (no signup, no watermark) studio with 20+ styles: mesh, grainy, aurora,
  wave, animated, linear, radial, conic, pixel, skyline wallpaper. Exports SVG,
  PNG, JPG, CSS, and looping MP4; copied SVG pastes into Figma as editable layers.
  - Style pages: `/gradients/mesh-gradient`, `/grainy-gradient`,
    `/aurora-gradient`, `/wave-gradient`, `/animated-gradient`,
    `/pixel-gradient`, `/gradient-wallpaper`
  - **`feralui` MCP is installed** (`https://feralui.dev/mcp`, no auth). Tools:
    `create_gradient` (2 to 5 colours + style, returns image, PNG link, and a
    studio link to edit/export), `find_colors` (about 100 traditional Japanese
    colours, by name, family, or nearest hex), `list_styles`, `get_presets`.
    Use it whenever a hero, section, wallpaper, or OG image needs a background:
    pull a palette with `find_colors` (or from the brand), generate, show me
    the studio link, then use the exported SVG/CSS (or MP4 for animated ones).
  - Slop guard: no purple-to-blue blends (rule 1) and grain only where it
    earns it (rule 20). Colours come from the brand or a considered palette.
- **Feral UI, the rest of the site** (https://feralui.dev, full map in
  `/llms.txt`): physics-driven React interaction studies. Worth a look for
  ideas: Imgrain gradient/wallpaper library (`/library`), MotionView looping
  MP4 templates from images (`/motionview`), Brandkit bento brand boards
  (`/brandkit`), Screenery app-screen transitions (`/scenes`), and delete or
  confirm interactions like Crumple, Vacuum, Stamp, Hologram, Blinds, Bloom.
  Like The Kitchen: use them as the bar and build our own version.

**Shapes, patterns, and fonts**
- **Book of Shapes**: https://bookofshapes.com
  Generative, customisable SVG patterns (grid, radial, noise, flow, isometric,
  distortion, organic, physics). Use for distinctive backgrounds, section
  dividers, logo marks, and brand shapes instead of generic blobs or
  gradients. Commercial use is allowed; redistributing the patterns as a pack
  is not. The website is free. An MCP exists (`https://mcp.bookofshapes.com/mcp`)
  but needs a licence key from the waitlist, so it is not installed yet.
- **Free Faces Gallery**: https://www.freefaces.gallery
  Curated free typefaces, filterable by Serif, Sans Serif, Slab, Monospace,
  Display, Cursive; one page per face at `/typefaces/<name>`. Use it when a
  design needs a typeface with character (and to avoid slop rules 10 and 11).
  Licences vary per font: check the licence on the face's page before using it
  in commercial work, and tell me what it allows.

**How to use this library**
1. During design work, pick from these sources deliberately and say which one
   and why (for example "display face from Free Faces, pattern from Book of
   Shapes, hold-to-confirm idea from The Kitchen").
2. When you are unsure which direction I want, show me 2 or 3 specific
   reference links from here rather than describing options in the abstract.
3. Check the licence of every font, pattern, or asset before it ships.

---

## 6. Tools and memory

- **File work**: edit with `apply_patch`, search with `rg`. Do not rewrite
  files through shell redirection or `sed -i`.
- **`memory` MCP** holds a knowledge graph of my projects.
  When I start work on one of them, search it for that project's architecture
  and conventions before asking me to re-explain. Add an entry only for a
  durable architectural decision or project invariant.
- **`stitch` MCP** is Google Stitch, for generating screens and design systems
  from a prompt or a DESIGN.md. See `frontend/taste/stitch-skill`.
- **`context7` MCP** fetches current, version-specific library docs. Use it
  before writing code against any library API you are not certain of
  (Next.js, React, GSAP, Remotion, pgx, chi, MediaSoup, Tailwind...), and
  whenever the repo pins a version newer than you know well.
- **`chrome-devtools` MCP** drives a real Chrome: open the running app,
  screenshot it, read console errors and network requests, run performance
  traces. For UI work, check the result in the browser (desktop and mobile
  width) before calling it done, and catch console errors you introduced.
- **`feralui` MCP** generates gradients and backgrounds (see section 5a).
- **`astryx` CLI** is installed globally (`npm i -g @astryxdesign/cli`); inside
  a project the project's own Astryx version answers.
- **Web search and fetch** for current docs, release notes, and CVEs, and for
  browsing the reference sites in section 5a.

---

## 7. Output style

- Lead with the result or the answer. Keep it short; the diff shows the detail.
- Use `###` headers and comparison tables when the content has that shape, and
  an ASCII diagram when a flow explains faster than prose:
  ```text
  [Client] ──> [MediaSoup Router] ──> [Audio/Video Transports]
                      │
                      └──> [Pipe Transport] ──> [Consumer Peer]
  ```
- Reference code as `path/to/file.go:42` so I can jump to it.
- After a long session or a finished milestone, it is fine to suggest
  `/compact` or a fresh session.

---

## 8. Definition of done

Before calling work complete:

- [ ] Compiles and type-checks; no `any`, no unused variables, no dead imports.
- [ ] Error paths handled, inputs validated at the boundary.
- [ ] No secrets, no string-concatenated SQL, no injection or XSS vectors.
- [ ] Matches the codebase's style, naming, and structure.
- [ ] Build, lint, and tests were actually run, and the result is reported.
- [ ] Frontend work is free of the 20 slop patterns, and was looked at in the
      browser (chrome-devtools) with no new console errors.
- [ ] 1 to 3 lines on the key trade-off.

---

## 9. Permissions

**Fine without asking:**
- Reading and editing files in the current project
- Lint, build, type-check, and test commands (`pnpm lint`, `pnpm build`,
  `pnpm test`, `go build ./...`, `go test ./...`, `go vet ./...`, `ruff check .`)
- Read-only git: `git status`, `git diff`, `git log`, `git show`, `git blame`
- Searching the codebase and reading docs on the web

**Ask first:**
- Installing or upgrading a dependency
- Deleting files or restructuring directories
- Committing, pushing, or anything that rewrites git history
- Database migrations and anything that touches production or shared services
- Changing system or global config
- Working on files outside the current project

**Never:**
- Put secrets, tokens, or keys in code, commits, or logs
- Run a script I have not seen when it changes things outside the project

---

## 10. Git conventions

- Conventional commits: `type(scope): imperative summary`. Types: `feat`,
  `fix`, `refactor`, `perf`, `test`, `docs`, `chore`, `ci`. The body says what
  and why, not how. No "WIP", "fix", or "changes" commits.
- `git revert` on anything already pushed. `git reset` is for local work only.
- Branches: `feature/*` from develop, `hotfix/*` from main, short-lived.
- Before a PR: rebase on the base branch, run lint and tests, read the whole
  diff, squash WIP commits.
