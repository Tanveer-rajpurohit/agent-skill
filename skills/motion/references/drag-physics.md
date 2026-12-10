# Drag, inertia and physics

## Feel rules

- **Velocity, not distance, decides a flick.** Dismiss when
  `|distance| / elapsedMs > ~0.11` px/ms, or when past a distance threshold.
- **Resistance at edges.** Past a bound, movement shrinks as it goes
  (rubber band). Never an invisible wall.
- **Pointer capture** on drag start (`el.setPointerCapture(e.pointerId)`).
- **Ignore extra touch points** once a drag is active.
- **Lift on press, settle on release.** Scale 1.02 to 1.04 on press, spring or
  `back.out` back to 1 on release.
- **Tilt from velocity**, clamped, so the object feels like it has mass.
- **Interruptible**: grabbing a thrown object stops it where it is.
- Momentum and bounce are fine here; this is where springs earn their place.

## GSAP Draggable + Inertia (owner pattern)

From `D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects\06-draggable-inertia\DraggableInertia.tsx`:

```ts
gsap.registerPlugin(useGSAP, Draggable, InertiaPlugin);

useGSAP(() => {
  const container = containerRef.current;
  if (!container) return;
  const instances: Draggable[] = [];
  let maxZ = 11;

  container.querySelectorAll<HTMLElement>(".Draggable-ui").forEach((el) => {
    const baseRotation = Number(gsap.getProperty(el, "rotation")) || 0;
    const rotateTo = gsap.quickTo(el, "rotation", { duration: 0.15, ease: "power2.out" });
    const tilt = (target: Element) =>
      rotateTo(baseRotation + gsap.utils.clamp(-4, 4, InertiaPlugin.getVelocity(target, "x") * 0.003));

    instances.push(...Draggable.create(el, {
      type: "x,y",
      bounds: container,
      edgeResistance: 0.55,
      inertia: true,
      snap: (v) => Math.round(v / 10) * 10,
      onPress() {
        gsap.set(this.target, { zIndex: ++maxZ });
        gsap.to(this.target, { scale: 1.03, duration: 0.2, ease: "power2.out" });
      },
      onDrag() { tilt(this.target); },
      onThrowUpdate() { tilt(this.target); },
      onRelease() {
        gsap.to(this.target, { scale: 1, duration: 0.35, ease: "back.out(1.5)" });
        if (!this.tween) rotateTo(baseRotation);
      },
      onThrowComplete() { rotateTo(baseRotation); },
    }));
  });

  return () => instances.forEach((d) => d.kill());
}, { scope: containerRef });
```

Why it works: `quickTo` reuses one tween per property, so per-frame tilt
updates cost no allocations; the clamp stops wild spins on fast throws;
`edgeResistance` gives the rubber band; snap to a 10px grid keeps a tidy desk.

### Drop target

Owner's `onDragEnd`: `this.hitTest(".trash-icon", "50%")`, then compute the
center delta (`targetX = currentX + (trashCenterX - cardCenterX)`) and tween
into the target with `power2.in`, 0.45s, while the target pops from 1.35 with
`elastic.out(1.2, 0.4)` over 1.4s. Improvements: end at `scale: 0.2` plus
`autoAlpha: 0` instead of `scale: 0`; remove or disable the element after the
tween so it is not still focusable; announce the delete via an `aria-live`
region.

### Batch actions

Reset with `stagger: 0.05, ease: "back.out(1.2)"`, clear with `power2.in`,
scatter with function values (`x: () => gsap.utils.random(minX, maxX)`) and
`expo.out`, clamped to container padding.

## Motion (React) equivalent

```tsx
<motion.div
  drag
  dragConstraints={containerRef}
  dragElastic={0.2}
  dragTransition={{ power: 0.3, timeConstant: 200, modifyTarget: (v) => Math.round(v / 10) * 10 }}
  whileDrag={{ scale: 1.03 }}
  transition={{ type: "spring", visualDuration: 0.35, bounce: 0.15 }}
/>
```

Use `useVelocity` + `useTransform` for velocity tilt. Drive transforms through
motion values, not React state.

## Pointer followers

Owner's jet (`08-aerial-physics\Physics2d.tsx:205-247`):
- `gsap.quickTo(plane, "x", { duration: 0.14, ease: "power3" })`, same for `y`.
- Heading from `atan2(dy, dx)`, unwrapped to the shortest arc
  (`diff` normalised to -180..180) so it never spins the long way.
- Slow pointer: rotate over 0.45s; fast: 0.25s; `overwrite: "auto"`.

Motion equivalent: `useSpring(mouseX, { stiffness: 300, damping: 30 })`.
Decorative followers only. A cursor-following glow or trail on a product page
is slop rule 16; a game-like experience page is the exception.

## Particles and simulation

Pattern from `Physics2d.tsx:126-160`:
- One render loop on `gsap.ticker` (shares GSAP's rAF, pauses with the tab).
- Particle struct `{ x, y, vx, vy, radius, maxRadius, alpha, decay }`.
- Integrate per frame, ease radius `r += (max - r) * 0.04`, fade alpha,
  splice dead particles iterating backwards.
- Sub-step emission along the path (`steps = min(8, ceil(dist / 5))`) so fast
  moves leave a continuous trail.
- Throttle React state (HUD) to every 6th frame; keep the sim in refs.

Fixes before reuse:
- Register the emitter ticker once in the effect; the current code adds a new
  ticker callback on every `pointermove` and drops its cleanup (leak and
  growing CPU cost).
- Cap the particle array (for example 600) and drop oldest.
- Per-frame `createRadialGradient` is costly; pre-render one sprite to an
  offscreen canvas and `drawImage` it with `globalAlpha`.
- Use frame-rate independent steps: scale velocities by `gsap.ticker.deltaRatio()`.
- Size the canvas with `devicePixelRatio` (cap at 2).
- Reduced motion: stop emission and render a static frame.

## Integrators

For hand-rolled springs use semi-implicit Euler at a fixed step:

```ts
const step = (s: { x: number; v: number }, target: number, k = 170, c = 26, dt = 1 / 120) => {
  const a = -k * (s.x - target) - c * s.v;
  s.v += a * dt;
  s.x += s.v * dt;
};
```

Accumulate real elapsed time and run fixed steps so physics does not change
on 120Hz screens. For rigid bodies, collisions or stacking, use a library
(Matter.js, Rapier) rather than growing a custom engine.
