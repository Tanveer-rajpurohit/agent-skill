# Motion audit

Posture: default to flagging; approval is earned. A transition that runs but
feels slow, lands from the wrong origin, fires too often, or drops frames is a
regression. Method adapted from Emil Kowalski's review-animations and
improve-animations skills (https://github.com/emilkowalski/skills).

## 1. Grep pass

```text
transition: all | transition-all | scale(0) | scale: 0 | ease-in[^-] | linear
duration-[5-9]00 | duration: [1-9]\. | hover:scale | hover:opacity
animate={{ x: | animate={{ y: | animate={{ scale:      (Motion shorthands under load)
@keyframes (on toasts/toggles) | setInterval( | requestAnimationFrame(
gsap.ticker.add | Draggable.create | Observer.create | ScrollTrigger.create (cleanup?)
prefers-reduced-motion | matchMedia(  (absence is a finding)
```

## 2. Ten standards

1. **Justified**: spatial consistency, state, feedback, explanation, or
   masking a jarring change.
2. **Frequency**: keyboard and 100+/day actions get none.
3. **Easing**: custom ease-out for enters; no `ease-in` on UI.
4. **Duration**: UI under 300ms; per-element budgets in `tokens-and-values.md`.
5. **Physical**: no `scale(0)`; origin at the trigger for popovers.
6. **Interruptible**: transitions, springs, `overwrite: "auto"`, `quickTo`.
7. **GPU properties**: transform, opacity (filter, clip-path with care).
8. **Accessible**: reduced motion honored (gentler, not zero); hover gated;
   WCAG 2.3.3 for interaction-triggered motion; 2.2.2 pause for loops over 5s.
9. **Asymmetric**: deliberate phase slow, response fast; exits shorter.
10. **Cohesive**: matches the product's personality and token set.

## 3. Engine-specific checks

| Engine | Check |
|---|---|
| CSS | Properties listed explicitly; `@starting-style` for enters; `will-change` only during the animation |
| Motion | `useReducedMotion` or `MotionConfig reducedMotion="user"`; motion values instead of React state for per-frame; `transform` string for heavy-load moves |
| GSAP | `useGSAP` with `scope`; `contextSafe` for handlers; `gsap.matchMedia()` for reduced motion and breakpoints; every Draggable/Observer/ticker killed; `ease: "none"` inside scrub |
| ScrollTrigger | `refresh()` after assets; `invalidateOnRefresh` on measured values; no pin inside transformed parent; markers removed |
| View Transitions | Feature detect; unique names; reduced-motion CSS; under 500ms |
| Canvas / ticker | One loop; capped particle count; DPR capped at 2; state updates throttled; pauses when hidden |

## 4. Performance verification

- Chrome DevTools Performance, 4x CPU throttle: no long tasks during the
  animation, no purple layout blocks per frame.
- Animations panel at 10% to 25% speed: origins, easing endings, sync of
  coordinated properties.
- Rendering tab: paint flashing, layer borders, emulate reduced motion.
- Real phone for any gesture or pinned scroll.

## 5. Fix preference order

1. Delete it. 2. Reduce it. 3. Fix the easing. 4. Fix origin and start state.
5. Make it interruptible. 6. Move it to the GPU. 7. Asymmetric timing.
8. Polish (blur bridge, stagger, `@starting-style`). 9. Accessibility and cohesion.

## 6. Output format (required)

| file:line | Current | Fix | Why |
|---|---|---|---|
| `Button.tsx:14` | `transition: all 300ms` | `transition: transform 120ms var(--ease-out)` | List properties; press under 160ms |
| `Popover.css:8` | `transform: scale(0)` | `scale(0.96); opacity: 0` | Nothing appears from nothing |

Then a verdict:
- **Pass**: no findings at standards 1 to 8.
- **Pass with fixes**: only polish or cohesion findings.
- **Block**: any finding at standards 1 to 8, missing reduced motion on
  movement, or a cleanup leak.

## Known findings in the owner's code (examples of the bar)

| file:line | Finding |
|---|---|
| `gsap-mastery\src\projects\08-aerial-physics\Physics2d.tsx:255-313` | Ticker callback added per pointermove, cleanup discarded: leak |
| `gsap-mastery\src\projects\06-draggable-inertia\DraggableInertia.tsx:93-101` | Exit to `scale: 0`; use 0.2 + autoAlpha and remove from tab order |
| `gsap-mastery\src\projects\05-scroll-storytelling\ScrollStorytelling.tsx:162-178` | State shown by opacity change on nav buttons; use color/underline |
| all gsap-mastery projects | No `prefers-reduced-motion` handling |
| `D:\coding\claude\src\app\globals.css:226-230` | Global reduced-motion clamp to 1ms: passes, but check that opacity cues remain |
