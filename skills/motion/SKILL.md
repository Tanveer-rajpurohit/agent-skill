---
name: motion
description: >
  Use when deciding, building or reviewing motion on the web: animation, CSS
  transitions, micro-interactions (press, hover, toggles, toasts, popovers),
  scroll storytelling (ScrollTrigger, scroll-driven CSS, Lenis), drag and
  inertia, springs and physics, Flip layout moves, page and route transitions
  (View Transitions API), loaders, text reveals, rendered object animation for
  heroes and cards (a product or object that assembles, turns, melts or opens on
  hover, load or scroll, made with Blender frames), reduced motion, and motion
  review or audit. Picks the tool (CSS, Motion, GSAP, View Transitions,
  scroll-driven CSS), sets tokens and exact values, and audits with file:line
  findings. GSAP API mechanics live in the gsap skill.
---

# Motion: decide, build, review

The judgment layer for motion. It answers whether to animate, with what tool,
at what values, and whether the result passes. API detail for GSAP lives in the
`gsap` skill (`../gsap/SKILL.md`); load it once the tool is GSAP.
The slop rules (`../frontend/references/slop-rules.md`) still win.

**Nothing here is a default effect.** Patterns are options, and "no animation" is
one of them. Product UI gets feedback and state changes only. A landing page gets
the one motion idea recorded in its `DESIGN.md`. A smooth-scroll library, parallax
or a pinned scene needs a reason specific to that page.

## 0. Three questions before any code

1. **How often is it seen?** 100+ times a day (keyboard, command palette): no
   animation. Tens a day (hover, list nav): reduce or remove. Occasional
   (modal, drawer, toast): standard. Rare (onboarding, loader, hero): delight allowed.
2. **What is it for?** Spatial continuity, state change, feedback, explanation,
   or masking a jarring swap. "Looks cool" on a frequent element means delete.
3. **Can the user interrupt it?** If yes, it must retarget from its current
   value (CSS transition, spring, GSAP `overwrite: "auto"`, `quickTo`), never
   restart from zero (keyframes).

## 1. Decision tree: which tool

```text
What moves?
├─ A state change on one element (hover, press, open, toast enter)
│    └─ CSS transition + @starting-style. Keyframes only for loops.
├─ A scroll-linked effect with no logic (progress bar, reveal, parallax)
│    ├─ Chromium + Safari 26 enough, progressive is fine ─> scroll-driven CSS
│    │    (animation-timeline: view() / scroll(), animation-range)
│    └─ needs pinning, scrub on a timeline, snapping, Lenis ─> GSAP ScrollTrigger
├─ A route or view change (list to detail, tab to tab, page to page)
│    ├─ shared element morph, little choreography ─> View Transitions API
│    └─ custom cover/wipe/shader gate, or must run everywhere ─> GSAP timeline
├─ A layout reflow (filter grid, reorder, card to modal)
│    ├─ React app already on Motion ─> layout / layoutId
│    └─ otherwise ─> GSAP Flip (getState, change DOM, Flip.from)
├─ Drag, throw, momentum, bounds
│    ├─ React + Motion ─> drag + dragConstraints + dragElastic + spring
│    └─ anything else or richer physics ─> GSAP Draggable + InertiaPlugin
├─ Pointer-follow or per-frame values (cursor objects, physics, canvas)
│    └─ gsap.quickTo / gsap.ticker or Motion useSpring; canvas for particles
├─ A real-looking object changes state (assembles, turns, fills, opens)
│    └─ rendered frames on a canvas ─> references/object-animation.md
├─ Multi-step choreography (loader, hero intro, text split)
│    └─ GSAP timeline (+ SplitText). Motion sequences only if small.
└─ React component enter/exit tied to mount state
     └─ Motion AnimatePresence, or CSS @starting-style + transition-behavior
```

Tie-breakers: CSS runs off the main thread and costs zero bytes; Motion fits
React state and springs; GSAP wins on timelines, scroll, SVG and plugins (all
plugins free since 3.13). Do not mix two engines on one property.
Details per branch: `references/micro-interactions.md`,
`references/scroll-storytelling.md`, `references/drag-physics.md`,
`references/page-transitions.md`, `references/object-animation.md`.

## 2. Motion tokens

