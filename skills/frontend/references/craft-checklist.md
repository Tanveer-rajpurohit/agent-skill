# Craft checklist (REVIEW and FIX passes)

Short replacement for the old audit, critique, typeset, layout, harden, adapt
and polish passes. Direction and taste live in the project DESIGN.md
(`design-direction` skill); this list checks that the build follows it.

## Audit (consistency)
- Colours, sizes, radii, spacing resolve to tokens; no raw hex in components.
- Same job uses the same component; no one-off variants.
- Light and dark both checked; contrast 4.5:1 body, 3:1 large text and UI edges.

## Critique (hierarchy and UX)
- One primary action per view; it is the most visible element.
- Squint test: three levels of emphasis are distinguishable.
- Copy says what happens next; labels are specific verbs.

## Typeset
- Faces, sizes, weights match DESIGN.md. 3 to 4 sizes per view, line height
  1.5 to 1.6 for body, 50 to 75 characters per line, `text-wrap: balance` on headings.
- `tabular-nums` on changing numbers. Weights 400 to 700.

## Layout
- 4px scale only. Related items 8 to 12px apart, groups 32 to 64px.
- Alignment on a shared grid; nested radius = outer radius minus padding.
- Not everything centered; vary section rhythm.

## Harden (edge cases)
- Long strings and no-space strings wrap or truncate with `min-w-0`.
- Empty, loading (skeleton), error, partial, and offline states exist.
- Slow network, double submit, 0 / 1 / 1000 items, RTL and long translations.
- No focus trap; Escape closes overlays; focus returns to the trigger.

## Adapt (responsive)
- Test 390, 768, 1280. No horizontal scroll. Touch targets at least 44px.
- Use `min-h-[100dvh]`, not `100vh`. Hover-only affordances have a touch path.

## Polish (last pass)
- Focus-visible ring on every control; hover, active, disabled all distinct.
- One continuous dominant surface ground (max 1 to 2 contrast bands total; zero checkerboard white/black flipping).
- Theme-matched `::selection`, custom `5-6px` scrollbar (with `forced-colors` fallback), `caret-color: transparent` on non-editable headings, and themed custom dropdowns (no raw white `<select>` menus).
- Active motion baseline wired (`SmoothScrollProvider` with `Lenis` + `gsap.ticker`, `ParallaxRevealImage` or `SplitText`, tactile button states) with `prefers-reduced-motion` support.
- Icons optically aligned; image aspect ratios fixed to avoid layout shift; keep pill styling scoped strictly to CTAs.
- Favicon, title, meta, OG image; no placeholder copy; console clean.
