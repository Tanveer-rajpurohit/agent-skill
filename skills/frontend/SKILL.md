---
name: frontend
description: >
  Use when building, reviewing, fixing, or tokenising any web UI, product
  interface, React/Next.js component, landing page, or design system: modes
  BUILD, LANDING, REVIEW, FIX, SYSTEM. Builds from DESIGN.md or
  .interface-design/system.md (use design-direction first if direction is open).
  Enforces controls/styling ladders, subtle layering, React/Next.js performance
  and composition rules, Vercel Web Interface Guidelines, craft checks, and the
  20 slop rules with slop_scan.py. Motion taste lives in the motion skill.
license: MIT
---

# Frontend: Build, Review, Fix

One standard, five modes, built from the project's `DESIGN.md` (or `.interface-design/system.md`). Visual direction, brand positioning, and token choices belong to `design-direction`: run it first when a new project or landing page has no `DESIGN.md`. Motion taste and values live in `motion`; GSAP API mechanics live in `gsap`.

```text
 BUILD          LANDING        REVIEW          FIX            SYSTEM
 product UI,    marketing or   slop scan,      bug, de-slop,  tokens, theme,
 components,    landing page   audit, a11y,    redesign,      Tailwind @theme,
 pages                         motion          polish         token showcase
      \_____________\___________|______________/_____________/
       DESIGN.md + Interface Craft + React/Next + 20 Slop Rules
```

## 0. Precedence

1. Explicit user request in this conversation.
2. Project your global agent instructions file, `DESIGN.md`, `.interface-design/system.md`, and the active design system (`shadcn`, `astryx`, or local). Extend what exists.
3. Core standards and the 20 slop rules below.

---

## 1. Core standards (every mode)

- **Spacing**: 4px base scale (`4, 8, 12, 16, 24, 32, 48, 64, 96, 128`). Nothing off scale (`7px`, `13px`, `22px`, `p-[13px]`). Tight within groups (`8-12px`), generous between groups (`32-64px`), app sections `64-128px`, editorial landing breathing bands `128-240px`. Nested radius: `inner = outer - padding`.
- **Typography**: 1 face by default (2 max with real contrast: crisp serif + grotesk editorial, or expressive display + clean sans; mono only for real code/data/telemetry). 3-4 sizes per view in UI; editorial landings may add extreme display (`64-88px`) and `140px+` cropped footer wordmarks with tight `-0.03em` to `-0.05em` tracking. Body `16-20px`, line-height `1.45-1.6`, measure `50-75ch`. `text-wrap: balance` on headings, `pretty` on prose, `tabular-nums` on dynamic numbers, no italics in UI chrome.
- **Colour**: One continuous dominant ground (`~90%`: warm parchment `#FAF9F5` / `#f9f7f2` with deep charcoal ink `#1A1A1A`, Pearl `#FEFEFA`, Veritas stone `#F1F0EE`, or pure dark canvas `#09090b`), 1 restrained primary + 1 secondary band used at most 1 to 2 times intentionally across the page (never alternate white and black backgrounds section after section), and 1 crisp accent/signal hue (`5-10%`). Two-layer tokens (primitives -> semantic roles); components bind to semantic tokens. Body contrast `>= 4.5:1`, large text/UI `>= 3:1`.
- **Browser Chrome & Controls**: Style the entire page experience inside the theme: `::selection` mapped to the primary accent tint + crisp ink, custom thin theme scrollbar (`scrollbar-width: thin; scrollbar-color` + `::-webkit-scrollbar*` + `@media (forced-colors: active)` fallback), and `caret-color: transparent` on layout headings with real caret on inputs. Native HTML -> headless primitive (Radix/React Aria/shadcn/Vaul/Popover API) -> custom component; **never** leave raw OS `<select>` dropdowns in styled UIs (use a themed trigger + bordered/elevated option menu with `ArrowDown/Up/Enter/Escape`). No pill-itis (`rounded-full` badges sprayed everywhere; keep pills strictly for primary CTAs or max 1 compact control group). Subtle 1px low-opacity borders; light mode uses soft layered shadows, dark mode uses a 1px ring (`0 0 0 1px rgba(255,255,255,.08)`).
- **Motion (Alive Baseline)**: Content feels grounded and alive, never a static CSS dump. Smooth scroll (`Lenis` synced to `gsap.ticker`) + ScrollTrigger `ParallaxRevealImage` (`clipPath` unfold + subtle parallax) + `SplitText` or clean micro-interactions (rolling button text, focus/press transitions) inside `useGSAP` + `gsap.matchMedia()`. Animate `transform` and `opacity` only (`cubic-bezier(0.23, 1, 0.32, 1)`, `120-200ms` hover/press, `active:scale-[0.98]`). Load `motion` and `gsap` together.
- **States & a11y**: Every interactive element has hover, active, `focus-visible` ring, disabled, loading (layout-shaped skeleton, not spinner), empty (actionable), and error (inline + next step). Touch targets `>= 44x44px`, semantic landmarks, every input labeled, no `window.alert()`, no dead `#` links.
- **Content**: Real draft copy in sentence case. Never invent stats/testimonials/logos; mark missing facts `{{name}}`.

