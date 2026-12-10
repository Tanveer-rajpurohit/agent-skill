# Design system tokens & tool workflow

Code-first token architecture merging two-layer semantic theming, `DESIGN.md` conventions, and design MCP tools (`stitch`, `feralui`).

## 1. Two-layer token architecture

Components bind **only** to semantic tokens (Layer 2), never raw hex or core palette steps (Layer 1). Dark mode swaps Layer 2 aliases only; component classes never duplicate `dark:` overrides.

### Layer 1: Core palette (primitives)
- **Tinted neutrals**: 9-11 steps (`00` near-white to `1000` near-black) tinted subtly (`0.005-0.015` OKLCH chroma) toward the brand hue.
- **Brand & accent**: Primary hue (`500` base + lighter/darker stops) + sharp accent.
- **Semantic status**: `red` (danger), `green` (success), `amber` (warning), `blue` (info) with subtle tint stops for badges/banners.
- **Alpha overlays**: Stored with opacity in Layer 1 (e.g. `--overlay-sm`, `--overlay-md`) rather than ad-hoc hex+opacity in components.

### Layer 2: Semantic roles (Light & Dark modes)
| Group | Required tokens | Notes |
|---|---|---|
| **Surfaces** | `surface`, `surface-raised`, `surface-overlay`, `surface-inset` | Dark mode: subtle +2-4% lightness steps (e.g. `#09090b` -> `#18181b` -> `#222226`); `surface-inset` is slightly darker than surroundings for inputs |
| **Ink (4 levels)** | `ink`, `ink-secondary`, `ink-tertiary`, `ink-muted` | Minimum 4.5:1 on `surface` for body ink; using only 2 levels flattens hierarchy |
| **Borders** | `border`, `border-subtle`, `border-strong`, `ring` | Low-opacity rgba on dark (`rgba(255,255,255,0.08)`) blends cleanly without harsh boxes |
| **Actions** | `action-primary`, `action-primary-fg`, `action-primary-hover`, `action-secondary`, `danger` | Derive hover/active cleanly (`oklch(from var(--primary) calc(l - 0.06) c h)`) |
| **Controls** | `control-bg`, `control-border`, `control-focus` | Keep inputs/selects decoupled from card surfaces |
| **Scale** | `spacing` (`4px` base: `4..128`), `radius` (`sm`, `md`, `lg`, `full`), `type` (`12..128` Tailwind steps) | Enforce concentric inner radius: `inner = outer - padding` |

## 2. Stack mapping

- **Tailwind v4 / Next.js**: Define Light `:root` and `.dark` CSS custom properties in `globals.css`, expose them via `@theme inline { --color-surface: var(--surface); ... }` so utility classes (`bg-surface text-ink border-border`) stay semantic.
- **shadcn/ui**: Map semantic tokens onto shadcn variables (`--background`, `--foreground`, `--card`, `--muted`, `--muted-foreground`, `--primary`, `--primary-foreground`, `--border`, `--input`, `--ring`, `--radius`) in `globals.css` rather than overriding component colors with ad-hoc `className` utilities.
- **Astryx**: Author themes via `astryx` CLI (`astryx theme list`, `astryx docs tokens`) instead of raw CSS overrides.
- **Foundations verification**: On new design systems, render a `/tokens` or Storybook foundations view showing live swatches, contrast ratios, radius, spacing, and type scale in both light and dark modes.

## 3. MCP & visual tooling

- **Palettes & atmospheric backgrounds (`feralui` MCP)**:
  - Use `find_colors` to explore curated/brand-adjacent hex colors and `create_gradient` for non-slop atmospheric gradients (mesh, wave, aurora, pixel).
  - Export SVG/CSS/MP4; never generate purple-to-blue gradients or apply grain globally.
- **Screens & `DESIGN.md` systems (`stitch` MCP)**:
  - Use `create_design_system_from_design_md` (or `create_design_system` / `apply_design_system`) to sync your `DESIGN.md` with Google Stitch screens, and `generate_screen_from_text` when exploring multi-screen visual mockups before implementing.
- **Figma MCP (only if connected)**:
  - Check existing variables/styles first; bind fill, stroke, radius, padding, and gap to `spacing`, `radius`, `Core Colors`, and `Color System` variable modes (`Light`/`Dark`), using auto layout on every frame.
