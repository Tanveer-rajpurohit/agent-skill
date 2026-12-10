# Scroll storytelling

Rule zero: most sections should not animate on scroll. Content renders
immediately; scroll motion is for explaining something (a product assembling,
a timeline, a pinned comparison). Fading every section in is slop rule 15.

## Pick the engine

| Need | Engine |
|---|---|
| Reading progress bar, simple reveal, light parallax | Scroll-driven CSS |
| Pin a section and scrub a timeline | GSAP ScrollTrigger |
| Snap between chapters | ScrollTrigger `snap` or CSS scroll-snap |
| Smooth wheel inertia | Lenis, synced to ScrollTrigger |
| Wheel drives a custom value, no native scroll (carousel, spiral) | GSAP Observer |
| Text lines rise on enter | SplitText (`type: "lines", mask: "lines"`) + ScrollTrigger `once: true` |

## Scroll-driven CSS (no JS)

```css
@media (prefers-reduced-motion: no-preference) {
  .reveal {
    animation: reveal linear both;
    animation-timeline: view();
    animation-range: entry 0% cover 30%;
  }
  .progress {
    transform-origin: 0 50%;
    animation: grow linear both;
    animation-timeline: scroll(root block);
  }
}
@keyframes reveal { from { opacity: 0; transform: translateY(16px); } }
@keyframes grow { from { transform: scaleX(0); } }
```

Support: Chromium 115+, Safari 26 (caniuse). Firefox: flag-only through 155
per caniuse; one report (InfoQ, Dec 2026) says enabled by default in 159
(unverified, check caniuse). Firefox needs a non-zero `animation-duration`
on scroll timelines.
Guard with `@supports (animation-timeline: view())` and leave the content
fully visible without it. Runs on the compositor when animating
transform/opacity, so it stays smooth while JS is busy.

## GSAP ScrollTrigger patterns

```ts
useGSAP(() => {
  const mm = gsap.matchMedia();
  mm.add({ motion: "(prefers-reduced-motion: no-preference)", desktop: "(min-width: 768px)" }, (ctx) => {
    const { motion, desktop } = ctx.conditions as { motion: boolean; desktop: boolean };
    if (!motion) return;
    const tl = gsap.timeline({
      scrollTrigger: {
        trigger: ".chapter",
        start: "top top",
        end: "+=200%",
        pin: desktop,
        scrub: 0.6,            // seconds of smoothing; true = locked to scroll
        invalidateOnRefresh: true,
      },
    });
    tl.from(".chapter-img", { scale: 1.1, ease: "none" })
      .from(".chapter-copy", { yPercent: 20, autoAlpha: 0, ease: "none" }, 0);
  });
}, { scope: rootRef });
```

Rules:
- Use `ease: "none"` inside scrubbed timelines; the scroll is the easing.
- `scrub: 0.5` to `1` for weight, `true` for UI-like precision.
- Function values plus `invalidateOnRefresh: true` for anything measured.
- Call `ScrollTrigger.refresh()` after fonts and images load (owner's loader
  pattern waits on `document.fonts.ready` and image promises already).
- Create triggers top to bottom in page order, or set `refreshPriority`.
- Pinning on mobile: test with the URL bar collapsing; consider
  `ScrollTrigger.normalizeScroll(true)` only if jitter appears.
- One trigger per section, not per element; batch many small reveals with
  `ScrollTrigger.batch`.

## Lenis sync (Overdot & portfolio-v3 pattern)

`SmoothScrollProvider.tsx` (`portfolio-v3`) and `usePageLenis.ts` (`Overdot`) create Lenis, bridge `lenis.on("scroll", ScrollTrigger.update)` into `gsap.ticker`, call `gsap.ticker.lagSmoothing(0)`, and trigger `ScrollTrigger.refresh()` after route changes once the next animation frame settles.

```ts
const lenis = new Lenis({ lerp: 0.055, wheelMultiplier: 0.9, touchMultiplier: 1.4 });
lenis.on("scroll", ScrollTrigger.update);
const onTick = (time: number) => lenis.raf(time * 1000);
gsap.ticker.add(onTick);
gsap.ticker.lagSmoothing(0);
return () => { gsap.ticker.remove(onTick); lenis.destroy(); };
```

Always check `window.matchMedia("(prefers-reduced-motion: reduce)").matches` before mounting Lenis so native scroll stays intact for reduced-motion users.

## Signature portfolio reveal moves (`portfolio-v3`)

- **ParallaxRevealImage**: Animate container `clipPath: inset(100% 0 0 0) -> inset(0% 0 0 0)` with `0.9s power3.out` alongside inner media `scale: 1.15 -> 1`, then attach a continuous scrubbed `yPercent` parallax range inside `gsap.matchMedia()`.
- **Pinned section watermark**: Pair a scrubbed/pinned monumental muted background numeral or wordmark (`22vw`) behind structured cards or showcase rows so scroll depth feels architectural without flashy blurs.
- **RollingText / RollingButton**: Stack twin `<span>` labels vertically inside `overflow-hidden` and shift `-100%` on hover/focus (`300ms` quint out) so interactive triggers feel crisp and tactile.

## Observer for wheel-driven worlds (owner pattern)

`gsap-mastery\src\components\05\Spiral.tsx:51-60`: `Observer.create({ target:
window, type: "wheel,touch,pointer", preventDefault: true, onChangeY })`
accumulates `offset -= deltaY * 0.002` and records direction; a render loop
reads the offset. Use only for a full-screen experience: it hijacks scroll, so
provide keyboard input (arrow keys) and do not use it on content pages.

## Loader to story handoff (owner pattern)

`05-scroll-storytelling\ScrollStorytelling.tsx`: progress tweens to 92 while
real assets load, finishes to 100 in 0.32s, then one exit timeline: chars out
(stagger from end, `power3.in`), loader lifts (`power4.inOut`, 0.92s), content
enters at 0.42s from `scale: 1.015`. Overlap the exit and the enter so there
is no dead frame. Add: under reduced motion, skip the char animation and
crossfade the loader out in 200ms.

## Pitfalls

- Pinned section plus `transform` on an ancestor breaks `position: fixed` pins; pin with `pinReparent` or remove the transform.
- `scroll-behavior: smooth` in CSS fights Lenis; remove it.
- Hiding the scrollbar (`ScrollStorytelling` does via `html.hide-scrollbar`) removes a position cue; keep a visible progress indicator.
- Long scrub lengths (`+=500%`) on content pages feel like being stuck.
