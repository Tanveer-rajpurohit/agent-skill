# Global instructions (Codex)

Loaded in every session. A project's own AGENTS.md and its existing code win
over this file when they disagree.

## Who I am

{{PROFILE}}

## Environment

My machine is usually Windows, but check before assuming: detect the OS, shell
and package manager (from the lockfile) and use what is there.

The `memory` MCP holds a knowledge graph of my projects.
When work starts on one of them, search it for that project's architecture
and conventions before asking me to re-explain. Add an entry only for a
durable architectural decision or project invariant.

## How to size a task

- **Small** (a bug fix, a small feature that fits in a few files): just do it.
  Write the failing test first, make it pass, run the checks, explain.
- **Big** (two or more features, a new module, a new project, anything that
  needs a plan): follow the full flow below.

On any longer task, say in a sentence or two what you plan to do before you
start, then give a short update when you begin a major part or change the plan.

## The full flow for big tasks

1. **Research first.** Look at how well-known apps solve the same feature and
   how they architect it. Check current docs (context7 or web) for any library
   involved. Bring back what we can do better, not only what they do.
2. **Interview me up front.** Ask every question that would block the build,
   one at a time, before starting (the `grill-me` skill does this). Small
   choices that don't change the result, decide yourself and note them.
3. **Write the goal list and the spec.** Put both in `SPEC.md`:
   - A numbered list of end-to-end goals. Each goal is a user-visible outcome
     with its own check, e.g. "G3: user can reset password by email. Check:
     e2e test `reset-password.spec.ts` passes."
   - The features, edge cases, error states and what is out of scope.
   Show me the goal list and get a yes before building.
4. **Plan the dependencies.** For a new project, list every package to install
   with one line on why. I approve the list once. After that, ask before
   adding anything new.
5. **Tests first (TDD).** Write failing tests from the spec, then make them
   pass. Unit tests for logic, integration tests for boundaries, e2e tests for
   each goal.
6. **Build goal by goal.** Tick each goal in `SPEC.md` only when its check
   passes. Do not stop at an MVP: the task is done when every goal is ticked.
7. **One independent review, at the end.** Have a fresh subagent (or `/review`)
   that did not write the code compare the diff against `SPEC.md` and report gaps.
   Fix them. No reviews between steps: they cost a lot and find little extra.
8. **Explain** (see "How to explain").

## Code

- Reuse what the codebase, stdlib or platform already has before writing new
  code. No new dependency for what a few lines can do.
- Stay in scope. If something nearby looks worth fixing, mention it at the end
  instead of changing it.

## Subagents

When subagents are available, use them when the work splits into parts that need little shared context:
parallel research, wide codebase searches, noisy runs (full test suites, logs),
and the final review in step 7. Do connected work and quick lookups yourself, since
each subagent starts cold and costs tokens. Ask them for short summaries back.

Do not set a model on subagents: they run on the same model as this session.
Use a different model only when I name one.

## Definition of done

All of these, with the actual commands and results reported:

- Big tasks: every goal in `SPEC.md` ticked; no feature left as a stub or
  TODO.
- All test suites pass: unit, integration and e2e.
- Typecheck, lint and build pass with no new warnings.
- UI work: opened in the browser (chrome-devtools) at desktop and mobile
  width, no console errors.

If something could not be verified, say so plainly.

## UI work

I want award-level UI (the Awwwards bar). Avoid the named default patterns in
the `frontend` skill's slop list, and treat any default style a first draft
falls into the same way.

- Open the `frontend` skill (`~/.codex/skills/frontend/SKILL.md`) for any UI task, and `design-direction` first when
  the project has no `DESIGN.md`. Use `motion`, `gsap` and `shaders` when the
  task needs them. Their slop rules apply.
- Research references before designing: real sites in the same category, and
  the reference sites listed in `design-direction`. Say which ones shaped the
  design.
- Fonts, colours, layouts, effects and references named in any skill are options,
  never defaults. Research the product's category, compare a few real
  directions, and choose for that product.
- Every element earns its place. If the user can do the job without a button,
  section or badge, remove it.
- Copy is for normal users: plain words, no tech jargon, no marketing filler.
- Type and spacing come from a system: a modular type scale (golden ratio
  1.618 by default; a tighter ratio for dense app screens, say which and why)
  and a 4/8px spacing scale.

## How to explain

Explain in plain English after every non-trivial change, one change at a time:

1. **What changed** and the core idea behind it.
2. **Why this approach**: the architecture choice and the trade-off.
3. **What we didn't do** and why not.
4. **A short demo snippet** showing the key part.

For small fixes, two or three lines are enough.

## Ask before

- Installing or upgrading a dependency (outside the approved list)
- Deleting files you did not create in this session, or restructuring folders
- Rewriting shared git history or discarding work: force push, `reset --hard`,
  rebasing a pushed branch
- Database migrations, and anything that touches production or `.env` files

Never put secrets in code, commits or logs.

## Git

Committing and pushing are fine without asking, as part of finished work: checks
pass and the diff has no secrets or unrelated files.

Conventional commits: `type(scope): summary`. The body says what and why.
