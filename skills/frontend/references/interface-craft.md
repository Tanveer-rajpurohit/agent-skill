# Interface craft (product UI & design systems)

Synthesised from `interface-design` (Dammyjay93) and `frontend-ui-engineering` (Addy Osmani). Apply in `BUILD` and `FIX` modes for dashboards, SaaS apps, tools, settings, and data-heavy interfaces.

## 1. Pre-component checkpoint

If the repo lacks `DESIGN.md` and `.interface-design/system.md`, state this 7-line contract before writing UI code:

```text
Intent:     [who is this user, what verb must they accomplish, how should it feel]
Hierarchy:  [one focal element per view and how it wins (size / weight / contrast / space)]
Palette:    [domain-grounded semantic tokens and why they fit]
Depth:      [borders-only | subtle shadows | layered shadows | tonal shifts — pick ONE]
Surfaces:   [elevation steps and light/dark temperature]
Typography: [face + size/weight/ink tiers — never size alone]
Spacing:    [4px base unit + chosen density (workbench 12-16px vs airy 24px)]
```

After shipping recurring components (used 2+ times), persist decisions in `.interface-design/system.md` (or `DESIGN.md`) with exact measurements (`Button primary: 36px h · 12px 16px pad · 6px radius · 14px/500`) so later turns stay consistent.

## 2. Controls & styling ladders (reuse before inventing)

### Controls ladder
1. **Native HTML first**: `<button>`, `<a>`, `<input>`, `<dialog>`, `<details>`. Never `<div onClick>` as a button.
2. **Headless primitive**: For select, combobox, dialog, popover, tooltip, menu, tabs, or date picker, compose Radix, React Aria, Vaul, `cmdk`, native Popover API (`popoverTarget`), or project `shadcn`/`astryx` primitives. **Never render a raw OS `<select>` popup** inside a styled interface: pair a themed trigger with a surface-matched dropdown menu (subtle `1px` border, `box-shadow`, active checkmark indicator, `Escape` / outside-click close, keyboard arrows).
3. **Hand-roll last**: Only if no primitive fits, and then implement full keyboard nav (`ArrowDown`, `ArrowUp`, `Enter`, `Escape`), focus trap/restore, ARIA roles (`listbox`/`menu` + `aria-expanded`), and outside-click handling.

### Styling ladder
1. **Project design system**: Use `<Button variant="..." />` and existing CVA/theme primitives first.
2. **Extract on 2nd reuse**: Never repeat the same 12-class Tailwind string across cards or rows; extract a shared component or variant.
3. **Bind to semantic tokens**: `bg-surface-raised border-border text-ink-muted`, never `bg-white border-gray-200 text-gray-500`.
4. **Inline utilities**: Only for genuine single-use layout nudges.

## 3. Subtle layering & visual hierarchy

- **One focal point per view**: Name what the user came to do and make it lead clearly. Demote secondary controls via weight and ink tier instead of making primary elements louder.
- **Three-lever type hierarchy**: Combine size (`1.2` dense / `1.25` UI / `1.333` expressive), weight (`600` value / `500` label / `400` meta), and 4 ink tiers (`primary`, `secondary`, `tertiary`, `muted`). Using only 2 ink colors makes UI look flat.
- **Whisper-quiet elevation**:
  - **Sidebars**: Keep the same base background as the canvas separated by a subtle 1px border, rather than splitting the app into two competing color worlds.
  - **Dropdowns/popovers**: Step one surface level above parent (`surface-raised` / `surface-overlay`).
  - **Inputs**: Slightly *darker* (`surface-inset`) than surrounding card/page surface so "type here" reads naturally without heavy outlines.
- **Borders vs shadows**:
  - Light mode lift: ring + soft shadow (`0 0 0 1px rgba(0,0,0,.06), 0 1px 2px -1px rgba(0,0,0,.06), 0 2px 4px rgba(0,0,0,.04)`).
  - Dark mode lift: collapse depth shadows to a subtle 1px ring (`0 0 0 1px rgba(255,255,255,.08)`) and low-opacity `rgba` borders (`rgba(255,255,255,0.06-0.12)`).
  - Image outlines: 1px inset ring (`rgba(0,0,0,0.1)` light / `rgba(255,255,255,0.1)` dark) so bright/dark edges don't bleed into the background.
- **Browser chrome & surface continuity**:
  - Match `::selection` (`background` = primary accent or translucent ink, `color` = crisp contrast) to the active theme palette.
  - Style custom thin scrollbars (`scrollbar-width: thin`, `scrollbar-color`, `::-webkit-scrollbar` `5-6px`, hover thumb shift, and `@media (forced-colors: active)` reset).
  - Set `caret-color: transparent` on non-editable typography so stray clicks never flash text cursors; keep visible accent caret inside `<input>` and `<textarea>`.
- **Precision polish**:
  - Concentric radius (`outer = inner + padding`).
  - Optical alignment (icon-side button padding ~2px tighter than text-side; nudge play icons ~2px right).
  - Symmetric card/panel padding unless layout asymmetry is deliberate.
  - Keep pill shape (`rounded-full`) focused on primary CTAs or 1 compact toggle/bar; never turn lists of features, specs, or status labels into pill confetti.
  - Never use structural hacks (negative margins undoing parent padding, arbitrary `calc()` offsets, absolute positioning to dodge grid/flex flow).

## 4. Client state architecture ladder

Choose the lowest rung that holds:
1. `useState`: component-local UI state.
2. Lifted state: shared by 2-3 siblings.
3. URL `searchParams`: filters, tabs, pagination, sort, shareable views.
4. Context: low-churn app globals (theme, locale, auth session).
5. Server cache (TanStack Query / SWR / RSC): async remote data, loading/error/stale states.
6. Global client store (Zustand): complex cross-tree client state. Avoid prop drilling past 3 levels.
