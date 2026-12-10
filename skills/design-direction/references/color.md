# Colour

## Rules

1. Start from the subject's materials, setting and audience. Reclaim names swatches after what the product handles (sand, sage, clay, steel). Ink Bleed's cream is paper because the subject is a printed comic. That is the standard for any cream or dark choice: state the reason.
2. **One continuous ground + at most 1 to 2 contrast bands.** Keep the page anchored to ONE primary surface across ~75 to 85% of its height. Never alternate white -> black -> white -> black section-by-section (checkerboard slop). Use subtle surface steps (`surface-raised`, `surface-inset`) between sections, and place any dark instrument or primary/secondary colored band inside at most 1 to 2 deliberate focal moments (for example, hero or contained card/closing band).
3. Pure gallery white (`#FFFFFF` + `#1F1F1F`, as in Tanveer's `portfolio-v3`), warm natural paper (`#FAF9F5` / `#F3F2EE` + charcoal `#141413` / `#17200d`), or rich dark obsidian (`#0C0C0E` + `#FAF9F5`) are valid grounds when paired with disciplined hierarchy and real photography/artwork. Otherwise tint neutrals cleanly toward the dominant world hue (`Overdot #F3F3F3`, `Reclaim #272b2d`).
4. Name by role: `surface`, `surface-raised`, `surface-inset`, `ink`, `ink-muted`, `primary`, `accent`, `line`, `danger`. Map `accent` and `line-strong` directly into browser chrome (`::selection`, thin `scrollbar-color` / `::-webkit-scrollbar-thumb`, focus ring, and custom dropdown states). Components use roles, never raw hex.
5. Bans by default: black plus blue/purple neon gradient; generic Tailwind white/slate SaaS UI; checkerboard light/dark alternating bands; timid palettes of five flat greys with no emotional warmth; loud multi-color pill rainbows; mesh blobs and glow orbs.
6. Dark is a choice: a rich coloured dark (`#05141f` ocean navy, `#0C0C0E` obsidian, `#06344b` deep teal, aubergine, forest) held consistently, rather than flickering back and forth with white.
7. Proven restrained harmonies (pick or shift toward the brief, never clash high-saturation hues):
   - **Gallery Pearl (`portfolio-v3`)**: `#FFFFFF` canvas, `#1F1F1F` ink, `#F7F7F7` inset, subtle `#10B981` signal, faint tinted note accents (`#F4EEE7`, `#ECEDF3`, `#EAF0EB`).
   - **Warm Parchment & Oxidized Coral (`airix`)**: `#FAF9F5` parchment canvas, `#EFE9DE` card surface, `#141413` ink, `#6C6A64` muted, `#CC785C` coral accent (contrast-darkened to `#B34712` when used as text).
   - **Veritas Stone & Deep Teal (`veritas-agent`)**: Pure stone neutral surfaces (`#FFFFFF` / `#F5F5F5` light, `#000000` / `#1F1F1F` dark) paired strictly with crisp black/white primary action and deep teal focus/links (`teal-800` light / `teal-300` dark).
   - **Mineral Slate & Harbor Ink (`Reclaim` / `Overdot`)**: `#F3F2EE` or `#F4F7F8` surface, `#272B2D` ink, `#185B8C` or `#0B4F52` single architectural accent.
8. Reserve high-chroma status hues (emerald, amber, coral) for genuine live semaphores (`Calm / Moderate / Rough` dots, live run status) so surrounding paper and ink stay calm.

## Working in OKLCH

OKLCH (`oklch(L C H)`, CSS Color Level 4) is perceptually uniform, so equal lightness steps look equal. Build a ramp by changing L and C at a fixed hue; do not just darken HSL. Use `color-mix(in oklch, ...)` for tints and `color-mix(in oklab, var(--ink) 14%, transparent)` for lines. Keep chroma within the display gamut (check with a gamut mapper; the `@supports (color: oklch(0 0 0))` fallback is a hex). Derive hover and active states by a fixed L delta (about 0.06).

```css
:root {
  --surface: oklch(96% 0.01 240);
  --ink: oklch(22% 0.03 240);
  --primary: oklch(45% 0.12 240);
  --accent: oklch(78% 0.17 85);
  --line: color-mix(in oklab, var(--ink) 14%, transparent);
}
```

## Contrast

WCAG 2.x: body text 4.5:1, large text (24px, or 19px bold) 3:1, UI boundaries and focus indicators 3:1. APCA is a useful second opinion for dark mode but is not the legal standard. Run:

`python scripts/contrast.py --pairs "#fff:#1E7A3C" "#14181C:#F4F7F8"`

Record the ratios in the DESIGN.md Colors table (Overdot does: ink-950 on page 18.6, sea-800 on page 8.4). Common failure: white on saturated orange, pink or sky blue; use deep ink on them instead. Text over images or 3D: place in a calm zone, use graphite or darker below 30px, add a feathered 70 to 85 percent wash behind busy areas (Overdot section 4), measure at the exact spot.

Never rely on colour alone for meaning. Add an icon, label or pattern.

## Gradients

Atmosphere or light only (sunrise, heat, dusk, mist), with neighbouring or story-telling hues. Not on buttons, text or metrics. For backgrounds use the `feralui` MCP (`find_colors`, `create_gradient`) with a brand palette; grain only where it earns its place.

## Process

1. Three adjectives and the one place colour must be remembered.
2. Dominant hue from the subject. 3. Accent differing in hue and temperature. 4. Tint neutrals, choose a deep ink. 5. Check pairs. 6. Swatch on a real layout, not a grid of squares. 7. Palette test against `slop-rules.md`.

## Starting palettes (from the owner's `my-design-skill`, contrast checked there)

| Name | Roles | Use |
|---|---|---|
| Ledger Mint | surface `#E9F1EA`, ink `#0F2A1D`, action `#1E7A3C`, glow `#B6E36B` | finance, calm, not blue |
| Ember Lagoon | ember `#F0743A`, lagoon `#3AA6C4`, mist `#F4F7F8`, ink `#14181C` | wellness, energy to calm |
| Maroon Mustard | maroon `#6B1F2A`, mustard `#E9A21B`, deep `#2B1410` | food, packaging |
| Riso Pop | pink `#FF4F9A`, teal `#00796F`, yellow `#FFD23F`, ink `#1B1B3A` | culture, events |
| Forest Coral | forest `#0F4C45`, mist `#E6F2EE`, coral `#FF8A5B` | sustainable, craft |
| Peach Circuit | peach `#F4A261`, lilac `#D9D2FA`, aubergine `#1D1B26` | deep tech, warm |

Treat them as seeds to shift, not finished answers, and do not reuse one unchanged on consecutive projects.

## Sourced rules (see `books-and-methods.md`)

- **Judge in context** (Albers): colour is relative to its neighbours. Never approve a palette as a swatch grid; approve it on the layout with the hero image.
- **Shades up front** (Refactoring UI): 5 to 10 shades per hue, 8 to 10 greys; pick base, darkest, lightest, fill by eye. Design greyscale first, add colour second.
- **OKLCH practice** (Evil Martians): store as custom properties, swap values per theme; hover via `oklch(from var(--x) calc(l + 0.1) c h)` (decimals, not percent, inside calc); sRGB default and P3 inside `@media (color-gamut: p3)`; L at or above about 0.87 pairs with dark text, but verify contrast, OKLCH alone does not guarantee it.
- **APCA targets** (Myndex docs, ARC readtech): Lc 90 preferred for body at 14px/400+, Lc 75 minimum for body at 18px/400+, Lc 60 for other readable text at 24px/400 or 16px/700. WCAG 2.2 ratios stay the compliance floor; report both for dark themes.
- **Image-led palettes** (owner references): when the hero is a painting or photo, sample the dominant hue from the image, keep UI neutrals tinted toward it, and take the accent from the image's warmest small area (poppy red, sunset orange, lime).
