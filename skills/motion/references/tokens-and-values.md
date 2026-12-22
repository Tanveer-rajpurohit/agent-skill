# Tokens and values

Starting points that feel right in most interfaces. Tune by watching the result; the brand may want slower, sharper or none.

## Easing curves

| Token | Value | Use | GSAP near-equivalent |
|---|---|---|---|
| `--ease-out` | `cubic-bezier(0.23, 1, 0.32, 1)` | Enters, UI responses, default | `power3.out`, `expo.out` (stronger) |
| `--ease-out-quint` | `cubic-bezier(0.22, 1, 0.36, 1)` | Softer enters, text | `power4.out` |
| `--ease-in-out` | `cubic-bezier(0.77, 0, 0.175, 1)` | Elements moving on screen, Flip, morphs | `power3.inOut` |
| `--ease-drawer` | `cubic-bezier(0.32, 0.72, 0, 1)` | Sheets and drawers (Ionic, Vaul) | `CustomEase` with same points |
| `ease` | built-in | Hover color only | `power1.inOut` |
| `linear` | built-in | Marquee, progress, scrub | `none` |

Rules:
- Never `ease-in` on an enter or on anything the user is watching start. It
  delays the first frames, which are the ones that read as "responsive".
- `power2.in` / `power3.in` are fine for exits and for objects falling into a
  target (a card thrown into a bin).
- Built-in CSS `ease-out` is too weak for UI; use the token.
- Find stronger curves at https://easing.dev or https://easings.co, do not hand-roll.

## Durations

| Element | Duration |
|---|---|
| Press feedback (`:active`, toggle knob) | 100 to 160ms |
| Hover color/background | 150 to 200ms |
| Tooltip, small popover | 125 to 200ms (0ms after the first one in a group) |
| Dropdown, select, menu | 150 to 250ms |
| Toast enter | 300 to 400ms (transition, not keyframes) |
| Modal, drawer, sheet | 200 to 500ms |
| Flip layout move | 400 to 700ms |
| Route / page transition | 300 to 600ms; full custom gate under 1.6s |
| Hero headline lines | 0.7 to 1.2s, staggered |
| Loader exit | 0.9 to 1.2s total, overlapped with content enter |

Exits run 20 to 30% shorter than enters. Asymmetry: a deliberate action (hold
to delete) is slow, the system response is fast.

## Distances and scales

| Thing | Value |
|---|---|
| Enter from scale | 0.95 to 0.97 (never 0) |
| Press scale | 0.97 (range 0.95 to 0.98) |
| Drag lift | 1.02 to 1.04 |
| Enter offset | 8 to 16px, or `yPercent: 100` inside an overflow mask for text lines |
| Stagger | 30 to 80ms per item; cap total near 400ms (use `stagger: { amount: 0.4 }` for long lists) |
| Text char stagger | 15 to 30ms (0.025s is a good start) |
| Blur bridge on crossfade | 2 to 4px, never above 20px (Safari cost) |

## Springs

Two parameterisations. Prefer the perceptual one.

```ts
// Motion: perceptual. visualDuration is when it looks done; bounce 0..1.
{ type: "spring", visualDuration: 0.3, bounce: 0.15 }
// Motion: physical.
{ type: "spring", stiffness: 400, damping: 30, mass: 1 }
```

Damping ratio `zeta = damping / (2 * sqrt(stiffness * mass))`.
- `zeta = 1`: critically damped, fastest with no overshoot (UI default).
- `zeta` 0.7 to 0.9: one small overshoot (bounce 0.1 to 0.3), for drag release, toggles.
- `zeta < 0.5`: wobbly; only playful, rare moments.

Presets:

| Feel | Motion | GSAP stand-in |
|---|---|---|
| Snappy UI | `visualDuration: 0.2, bounce: 0` | `power3.out` 0.2s |
| Gesture settle | `visualDuration: 0.35, bounce: 0.15` | `back.out(1.5)` 0.35s |
| Playful pop | `visualDuration: 0.5, bounce: 0.35` | `elastic.out(1.2, 0.4)` 1 to 1.4s |

Springs keep velocity when interrupted, which is why they suit gestures.

## Shared token module

```ts
// motion-tokens.ts: mirror of the CSS variables for GSAP and Motion
export const EASE = {
  out: [0.23, 1, 0.32, 1],
  inOut: [0.77, 0, 0.175, 1],
  drawer: [0.32, 0.72, 0, 1],
} as const;

export const DUR = { press: 0.12, fast: 0.16, base: 0.22, slow: 0.32, page: 0.6 } as const;
export const STAGGER = 0.04;
export const GSAP_EASE = { out: "power3.out", in: "power2.in", inOut: "power3.inOut" } as const;
```

For GSAP, register the exact curve once if parity matters:
`CustomEase.create("ui-out", "0.23,1,0.32,1")`.

## Reduced motion values

| Normal | Reduced |
|---|---|
| Translate/scale enter | opacity only, 150 to 200ms |
| Parallax, scrub movement | static, or opacity crossfade between states |
| Page gate / wipe | 200ms fade  |
| Autoplay loop | paused, with a play control |
| Spring bounce | `bounce: 0` |
