# Page and view transitions

## Pick the approach

| Need | Approach |
|---|---|
| Same-document view change (tabs, filters, list to detail in an SPA) | `document.startViewTransition()` |
| Multi-page site (MPA), navigation between documents | Cross-document view transitions: `@view-transition { navigation: auto; }` |
| Next.js App Router | React `<ViewTransition>` (with `experimental.viewTransition` in `next.config`), check the installed Next docs first |
| Card grows into a modal within a page | GSAP Flip or Motion `layoutId` |
| Branded cover / wipe / shader gate | Persistent overlay in the root layout + GSAP timeline around `router.push` |

## View Transitions API

```ts
function navigate(update: () => void) {
  if (!document.startViewTransition || matchMedia("(prefers-reduced-motion: reduce)").matches) {
    update();
    return;
  }
  document.startViewTransition(update);
}
```

```css
.card-img { view-transition-name: var(--vt-name); } /* unique per element */
::view-transition-old(root),
::view-transition-new(root) { animation-duration: 250ms; animation-timing-function: var(--ease-out); }
::view-transition-group(*) { animation-duration: 400ms; animation-timing-function: var(--ease-in-out); }
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none; }
}
```

Rules:
- Each `view-transition-name` must be unique on the page at capture time; set
  it only on the clicked item (inline style) to avoid duplicates in lists.
- `view-transition-class` groups styling for many names.
- The page is non-interactive during the transition; keep it under 500ms.
- Snapshots are images: text inside a morphing element can stretch. Use
  `object-fit` tricks or crossfade text separately.
- Support: same-document in Chromium, Safari 18, Firefox 144; cross-document
  in Chromium 126+ and Safari 18.2. Treat as progressive enhancement.

## GSAP Flip (owner pattern)

`D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects\07-flip-gallery\FlipGallery.tsx`:

```ts
Flip.killFlipsOf("[data-flip-id]");
gsap.set("[data-flip-id]", { clearProps: "transform,position,top,left,width,height,zIndex" });
const state = Flip.getState("[data-flip-id]");
setLayout(next);                 // DOM change (flushSync in React or run in useLayoutEffect)
Flip.from(state, {
  duration: 0.6,
  ease: "power2.inOut",
  absolute: true,
  onEnter: (els) => gsap.fromTo(els, { autoAlpha: 0, scale: 0.96 }, { autoAlpha: 1, scale: 1, duration: 0.4, stagger: 0.04, ease: "power2.out" }),
  onLeave: (els) => gsap.to(els, { autoAlpha: 0, scale: 0.96, duration: 0.3, ease: "power2.in" }),
});
```

Notes: kill running flips before capturing, clear props after, use
`power3.inOut` for the card to modal move. Replace the gallery's `scale: 0`
enter/leave with 0.96 per the audit rules. In React, capture state before the
`setState` and run `Flip.from` in `useLayoutEffect` keyed on the change.

## Custom gate (Overdot pattern)

From `D:\coding\claude\DESIGN.md` section 10.4:
1. The overlay (canvas or div) lives in the root layout so it survives navigation.
2. A `GateLink` intercepts the click, plays the cover, then `router.push`.
3. The next page clears the cover once it has painted (wait for its ready signal, not a timer).
4. Whole move under 1.6s. Reduced motion: 200ms fade.
5. Browser back/forward: play only the clearing half; the browser has already changed page.
6. Prefetch the target route on hover/viewport so the cover never holds on a network wait.

## Rules for any page transition

- Under 600ms for routine navigation; signature gates under 1.6s and only on
  a site whose identity is motion.
- Never block the back button or trap focus during the move.
- Move focus to the new page's `h1` (or main) after the transition and announce the title.
- Scroll restores to top on new pages, to the previous position on back.
- Kill ScrollTriggers and Lenis of the old page before the new page mounts.
