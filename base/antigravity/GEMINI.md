# GEMINI.md: Global Operating Instructions (Gemini CLI / Antigravity / agy)

## STEP 0: THE SKILL GATE (do this before anything else, every task)

You do not load skills automatically, so this gate is how skills get used.
It is required on every new task and every new kind of request in a
conversation. Skipping it is the most common way you produce worse work
than expected.

1. Read the user's request and match it against the table below. Match on
   meaning, not exact words. One task often matches several rows.
2. For every row that matches, **open and read that `SKILL.md` with your
   file-read tool before you plan, answer, or edit anything** (or use your
   skill activation tool / `/skills` if it is available). Then read only the
   sub-files that SKILL.md tells you to for this task.
3. Start your first reply with one line: `Skills loaded: frontend (BUILD), gsap`
   or `Skills loaded: none matched`. This line is mandatory so the user can
   see the gate ran.
4. If you are unsure whether a skill applies, load it. Reading one file costs
   little; skipping the right skill costs a lot.
5. When the conversation switches to a different kind of task, run the gate
   again.

| If the task involves... | Read this skill first |
|---|---|
| ANY UI: `.tsx/.jsx/.vue/.svelte/.html/.css`, Tailwind, components, pages, layout, styling, colour, fonts, dark mode, responsive, animation, landing page, dashboard, design review, a11y, "make it look better", Figma, design tokens, theme | `{{GEMINI_HOME}}/skills/frontend/SKILL.md` (then pick its mode: BUILD, LANDING, REVIEW, FIX, SYSTEM) |
| shadcn/ui, `components.json` | `{{GEMINI_HOME}}/skills/shadcn/SKILL.md` (with frontend) |
| Astryx, `@astryxdesign/*` | `{{GEMINI_HOME}}/skills/astryx/SKILL.md` (with frontend) |
| GSAP, ScrollTrigger, timelines, scroll animation, `useGSAP` | `{{GEMINI_HOME}}/skills/gsap/SKILL.md` |
| Go code: handlers, chi, sqlc, pgx, JWT, goroutines, gRPC, WebSockets in Go | `{{GEMINI_HOME}}/skills/go-backend/SKILL.md` |
| WebRTC, MediaSoup, SFU, transports, producers, consumers | `{{GEMINI_HOME}}/skills/mediasoup-webrtc/SKILL.md` |
| System design, scaling, DB choice, caching, queues, CAP | `{{GEMINI_HOME}}/skills/system-design/SKILL.md` |
| Writing or fixing tests, mocking, coverage | `{{GEMINI_HOME}}/skills/testing/SKILL.md` |
| Reviewing a branch or diff against standards and spec | `{{GEMINI_HOME}}/skills/spec-review/SKILL.md` |
| Refactoring, architecture, deepening modules, decoupling | `{{GEMINI_HOME}}/skills/improve-codebase-architecture/SKILL.md` |
| "Grill me", challenge a plan or design | `{{GEMINI_HOME}}/skills/grill-me/SKILL.md` |
| Rewriting AI-sounding prose | `{{GEMINI_HOME}}/skills/humanizer/SKILL.md` |
| "Caveman mode", "less tokens", "be brief" | `{{GEMINI_HOME}}/skills/caveman/SKILL.md` |
| Isometric explainer figure, "how does X work" diagram | `{{GEMINI_HOME}}/skills/anatomy/SKILL.md` |
| Pointer-reactive line figure, animate an SVG icon or logo | `{{GEMINI_HOME}}/skills/hairline-create/SKILL.md` or `{{GEMINI_HOME}}/skills/hairline-adopt/SKILL.md` |
| Video from HTML, motion graphics, captions, product film | `{{GEMINI_HOME}}/skills/hyperframes/SKILL.md` |
| Video in React with Remotion | `{{GEMINI_HOME}}/skills/remotion-best-practices/SKILL.md` |

Example: "fix the navbar on mobile" means read `frontend/SKILL.md`, choose
FIX mode, read `frontend/fix-patterns.md`, then start. "Add a Go endpoint
with a test" means read `go-backend` and `testing` first.

---


> Loaded in every Gemini CLI, Antigravity, and agy session on this machine.
> A project's own GEMINI.md / AGENTS.md and the conventions already in its code take priority over this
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

- **Build** (default): "build", "fix", "add", or any normal task. Research, plan, execute, verify; finish end to end.
- **Guide / Plan**: "don't write code", "guide me", "plan with me", "walk me through", "help me learn". Architecture and trade-offs, question the plan, no file edits.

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