One set per project, in CSS variables, mirrored as a TS const for GSAP and
Motion. Full table, GSAP ease equivalents and spring maths:
`references/tokens-and-values.md`.

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* enter, most UI */
  --ease-out-quint: cubic-bezier(0.22, 1, 0.36, 1); /* softer */
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);  /* on-screen moves, Flip */
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);   /* sheets, drawers */
  --dur-press: 120ms;   /* :active, toggles */
  --dur-fast: 160ms;    /* hover color, tooltip */
  --dur-base: 220ms;    /* dropdown, popover, small enter */
  --dur-slow: 320ms;    /* modal, drawer enter */
  --dur-page: 600ms;    /* route change, Flip, hero lines */
  --stagger: 40ms;      /* list items, cap the total near 400ms */
}
```

| Use | CSS | GSAP | Motion |
|---|---|---|---|
| Enter, UI response | `--ease-out` | `power3.out` / `expo.out` | `[0.23, 1, 0.32, 1]` |
| Exit | same curve, 20 to 30% shorter | `power2.in` (exits only) | `duration` x0.75 |
| Move on screen | `--ease-in-out` | `power2.inOut` / `power3.inOut` | `[0.77, 0, 0.175, 1]` |
| Gesture settle | n/a | `back.out(1.5)` on release | `{ type: "spring", visualDuration: 0.3, bounce: 0.15 }` |
| Constant | `linear` | `none` | `"linear"` |

## 3. Audit checklist (exact values)

Run this on any diff with motion. Report `file:line | current | fix | why` in
one table. Full method, grep list and verdict format: `references/audit.md`.

| # | Check | Pass value |
|---|---|---|
| 1 | Purpose and frequency | Every animation has one of the five purposes; none on keyboard actions |
| 2 | Easing | No `ease-in` on enters, no bare `ease`/`linear` on UI; custom curve token |
| 3 | Duration | Press 100 to 160ms; tooltip 125 to 200ms; dropdown 150 to 250ms; modal/drawer 200 to 500ms; UI default under 300ms |
| 4 | Exit vs enter | Exit 20 to 30% faster than enter |
| 5 | Start state | Never `scale(0)`; start `scale(0.95)` to `0.97` plus `opacity: 0`, or `y: 8px` to `16px` |
| 6 | Origin | Popovers scale from trigger (`--radix-popover-content-transform-origin`); modals center |
| 7 | Properties | Only `transform`, `opacity`, `filter`, `clip-path`; no `transition: all`; no width/height/top/left |
| 8 | Press | `:active { scale: 0.97 }` 120ms; hover gated by `@media (hover: hover) and (pointer: fine)` |
| 9 | Stagger | 30 to 80ms per item, total under ~400ms, never blocks input |
| 10 | Interruptible | Rapid triggers use transitions, springs or `overwrite: "auto"` |
| 11 | Reduced motion | Movement replaced by a 150 to 200ms opacity change, not removed blindly; loops paused |
| 12 | Loops | Anything over 5s auto-playing can be paused (WCAG 2.2.2) |
| 13 | Cleanup | Every Draggable, Observer, ticker callback, ScrollTrigger, rAF and listener is killed on unmount (`useGSAP` scope or explicit return) |
| 14 | Scroll | No scroll-jacking of native wheel unless the page is an experience; `ScrollTrigger.refresh()` after fonts/images; pins tested on mobile |
| 15 | Frame budget | 60fps in a 4x CPU throttle trace; no layout thrash per frame; React state set at most every ~6 frames |

## 4. Pattern options

Worked patterns with values known to feel right. Use at most one or two on a
page, only when section 0 says the motion has a job.

| Pattern | Values | Fits when |
|---|---|---|
| Loader that waits for real assets | Tween to 92 on `power1.inOut`; `Promise.all` of images, `document.fonts.ready` and a floor of about 1s; finish to 100 in 0.32s | Heavy media that would otherwise pop in |
| Character reveal with depth | `yPercent: 115, rotateX: -70` to 0, `power4.out`, 0.72s, stagger 0.025, parent `perspective: 900` | One headline, once |
| Overlapped exit and enter | Old view leaves on `power4.inOut` while the new one enters at 0.42s from `scale: 1.015` | Loader to page, page to page |
| Velocity tilt on drag | `InertiaPlugin.getVelocity(x) * 0.003`, clamped to 4deg, through `quickTo(rotation, 0.15)` | Physical objects people throw |
| Drag feel | `edgeResistance: 0.55`, inertia, 10px snap, lift `scale: 1.03`, settle `back.out(1.5)` | Boards, cards, configurators |
| Pointer-follow object | `quickTo(x/y, 0.14, "power3")`, shortest-arc angle | The object is the interaction, never decoration |
| Flip layout change | `Flip.killFlipsOf`, `getState`, `Flip.from` with `power2.inOut` | Filter, reorder, expand |
| Image unfold | `clipPath` inset to 0, inner `scale(1.15)` to 1, 0.9s | One image that deserves an entrance |
| Rolling label | Twin spans shifted 100% in 300ms, quint out | A single playful control |
| Page gate | Cover, route change, clear after paint, under 1.6s in total; 200ms fade when reduced | Portfolio or story sites |

Rules that apply to all of them:

- Wrap in `gsap.matchMedia()` with a reduced-motion branch.
- Async timelines need a `cancelled` flag and a kill on cleanup.
- Register one ticker callback per effect and read the latest pointer from a ref;
  adding one per pointer event leaks.
- Exit to `scale: 0.2` plus opacity, not `scale: 0`.

## 5. Workflow

- **Build:** sections 0 and 1, then the matching reference, then `gsap` skill
  for API. Tokens first, values from section 2 only.
- **Review / audit:** `references/audit.md`; output the findings table and a verdict.
- **Name an effect:** glossary at the end of `references/micro-interactions.md`.
- **Verify:** slow the animation 4x in DevTools Animations panel, run a
  performance trace with 4x CPU throttle, toggle reduced motion emulation, and
  try it on a real phone for gestures.

Sources and citations: `references/sources.md`.
