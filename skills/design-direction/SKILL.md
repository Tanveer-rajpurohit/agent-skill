---
name: design-direction
description: Use when a design brief, brand identity, positioning, visual direction, design system tokens, or DESIGN.md is needed before building UI or brand assets. Covers positioning, brand voice, conversion copy gates, typography, colour, layout, landing anatomy, three big ideas, slop checks, and DESIGN.md token contracts. Ends where the frontend skill begins.
---

# Design direction

Decide what the product stands for, what it should look and feel like, and lock it into `DESIGN.md` (plus `.agents/product-marketing.md` when positioning/copy is needed) before writing UI code. This skill ends where the `frontend` skill begins.

Priority when rules conflict: the brief's explicit words, the project's `DESIGN.md`, the owner rules below, then the reference files in `references/`.

## Owner rules (default on; an explicit project decision wins)

1. **No default fonts.** Never pick Inter, Roboto, Arial, Open Sans, Instrument Sans or system-ui as the chosen face. Treat Instrument Serif and Playfair Display as overused. Do not repeat the previous project's pairing. See `references/typography.md`.
2. **Earned grounds & no checkerboard flipping.** Pure gallery white (`#FFF` + `#1F1F1F`), obsidian (`#0C0C0E`), or warm mineral paper (`#FAF9F5` / `#F3F2EE`) are valid when backed by strong type scale, macro air, and real imagery. Hold **one continuous primary ground** across the page: allow at most **1 to 2 deliberate contrast/primary bands total**, never alternating light -> black -> light -> black.
3. **Committed colour & theme-wide polish.** One dominant ground (70 to 85% of area), tinted tonal steps, one sharp accent (5 to 10%) shared across primary actions, active states, `::selection`, focus rings, and custom scrollbar accents. Check pairs with `scripts/contrast.py`. See `references/color.md`.
4. **Slop check twice (never dead UI or pill-itis).** Read `references/slop-rules.md` before planning and again before shipping. Never retreat into static, un-animated grey boxes, and never spray `rounded-full` pills above headings or across every label.
5. **Three different big ideas, pick the least obvious.** Write and label the obvious baseline first, then beat it across distinct territories (`references/brand-direction.md`).
6. **Match reference fidelity.** For web/landing tasks, open 2 to 3 full-page captures in `assets/references/web/` + read `references/landing-anatomy.md` BEFORE planning (`references/visual-references.md`). Borrow proportion, image-edge transitions, spacing rhythm, and craft fidelity. Never copy a brand, logo, or artwork.
7. **Spend boldness in one place.** One memorable element, everything else quiet.
8. **Space on a 4/8 scale.** No 7px, 13px, 22px.

Project override note: Overdot (`D:\coding\claude\DESIGN.md`) deliberately uses Space Grotesk + Instrument Serif as a recorded decision (2026-12-06); that override stays inside Overdot only. Any deliberate override in a project must be dated with its reason in `DESIGN.md`.

## Owner taste profile (`references/taste.md`)

| Axis | Pattern across the owner's work |
|---|---|
| Type | One character display face + quiet grotesk for text, licences checked (PP Neue Montreal, PP Mori, Geist Pixel, Bangers) |
| Colour | Tinted neutrals + one sharp accent (`#272b2d` + `#185b8c` Reclaim; greys + `#0B4F52` Overdot; `#121216` + `#f5c518` Ink Bleed) |
| Layout | Left-aligned, big air, small corner chrome, one statement per view, frame inset 24/32/48px |
| Motion | One signature moment, GSAP expo-out ease, 150ms feedback, reduced-motion fallback always specified |
| Never | Italics for accent words, em dashes, glass, glow on UI, concentric ripple stock effects, buttons that fade |
| Always | Measured contrast numbers, text in calm zones, static fallback, placeholders marked `{{name}}` |

## Workflow

