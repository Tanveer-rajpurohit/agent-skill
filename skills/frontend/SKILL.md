---
name: frontend
description: >
  Use when building, reviewing, fixing, or tokenising any web UI, product
  interface, React/Next.js component, landing page, or design system: modes
  BUILD, LANDING, REVIEW, FIX, SYSTEM. Builds from DESIGN.md or
  .interface-design/system.md (use design-direction first if direction is open).
  Covers controls and styling ladders, layering, React/Next.js performance and
  composition rules, Vercel Web Interface Guidelines, craft checks, and the
  slop rules with slop_scan.py. Motion taste lives in the motion skill.
license: MIT
---

# Frontend: build, review, fix

This skill sets the quality floor. It does not set a look. Direction, colour and
type come from the project's `DESIGN.md`; if a new project or landing page has
none, run `design-direction` first. Motion decisions live in `motion`, GSAP API
in `gsap`.

**Options, not defaults.** Every font, colour, layout, effect or library named in
these skills is an example to choose from. Nothing is preselected. Pick from the
product, its audience and what you found when you looked at its real category,
and say in one line why. If you would have picked the same thing for a different
product, pick again.

## Precedence

1. What the user asks for in this conversation.
2. The project's agent instructions, `DESIGN.md`, `.interface-design/system.md`
   and existing design system (`shadcn`, `astryx`, local). Extend what exists.
3. This skill.

## Quality floor (every mode)

- **Spacing:** 4px scale. Tight inside a group, clearly larger between groups.
  Nested radius = outer radius minus padding.
- **Type:** faces and scale from `DESIGN.md`. Few sizes per view. Body at least
  16px on reading pages, 45 to 75 characters a line. `text-wrap: balance` on
  headings, `tabular-nums` on numbers that change.
- **Colour:** components use semantic tokens, never raw hex. One ground carries
  the page. Body text 4.5:1, large text and UI edges 3:1.
- **Controls:** native element, then a headless primitive (Radix, React Aria,
  Popover API), then custom. In a styled UI, theme the parts people forget:
  selects, `::selection`, focus rings, and scrollbars when they show.
- **Motion:** decided per mode, below. Always `transform` and `opacity`, always a
  `prefers-reduced-motion` path.
- **States:** hover, active, focus-visible, disabled, loading, empty, error, long
  text. Touch targets 44px. Inputs labelled. No dead links.
- **Content:** real draft copy in sentence case. Never invent stats, logos or
  testimonials; mark gaps `{{name}}`.
- **Finish:** a first pass tends to come out plain. Once it works, do one pass
  only on looks: scale contrast, image quality, alignment, the one memorable
  element. Look at a screenshot, not the code.

## Modes

### BUILD: product UI, components, pages

1. Read `DESIGN.md` or `system.md`, the tokens and one representative component.
   No direction at all: write the checkpoint in `references/interface-craft.md`.
2. In React or Next.js, load `references/react-nextjs.md`.
3. **Motion here is feedback and state only:** press, open, close, reorder,
   load. Native scroll. No parallax, smooth-scroll library, scroll reveals or
   hero choreography on dashboards, tools, settings or forms.
4. Planning cards? `references/card-patterns.md` has options beyond the icon box.
5. Build, run `references/craft-checklist.md`, verify (below).

### LANDING: marketing or landing page

1. Read `DESIGN.md` and `references/landing-playbook.md`.
2. Read `references/slop-rules.md` sections A and B, and write down the defaults
   this brief will pull you towards.
3. For image-led heroes see `../design-direction/references/composition.md`, for
   any set of cards see `references/card-patterns.md`. Both list options; choose
   by subject or invent a better one. When an object could carry the page or a
   card, `../motion/references/object-animation.md` shows how to render one that
   changes on hover, load or scroll.
4. Build section by section. **Motion is one deliberate choice** from the options
   in the playbook, including none. Load `motion` (and `gsap`) only for that.
5. Look at the first render, list the defaults it used anyway, replace them, then
   do the finish pass and the ship gate.

### REVIEW: audit, critique, a11y, motion

1. Inspect the live UI at 390px and 1280px: screenshot, console, Lighthouse if
   performance or a11y is in scope.
2. `python scripts/slop_scan.py <src>`, confirm hits against `references/slop-rules.md`.
3. Check `references/web-interface-guidelines.md` and
   `references/craft-checklist.md`; add `references/react-nextjs.md` or
   `../motion/references/audit.md` when in scope.
4. Report: risk, slop findings, a11y and UX, motion and performance (each with
   `file:line` and fix), then the top 3 fixes with a snippet for the first.

### FIX: bugs, de-slop, redesign, polish

1. Diagnose with only the REVIEW checks that apply.
2. Smallest change that follows `DESIGN.md`. Keep props, handlers and data
   contracts. Common defects: `references/fix-patterns.md`.
3. Verify, and rerun the scanner if looks changed.

### SYSTEM: tokens and themes

1. Read the existing Tailwind `@theme`, CSS variables and component config. Never
   fork a second system.
2. Follow `../design-direction/references/design-system-tokens.md`.
3. Render the tokens on one page and check light and dark in the browser.

## Verify and done

- [ ] Opened in the browser at 390px and 1280px, clean console, keyboard path works.
- [ ] Every scanner hit fixed or justified.
- [ ] Colours, spacing, radii and type resolve to tokens; contrast measured.
- [ ] All states exist; type check and build pass.
- [ ] One line naming the direction, and one naming what was chosen over the default.
