# Micro-interactions

Small, frequent, and mostly CSS. Content distilled from Emil Kowalski's
design engineering material, Rauno Freiberg's interaction notes, and the
owner's Overdot CSS.

## Buttons and pressables

```css
.btn {
  transition:
    background-color var(--dur-fast) var(--ease-out),
    color var(--dur-fast) var(--ease-out),
    transform var(--dur-press) var(--ease-out);
}
.btn:active { transform: scale(0.97); }
@media (hover: hover) and (pointer: fine) {
  .btn:hover { background-color: var(--btn-hover); }
}
```

- Hover changes color, background or border, never opacity alone (slop rule 17).
- Overdot uses the same shape: 160ms colors, 120ms transform on `--ease-out-quint`
  (`D:\coding\claude\src\app\globals.css:109-113`).
- Make the hit area at least 44x44px even if the visual is smaller.

## Enter without JS

```css
.toast {
  transition: opacity 300ms var(--ease-out), transform 300ms var(--ease-out),
    display 300ms allow-discrete;
  @starting-style { opacity: 0; transform: translateY(100%); }
}
.toast[hidden] { opacity: 0; transform: translateY(100%); }
```

`@starting-style` plus `transition-behavior: allow-discrete` animates from
`display: none`. Transitions retarget mid-flight; keyframes restart, so use
transitions for anything triggered rapidly.

## Popovers, menus, tooltips

- Scale from 0.96 plus opacity, origin at the trigger:
  `transform-origin: var(--radix-popover-content-transform-origin)` (Radix) or
  `var(--transform-origin)` (Base UI). Modals stay centered.
- Tooltips: delay the first (300 to 500ms), then 0ms delay and no animation
  for neighbours while one is open.
- Exit faster than enter (150ms vs 200ms).

## Toggles, checkboxes, tabs

- Knob slides with a spring or `--ease-out` 160ms; track color 150ms.
- Tabs: animate a single indicator element (`transform` + width via scaleX), or
  duplicate the tab row, color it, and reveal with `clip-path: inset()` for a
  pixel-perfect color swap.
- Shared indicator in React: Motion `layoutId`.

## Lists and stagger

- 30 to 80ms per item, total near 400ms; never block clicks during it.
- Overdot uses a CSS custom property index: `transition-delay: calc(var(--i) * 14ms)`
  for dense rows (`globals.css:260-261`).
- Adding/removing items: animate height via `grid-template-rows: 0fr -> 1fr` or
  Motion `layout`; never animate `height: auto` with JS each frame.

## Text

- Line reveal: SplitText `type: "lines", mask: "lines"`, `yPercent: 100 -> 0`,
  `power4.out`, 0.8 to 1.2s, stagger 0.08. Revert the split on resize (SplitText
  `autoSplit: true` with `onSplit`).
- Char reveal with depth (owner): `yPercent: 115, rotateX: -70`, stagger 0.025,
  parent `perspective: 900`. Mark chars `aria-hidden` and keep an accessible
  label on the parent (owner does `aria-hidden` per char; add `aria-label`).
- Number tickers: tween a plain object and write `textContent`, pad with
  `padStart` so width does not jump (owner's loader `000` counter); use
  `font-variant-numeric: tabular-nums`.

## Hold to confirm

Slow, linear fill while held (1.5 to 2s, `clip-path: inset(0 100% 0 0) -> inset(0)`),
fast ease-out release (200ms). Asymmetry is the point.

## Feedback states

- Success morph: button width and label crossfade with a 2px blur bridge.
- Error shake: 3 cycles, 4 to 6px, 300ms total; skip under reduced motion and
  rely on color plus message.
- Loading spinner: faster rotation reads as faster load; show after 300ms only.

## Rauno's invisible details (applied)

- Interactions respond on pointer down where safe (menus), not only on click.
- Motion follows the gesture's direction and velocity (swipe out the way it came).
- Interruptible everywhere; no state where the user waits for an animation to finish.
- Keyboard paths get zero animation.
Source: https://rauno.me/craft/interaction-design

## Glossary (name the effect, then prompt with it)

| Name | What it is |
|---|---|
| Pop in | Scale from ~0.95 with slight overshoot on enter |
| Fade through | Out then in, no overlap; for unrelated content swaps |
| Crossfade | Both overlap; for related states |
| Shared element / morph | One element travels between two layouts (Flip, `layoutId`, View Transitions) |
| Stagger / cascade | Items start one after another |
| Mask reveal | Content slides up inside an `overflow: hidden` line |
| Clip reveal / wipe | `clip-path` inset or circle grows |
| Scrub | Animation progress tied to scroll position |
| Pin | Section held fixed while the timeline plays |
| Parallax | Layers move at different rates |
| Rubber band | Resistance past a boundary |
| Throw / inertia | Movement continues after release and decays |
| Magnetic | Element drifts toward the pointer within a radius |
| Squash and stretch | Scale on the axis of motion to show speed |
| Anticipation | Small move opposite the main move before it starts |
| Overshoot / settle | Passes the target then returns |
| Skeleton shimmer | Linear gradient sweep on placeholders |
| Ticker / count up | Number tweens to its value |
| Scramble | Characters cycle randomly before resolving |