---

## 2. The 20 banned AI slop patterns

Never ship these unless explicitly requested. In `REVIEW`, run `scripts/slop_scan.py` and flag `file:line`; in `FIX`, apply the replacement.

| # | Slop | Replace with |
|---|---|---|
| 1 | Purple-to-blue gradient backgrounds or accents | Tinted neutral surface + one brand accent, or a purposeful `feralui` / Book of Shapes background |
| 2 | Gradient hero text (`bg-clip-text text-transparent`) | Solid high-contrast text with tight tracking |
| 3 | Floating pill or badge above headline | Remove, or real contextual breadcrumb / release link |
| 4 | Three icon cards in a row | Asymmetric grid, comparison table, dense list, or focused feature detail |
| 5 | Emojis in headings | Plain, specific copy |
| 6 | Coloured left-border accent cards | 1px neutral border with hover border shift |
| 7 | Glassmorphism cards | Opaque semantic surface with 1px border (blurred nav bar only when high-opacity over content) |
| 8 | Untouched shadcn or Astryx defaults | Restyled to project tokens, type, and radius |
| 9 | An icon beside every word or bullet | Icons only on actions, nav, and status |
| 10 | Default Inter with no hierarchy | Chosen face with real weight/size contrast |
| 11 | Space Grotesk + Instrument Serif pairing | Deliberate pair or single family (override only if dated in `DESIGN.md`) |
| 12 | Serif italic accent word in sans headline | Weight or colour emphasis in same face |
| 13 | Em dashes or double hyphens in copy | Periods, commas, colons, or cleaner sentence |
| 14 | Buzzwords (`seamless`, `elevate`, `supercharge`, `unleash`, `effortless`, `cutting-edge`) | Concrete user outcome |
| 15 | Every section fading in on scroll | Render immediately; animate only to explain or sequence |
| 16 | Cursor glow, trails, particles | Remove |
| 17 | `hover:opacity-80` buttons | Background or border shift + `active:scale-[0.98]` |
| 18 | Low-contrast dark mode | >= 4.5:1 body text on dark semantic tokens |
| 19 | Off-scale spacing | Snap to 4px scale |
| 20 | Grain or noise everywhere | Clean surfaces; contained texture only when subject calls for it |

---

## 3. Modes

### BUILD: product UI, components, pages
1. Read `DESIGN.md` or `.interface-design/system.md` (if neither exists, invoke `design-direction` or write the 7-line checkpoint in `references/interface-craft.md`). Read existing tokens and one representative component first; if the project has no tokens, run `SYSTEM` first.
2. Load `references/interface-craft.md` (subtle layering, controls/styling ladders, 4-level ink, state architecture) and `references/react-nextjs.md` (waterfalls, bundle/RSC boundaries, compound components) when working in React/Next.js. Use `shadcn` or `astryx` if present.
3. Implement, then run `references/craft-checklist.md`.
4. Verify visually in browser via `chrome-devtools` MCP (or `browser` subagent) at `390px` and `1280px`, check console for zero errors, and run type check + build.

