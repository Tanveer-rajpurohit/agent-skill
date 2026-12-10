---
name: motion
description: >
  Use when deciding, building or reviewing motion on the web: animation, CSS
  transitions, micro-interactions (press, hover, toggles, toasts, popovers),
  scroll storytelling (ScrollTrigger, scroll-driven CSS, Lenis), drag and
  inertia, springs and physics, Flip layout moves, page and route transitions
  (View Transitions API), loaders, text reveals, reduced motion, and motion
  review or audit. Picks the tool (CSS, Motion, GSAP, View Transitions,
  scroll-driven CSS), sets tokens and exact values, and audits with file:line
  findings. GSAP API mechanics live in the gsap skill.
---

# Motion: decide, build, review

The judgment layer for motion. It answers whether to animate, with what tool,
at what values, and whether the result passes. API detail for GSAP lives in the
`gsap` skill (`../gsap/SKILL.md`); load it once the tool is GSAP.
The 20 slop rules in `your global agent instructions file` still win (no fade-in on every section, no
cursor-following glow, no opacity-fade hover buttons).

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
`references/page-transitions.md`.

## 2. Motion tokens

One set per project, in CSS variables, mirrored as a TS const for GSAP and
Motion. Full table, GSAP ease equivalents and spring maths:
`references/tokens-and-values.md`.

```css
:root {
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);      /* enter, most UI */
  --ease-out-quint: cubic-bezier(0.22, 1, 0.36, 1); /* softer; Overdot default */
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

## 4. The owner's patterns (from his own work)

Use these as the house style; they are proven in his projects.

| Pattern | What he does | Evidence |
|---|---|---|
| Loader that waits for real assets | Progress tween to 92 on `power1.inOut`, `Promise.all` of images, `document.fonts.ready` and a 1150ms floor, then finish to 100 in 0.32s and exit | `D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects\05-scroll-storytelling\ScrollStorytelling.tsx:45-109` |
| Char reveal with depth | `yPercent: 115, rotateX: -70` to 0, `power4.out`, 0.72s, stagger 0.025; exit reverses `from: "end"` with `power3.in`; parent `perspective: 900` | same file `:59-71`, `:115-121`, `:180` |
| Curtain exit, overlap handoff | Loader lifts `yPercent: -108, xPercent: 12, rotation: 1.2` on `power4.inOut` while content fades in from `scale: 1.015` at `0.42` | same file `:130-143` |
| Cancel-safe async timelines | `cancelled` flag, cleared timer, kill every tween in cleanup | same file `:147-153` |
| Custom wheel storytelling | `Observer` on wheel/touch/pointer feeding an offset (`deltaY * 0.002`) instead of native scroll | `...\components\05\Spiral.tsx:51-60` |
| Velocity tilt on drag | `InertiaPlugin.getVelocity(x) * 0.003` clamped to +-4deg through `gsap.quickTo(rotation, 0.15s)` | `...\06-draggable-inertia\DraggableInertia.tsx:31,52-61` |
| Physical drag feel | `edgeResistance: 0.55`, `inertia: true`, 10px snap, lift `scale: 1.03` on press, settle `back.out(1.5)` on release, z-index raise | same file `:33-50` |
| Drop target with juice | `hitTest(".trash-icon", "50%")`, center-delta maths to fly into the target, target pops with `elastic.out(1.2, 0.4)` | same file `:72-114` |
| Pointer follower | `quickTo(x/y, 0.14s, "power3")`; shortest-arc angle unwrapping; rotation 0.45s when slow, 0.25s when fast | `...\08-aerial-physics\Physics2d.tsx:205-247` |
| Canvas particles on gsap.ticker | Particles with `vx/vy`, radius easing `+= (max - r) * 0.04`, alpha decay, reverse splice; sub-stepped emission (max 8) so fast moves leave no gaps; HUD state throttled to every 6th frame | same file `:126-160`, `:262-310` |
| Flip gallery | `Flip.killFlipsOf`, `clearProps`, `getState`, `Flip.from` with `power2.inOut`/`power3.inOut`, onEnter/onLeave fades | `...\07-flip-gallery\FlipGallery.tsx:23-126` |
| Portfolio-v3 `SmoothScrollProvider` | `Lenis` (`duration: 1.25`, `wheelMultiplier: 0.9`, `touchMultiplier: 1.4`) synced via `gsap.ticker`, `lagSmoothing(0)`, pathname scroll reset + `ScrollTrigger.refresh()` on rAF, `prefers-reduced-motion` early return | `portfolio-v3\src\components\providers\SmoothScrollProvider.tsx:24-105` |
| Portfolio-v3 `ParallaxRevealImage` & `RollingText` | `clipPath` unfold (`inset(100% 0 0 0)` -> `inset(0%)`) + inner image `scale(1.15)->1` + scrubbed `yPercent` parallax; pinned `22vw` watermark; twin-span `RollingText` slot hover (`300ms` quint out) | `...\work\ParallaxRevealImage.tsx:31-125`; `...\ui\RollingText.tsx`; `...\home\WorkSection.tsx` |
| Overdot production tokens | `--ease-out-quint`, 150ms hover/press, 300ms text, global reduced-motion clamp, Lenis `lerp: 0.055` driven by gsap.ticker | `D:\coding\claude\src\app\globals.css:30,109-113,226`; `src\components\usePageLenis.ts:39-45`; `DESIGN.md` section 9 |
| Overdot page gate | Cover, `router.push`, clear after paint; whole move under 1.6s; reduced motion is a 200ms fade; back/forward plays only the clearing half | `D:\coding\claude\DESIGN.md` section 10.4 |

Gaps to fix when reusing his gsap-mastery code (not in Overdot):
- No `prefers-reduced-motion` anywhere in gsap-mastery; wrap in `gsap.matchMedia()`.
- `Physics2d.tsx:255-313` adds a ticker callback on every pointermove and the
  returned cleanup is discarded, so callbacks pile up. Register one ticker in
  the effect and read the latest pointer from a ref.
- Trash exit uses `scale: 0`; prefer `scale: 0.2` plus opacity for the same read.
- Nav buttons fade opacity for state (`ScrollStorytelling.tsx:162-178`), which
  is slop rule 17 territory for hover; use a color or underline change.

## 5. Workflow

- **Build:** sections 0 and 1, then the matching reference, then `gsap` skill
  for API. Tokens first, values from section 2 only.
- **Review / audit:** `references/audit.md`; output the findings table and a verdict.
- **Name an effect:** glossary at the end of `references/micro-interactions.md`.
- **Verify:** slow the animation 4x in DevTools Animations panel, run a
  performance trace with 4x CPU throttle, toggle reduced motion emulation, and
  try it on a real phone for gestures.

Sources and citations: `references/sources.md`.