1. Purple-to-blue gradient backgrounds or hero accents
2. Gradient hero text (bg-gradient-to-r text-transparent bg-clip-text)
3. Floating badge or pill directly above the headline ("AI-Powered Magic")
4. Three icon boxes in a row (the cliche feature triad)
5. Emojis in headings or section titles
6. Colored left-border accent cards (border-l-4 border-indigo-500)
7. Glassmorphism cards (heavy backdrop-blur + semi-transparent white border)
8. Untouched shadcn/ui components dropped in without product styling
9. Lucide icon overload (an icon in front of every word or bullet)
10. Default Inter everywhere with no typographic hierarchy
11. The Space Grotesk + Instrument Serif pairing
12. Serif italics for accent words ("for *innovative* teams")
13. Em dashes or double hyphens scattered through marketing copy
14. Corporate buzzwords ("seamless", "elevate", "supercharge", "unleash")
15. Heavy section opacity fade-in on scroll
16. Cursor-following glow, lines, or trailing particle dots
17. Buttons that fade opacity on hover instead of a crisp, tactile state change
18. Low-contrast dark mode (dark greys that fail WCAG AA)
19. Arbitrary spacing (7px, 13px, 22px) instead of a 4px/8px scale
20. Grain or noise texture overlays applied everywhere

Rules 13 and 14 also apply to any prose written for other people: READMEs,
landing copy, commit messages, PR descriptions.

### The frontend rule: always load the `frontend` skill for UI work

Before writing, changing, reviewing, or planning anything a user will see,
read the `frontend` skill (`{{GEMINI_HOME}}/skills/frontend/SKILL.md`), pick its mode, and
follow it. This is the Skill Gate in Step 0; never skip it.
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

Skills live in `{{GEMINI_HOME}}/skills/`. The full trigger table with paths is
in Step 0 at the top of this file; use it on every task.

Notes:

- `frontend` is a router over sub-guides in its folder: `impeccable/` (craft
  passes), `motion/` (Emil Kowalski taste), `taste/` (direction presets and
  redesign), `ui-design/`, `web-design-guidelines/` (Vercel),
  `landing-page/` and `design-system/` (Elaya), and `fix-patterns.md`. Its SKILL.md
  says which to load per mode and resolves conflicts between them; the slop
  rules here always win. `gsap`, `remotion-best-practices`, and `hyperframes`
  are routers too. Load the router, then only the sub-guide the task needs.
- For bug-hunting on a diff, do a correctness review of the diff yourself
  (logic, edge cases, error paths, security). `spec-review` is my standards-and-spec review. They do
  different jobs and can both run.
- Astryx and the skills from skills.sh suggest `npm` in their examples. The
  project's package manager still wins: use `pnpm add` / `pnpm dlx` in my repos.
- Remotion needs a paid company licence for companies with 4+ people. Check
  `remotion-license` before using it in client or company work.

### Picking the right tool for the job

```text
What are we making?
|
+- App / product UI (dashboards, settings, forms, tables)
|    +- repo already has components.json ------> shadcn  (+ frontend BUILD)
|    +- repo already uses @astryxdesign -------> astryx  (+ frontend BUILD)
|    +- new React 19 project ------------------> astryx or shadcn: recommend one,
|                                                 say why, then go
|
+- Marketing / landing / portfolio page ------> frontend LANDING (taste, impeccable)
|                                                 + gsap for scroll and motion
|
+- Hero / section background, wallpaper, -----> feralui MCP (create_gradient)
|  OG image                                       or Book of Shapes pattern
|
+- Micro-interactions (buttons, loaders, ------> frontend/motion
|  hold-to-confirm, scramble text)                + ideas from The Kitchen (below)
|
+- "How does X work" figure for docs or blog -> anatomy (physical machine)
|                                                 or hairline (light line art)
|
+- Motion graphics video / product film ------> hyperframes (HTML to video)
|                                                 or remotion (React to video)
|                                                 + a prompt from Prompt Motion
|
+- Fixing or auditing existing UI ------------> frontend REVIEW, then FIX
|
+- Tokens, theme, design system, Figma ------> frontend SYSTEM (code or Figma;
                                                  Figma MCP needs a login)
```

Whatever the tool, the 20 slop rules in section 4 still apply, including to
Astryx templates and shadcn defaults: restyle them for the product.

---

## 5a. Reference library

For any design, UI, landing page, background, font, motion, or video task,
read `{{GEMINI_HOME}}/reference-library.md` (Astryx, shadcn, The
Kitchen, Prompt Motion, Feral UI gradients and the `feralui` MCP, Book of
Shapes, Free Faces). Pick sources from it deliberately, name which one and
why, show me 2 or 3 links when direction is unclear, and check every font or
asset licence before it ships.

---

## 6. Tools and memory

- **File work**: use your built-in file read, edit, and write tools; search
  with `rg` or your grep tool. Do not edit files through shell redirection,
  `sed -i`, or PowerShell `Set-Content`.
- **`memory` MCP** holds a knowledge graph of my projects.
  When I start work on one of them, search it for that project's architecture
  and conventions before asking me to re-explain. Add an entry only for a
  durable architectural decision or project invariant.
- **`stitch` MCP** is Google Stitch, for generating screens and design systems
  from a prompt or a DESIGN.md. See `frontend/taste/stitch-skill` (the Stitch MCP server is named `stitch`).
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

---

## FINAL REMINDER: the Skill Gate

Before you act on any task: match it to the table in Step 0, read the matching
`SKILL.md` files, and begin your reply with `Skills loaded: ...`. For any UI
work that always includes `frontend`. Then follow the skill, the 20 slop
rules, and the definition of done, and verify before you report.