### LANDING: marketing or landing page
1. Read `DESIGN.md`, `.agents/product-marketing.md`, and `../design-direction/references/landing-anatomy.md` (if `DESIGN.md` is missing, run `design-direction` first). **Mandatory:** inspect at least 2 full-page captures in `../design-direction/assets/references/web/` before laying out markup, and name the chosen structural archetype + borrowed visual moves in `DESIGN.md`.
2. Load `references/landing-playbook.md` (continuous surface ground, Lenis + GSAP choreography, themed chrome, world assets, copy gate, SEO/AEO). Keep sensory heroes open with ONLY the world + clean nav + 2-line display headline + 1 crisp subline (no stat bars, coordinate strips, or pill badges above headings).
3. Stage real **Visual World Assets** in `public/images/` via `image-generator` subagent, `blender-3d`, or `feralui` MCP, and wire real life into the page: `SmoothScrollProvider` (`Lenis` + `gsap.ticker`), `ParallaxRevealImage` on showcase imagery, `SplitText` or rolling CTA micro-interactions, and a single dominant canvas ground with at most 1 to 2 deliberate brand/contrast bands (never flip white/black section by section).
4. Vary section rhythm with macro whitespace (`128-240px`), dissolving edge-bleeds, live UI mockups inside device/card frames, themed `::selection`/scrollbar/dropdowns, and a monumental cropped wordmark footer (`140px+` or `18vw`). Verify ship requirements (OG/meta, favicon, 404, form validation, skip link, `390px` + `1280px`, slop scan).

### REVIEW: audit, critique, a11y, motion
1. Inspect live UI via `chrome-devtools` MCP at `390px` and `1280px` (screenshot + console + Lighthouse if perf/a11y is in scope).
2. Run `python scripts/slop_scan.py <src>` (or `references/slop-scan.md` ripgrep checks) and confirm hits in context.
3. Check `references/craft-checklist.md`, `references/web-interface-guidelines.md`, `references/react-nextjs.md`, and `motion` (`../motion/references/audit.md`).
4. Report in order: (1) **Risk** (Critical/High/Medium/Low + why), (2) **Slop findings** (`file:line`, id, fix), (3) **A11y & UX** (`file:line`, severity, fix), (4) **Motion & React perf**, (5) **Top 3 fixes** with ready-to-apply snippet for #1.

### FIX: bugs, de-slop, redesign, polish
1. Diagnose with scoped `REVIEW` checks (`slop_scan.py` + browser inspect).
2. Fix surgically against `DESIGN.md` (preserve existing props, handlers, and data contracts unless behavior is broken). Use `references/fix-patterns.md` for common defects.
3. Verify at `375/390px` and `1280px`, keyboard tab path, clean console, type check, build, and rerun `slop_scan.py`.

### SYSTEM: design tokens and theme architecture
1. Read existing Tailwind `@theme` / CSS variables / `globals.css` / `shadcn` or `astryx` config; never fork a second system.
2. Follow `../design-direction/references/design-system-tokens.md`: map two-layer tokens (Layer 1 primitives -> Layer 2 semantic roles for Light + `.dark`), 4 text levels, control tokens, and Tailwind type/spacing/radius scales.
3. Add a `/tokens` or Storybook foundations view rendering live swatches, contrast, radius, spacing, and type scale; verify both light and dark modes in browser.

## 4. Reference map (load only what the active mode needs)

| File | Load when |
|---|---|
| `references/interface-craft.md` | `BUILD` / `FIX`: subtle layering, ladders, `.interface-design/system.md`, state architecture |
| `references/react-nextjs.md` | `BUILD` / `REVIEW`: React/Next.js perf, waterfalls, RSC boundaries, compound components |
| `references/landing-playbook.md` | `LANDING`: conversion structure, copy/AEO gates, ship checklist |
| `references/craft-checklist.md` | `BUILD` finish, `REVIEW`, `FIX` |
| `references/slop-scan.md` + `scripts/slop_scan.py` | Every `REVIEW` and after every `FIX` |
| `references/web-interface-guidelines.md` | Every `REVIEW` (Vercel Web Interface Guidelines snapshot) |
| `references/fix-patterns.md` | `FIX`: common UI/a11y/layout defect patches |
| `motion` skill (`../motion/SKILL.md`) | Any animation decision, tokens, or motion audit |

## 5. Definition of done

- [ ] Zero slop hits (`slop_scan.py` run) unless explicitly approved.
- [ ] All colours, spacing, radii, and type resolve to `DESIGN.md` / semantic tokens (no raw hex).
- [ ] All states implemented; keyboard path works; `>= 4.5:1` contrast; `390px` + `1280px` verified in browser with clean console.
- [ ] Type check and build pass; existing contracts preserved on fixes.
- [ ] One line naming the visual direction or key architectural decision.