1. **Brief & context.** State subject, audience, primary job, constraints, and where it appears first. Check `memory` MCP, `DESIGN.md`, `.agents/product-marketing.md`, and `components.json` first. If `DESIGN.md` exists, extend it and skip to step 6. For positioning, ICP, voice, or landing copy, load `references/brand-positioning-copy.md`.
2. **Read core references.** Load `references/slop-rules.md`, `references/taste.md`, and `references/brand-direction.md`. Add `references/typography.md` and `references/color.md` at token decisions; `references/design-system-tokens.md` for two-layer semantic token maps / `stitch` / `feralui` workflows; `references/brand-assets.md` for logo, packaging, or full identity decks.
3. **Open visual references.** For web/landing work, open 2 to 3 captures in `assets/references/web/` (plus 1 to 2 closest images in `assets/references/`) and read `references/landing-anatomy.md`. Name the chosen reference archetype and 3 concrete moves you are borrowing (e.g. world-dissolving section edge, wide-open atmospheric hero, giant cropped footer wordmark, inline spot art).
4. **Plan world assets before coding.** For physical, sensory, or editorial brands (coastline, outdoors, hardware, food, travel), do NOT try to carry the whole page with CSS divs and borders alone. Plan where photography, painted/halftone plates, or spot illustrations (`image-generator` subagent, `feralui` MCP, or `blender-3d`) enter hero, mid-band, cards, and footer.
5. **Three big ideas.** Follow `references/brand-direction.md`: label the obvious idea as rejected, write 3 ideas from different territories (material, vernacular, metaphor, format, constraint), choose one via swap/subject/squint tests, and state why two lost.
6. **Plan tokens in compact form.** 4 to 6 named hex/OKLCH values with roles, exact typefaces with licences, ASCII layout wireframe with vertical breathing room (`120px-240px` editorial rhythm on landing pages), the single memorable element, and the motion moment.
7. **Write `DESIGN.md`.** Copy from `DESIGN-TEMPLATE.md` at the project root, fill every section, delete unused placeholders, and record measured contrast via `python scripts/contrast.py --pairs "fg:bg" ...`.
8. **Review against brief & hand off.** Run swap/subject/palette/font tests, fix anything generic or overly rigid/tabular, then invoke `frontend` (`BUILD`, `LANDING`, or `SYSTEM` mode), plus `motion`/`gsap` and `shadcn`/`astryx` when used.
9. **Critique after build.** View desktop (1280px) and mobile (390px) in browser, compare finish against the chosen reference capture in `assets/references/web/`, rerun `references/slop-rules.md`, and fix the top 3 visual/spatial issues.

## Route inside this folder

| Task | Read |
|---|---|
| Core direction, taste, anti-slop | `references/slop-rules.md`, `references/taste.md`, `references/brand-direction.md` |
| Positioning, ICP, voice, conversion copy, CRO | `references/brand-positioning-copy.md` |
| Two-layer tokens, dark mode, `stitch` & `feralui` MCPs | `references/design-system-tokens.md` |
| Type choice & pairing | `references/typography.md` |
| Palette, OKLCH, contrast, APCA | `references/color.md` |
| Logo, packaging, full brand guidelines | `references/brand-assets.md` |
| Writing or auditing `DESIGN.md` | `DESIGN-TEMPLATE.md` |
| Design canon rules (Wheeler, Bringhurst, Albers, Utopia) | `references/books-and-methods.md` |
| Landing page structure & section playbook | `references/landing-anatomy.md` |
| External patterns, gradients, fonts, `DESIGN.md` catalog | `references/reference-sites.md` |
| Owner screenshot gallery (incl. `assets/references/web/`) | `references/visual-references.md` |
| Citations and asset licences | `references/sources.md` |

## Quality floor & media assets

Responsive from 360px, visible focus, `prefers-reduced-motion` honoured, 4.5:1 body text and 3:1 large text/UI parts, colour never the only signal, all states designed (empty, loading, error, disabled, long text), active voice in sentence case, zero invented testimonials or stats.

Never leave a physical or atmospheric landing page as text plus empty CSS boxes: generate coastal/product photography, editorial spot sketches (`mix-blend-mode: multiply`), and halftone/dither plates in `public/images/` via the `image-generator` subagent or `blender-3d`, and source atmospheric fields from `feralui` MCP (`find_colors`, `create_gradient`) or Book of Shapes SVG patterns (`references/reference-sites.md`).
