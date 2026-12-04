---
name: frontend
description: >
  The one skill for all frontend and UI work: design, build, review, fix, and
  polish web interfaces, landing pages, design systems, and Figma designs.
  Modes: BUILD, LANDING, REVIEW, FIX, SYSTEM (tokens, theme, text styles, dark
  mode, Figma to code). Bundles Impeccable craft passes, Emil Kowalski motion
  taste, taste presets, Vercel Web Interface Guidelines, and Elaya's landing
  page and token systems under one standard and the 20 banned AI slop
  patterns. Use for: "build UI", "design a page", "landing page", "make it
  look premium / less AI", "review my UI", "audit accessibility", "review
  animations", "fix UI", "de-slop", "fix mobile layout", "polish", "redesign",
  "design tokens", "theme", "dark mode", "design in Figma", a figma.com link,
  or any task touching what a user sees, even without the word "design".
license: MIT (router); sub-guides keep their own licences
---

# Frontend: Design, Review, Fix

One skill, one standard, five modes. Pick the mode, load only the sub-guides
that mode names, and hold every output to the core standards below. Tasks
often chain modes (SYSTEM then BUILD, REVIEW then FIX).

```text
                         ┌───────────────────────┐
                         │   What is the task?   │
                         └───────────┬───────────┘
      ┌──────────────┬───────────────┼───────────────┬──────────────┐
      ▼              ▼               ▼               ▼              ▼
   BUILD          LANDING         REVIEW            FIX           SYSTEM
 new UI,        marketing or    audit, critique,  bug, de-slop,   tokens, theme,
 components,    landing page    a11y, motion      redesign,       text styles in
 pages          from scratch    review            polish          code or Figma;
                                                                  Figma to code
      │              │               │               │              │
      └──────────────┴───────┬───────┴───────────────┴──────────────┘
                             ▼
              Core standards + 20 slop rules (always)
```

---

## 0. Precedence (read first)

When guides disagree, resolve in this order:

1. **The user's explicit request** in this conversation.
2. **The project**: its CLAUDE.md / AGENTS.md / GEMINI.md, DESIGN.md, PRODUCT.md, tokens, existing
   components, and design system (Astryx, shadcn, or custom). Extend what is
   there before inventing.
3. **This file**: the core standards and the 20 slop rules.
4. **Sub-guides** (impeccable, taste, ui-design, motion, landing-page,
   design-system, web-design-guidelines). They supply depth, not overrides.

Any sub-guide line saying "this file wins", "mandatory", or "non negotiable"
ranks at level 4. Known conflicts are resolved in section 6.

---

## 1. Core standards (every mode)

### Spacing
- 4px base scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Nothing off scale
  (no 7px, 13px, 22px, `p-[13px]`).
- Related items 8 to 12px apart; unrelated groups 32 to 64px; web sections
  64 to 128px vertical padding. Generous beats cramped.
- Nested radius: inner radius = outer radius minus padding.

### Typography
- One typeface by default; a second only for a real reason (display face, or a
  monospace for code, data, numbers). Pick with intent: Geist, Manrope, Satoshi,
  Outfit, Cabinet Grotesk are safe; for character, choose from Free Faces
  (https://www.freefaces.gallery) and check its licence.
- Sizes snap to the Tailwind type scale (12, 14, 16, 18, 20, 24, 30, 36, 48,
  60, 72, 96, 128) with the step's paired line height. 3 to 4 sizes per view,
  with big jumps in size and weight between levels.
- Body 16px, line height 1.5 to 1.6, line length 50 to 75 characters.
- Headings: tight tracking, `text-wrap: balance`; body: `text-wrap: pretty`.
  No orphaned last word.
- Weights: 400, 500, 600, 700. Nothing above bold. No italics in UI chrome.
- `tabular-nums` for any number that changes or aligns in columns.

### Colour
- About 90% neutrals (one ramp: zinc, stone, slate, or a tinted custom ramp),
  one brand accent used sparingly on primary actions and active states, plus
  semantic success, danger, warning, info.
- Tokens in two layers: core palette, then semantic tokens (surface, text,
  border, accent) with light and dark modes. Components bind to semantic
  tokens only.
- Dark mode: true dark base (around `#09090b`), a distinct raised surface
  (around `#18181b`), visible borders (around `#27272a`). Text contrast at
  least 4.5:1, large text at least 3:1.

### Depth
- 1px borders plus soft, layered shadows
  (`0 1px 2px rgb(0 0 0 / .05), 0 4px 12px rgb(0 0 0 / .08)`). No neon glow.

### Motion
- Animate `transform` and `opacity` only. Never `top`, `left`, `width`, `height`.
- Easing decelerates into place: `cubic-bezier(0.22, 1, 0.36, 1)` or
  `power2.out` / `power3.out` in GSAP. Never `linear` or browser `ease` for UI.
- Durations: 120 to 200ms for hover, press, tooltip; 200 to 300ms for
  popovers, menus, tabs; 300 to 500ms for drawers, modals, layout shifts.
  Over 500ms only for a deliberate hero moment.
- Press feedback: `active:scale-[0.98]` (or 1px translate). Hover changes
  background or border, never opacity alone.
- Every animation has a purpose (orientation, feedback, continuity). Respect
  `prefers-reduced-motion` by swapping movement for a plain opacity change.
- Mechanics live in the `gsap` skill; taste lives in `motion/` here.

### States (every interactive element)
Hover, active, focus-visible ring, disabled, loading (skeleton shaped like the
real layout, not a spinner), empty (a composed getting-started view), error
(inline, specific, says what to do next). No `window.alert()`. No dead `#` links.

### Accessibility
- Touch targets at least 44 by 44px. Every input has a label. Errors are not
  colour-only. Full keyboard path with a visible focus ring and no traps.
  Semantic landmarks (`nav`, `main`, `section`, `article`, `aside`). Alt text
  on meaningful images. Skip-to-content link on content sites.

### Content
- Real draft copy in the product's voice. No lorem ipsum, no "Your headline".
- Never invent facts for a real product (prices, stats, testimonials, logos):
  use a marked placeholder such as `{{price}}`. In fictional demos, use
  believable names and non-round numbers.
- Sentence case for headings and buttons. Calm, specific system messages.

---

## 2. The 20 banned AI slop patterns, with replacements

Never ship these unless the user asks for one as a deliberate choice. In
REVIEW mode, flag each with `file:line`. In FIX mode, apply the replacement.

| # | Slop | Replace with |
|---|---|---|
| 1 | Purple-to-blue gradient backgrounds or accents | Solid or subtle neutral surface plus one brand accent; for a rich background, a considered `feralui` gradient or Book of Shapes pattern in brand colours |
| 2 | Gradient hero text (`bg-clip-text text-transparent`) | Solid high-contrast text with tight tracking |
| 3 | Floating pill or badge above the headline | Remove, or a real contextual element (breadcrumb, release note link) |
| 4 | Three icon cards in a row | Asymmetric grid, comparison table, dense list, or one strong feature with detail |
| 5 | Emojis in headings | Plain, specific copy |
| 6 | Coloured left-border accent cards | 1px neutral border with a hover border shift |
| 7 | Glassmorphism cards | Opaque surface tokens with a 1px border |
| 8 | Untouched shadcn or Astryx defaults | Components restyled to the product's tokens, type, and radius |
| 9 | An icon beside every word or bullet | Icons only on actions, navigation, status |
| 10 | Default Inter with no hierarchy | A chosen face with real size and weight contrast |
| 11 | Space Grotesk + Instrument Serif pairing | One deliberate face (plus mono if needed) |
| 12 | Serif italic accent word in a sans headline | Weight or colour emphasis in the same face |
| 13 | Em dashes or double hyphens in copy | Periods, commas, colons, or a rewrite |
| 14 | Buzzwords (seamless, elevate, supercharge, unleash, revolutionize, cutting edge, effortless, world class, harness the power) | Say what the product does, concretely |
| 15 | Every section fading in on scroll | Content renders immediately; motion only where it explains something |
| 16 | Cursor glow, trails, particles | Remove |
| 17 | `hover:opacity-80` buttons | Background or border shift plus press scale |
| 18 | Low-contrast dark mode | 4.5:1 body text on the dark tokens above |
| 19 | Off-scale spacing | Snap to the 4px scale |
| 20 | Grain or noise everywhere | Clean surfaces; grain only as a deliberate, contained effect |

---

## 3. Modes

### BUILD: new UI, components, design systems
1. Read the project's tokens and one representative component first. If the
   project has no real tokens (raw hex and ad hoc sizes everywhere), run
   SYSTEM path A first, then build on it.
2. Pick a direction. If none is given, infer from the product and say it in
   one line (for example "quiet, data-dense, zinc + one green accent").
   Load `taste/SKILL.md` to choose a preset only when direction is open.
3. Use the project's component system (Astryx skill, shadcn skill, or local).
4. Build, then run the craft passes that fit (section 4).
5. Verify in the browser with the `chrome-devtools` MCP at 390px and 1280px,
   check the console, then run the type check and build.

### LANDING: landing or marketing page from scratch
1. Load `landing-page/SKILL.md`. Run its **Part A** fully: intake questions,
   one offer to one audience to one action, section structure, layout choice,
   conversion and copy rules, SEO and AEO.
2. Use its **Part B** visual system together with section 1 above, applying
   the overrides in section 6.
3. Use `taste/` for direction, `gsap` for scroll and motion, and the reference
   library (section 5a of the base prompt, or the `reference-library.md` file
   it points to: feralui gradients, Book of Shapes, Free Faces,
   The Kitchen, Prompt Motion) for distinctive assets.
4. Ship requirements from Part B10 (meta and OG tags, 404, favicon, legal
   links, form validation, skip link, 390px check) are part of done.

### REVIEW: audit, critique, accessibility, motion review
1. Scope the target (files, route, or live URL). Open it in the browser via
   `chrome-devtools`: screenshot desktop and mobile, read console errors, and
   run a Lighthouse pass when performance or a11y is in question.
2. Run the checks:
   - The 20 slop patterns (section 2).
   - Core standards (section 1): spacing scale, type scale, contrast, states.
   - `impeccable/reference/critique.md` for hierarchy and UX;
     `impeccable/reference/audit.md` for systematic consistency;
     `impeccable/reference/harden.md` for edge cases (long strings, empty,
     error, slow network, i18n).
   - `web-design-guidelines/SKILL.md`: fetch the current Vercel guidelines and
     check against them.
   - Motion: `motion/review-animations/SKILL.md` with its `STANDARDS.md`.
3. Report in this format:
   1. **Risk**: Critical / High / Medium / Low, one line why.
   2. **Slop findings**: `file:line`, pattern number, replacement.
   3. **Accessibility and UX**: `file:line`, severity, fix.
   4. **Motion**: timing, easing, purpose, reduced-motion.
   5. **Top 3 fixes** in priority order, with a ready-to-apply snippet for #1.
   Approval is earned: say plainly when something is good, but default to
   finding the issues.

### FIX: bugs, de-slop, redesign, polish
1. **Diagnose** with the REVIEW checks, scoped to the target.
2. **Redesign** with section 1 and the right craft passes. For a whole
   existing site, load `taste/redesign-skill/SKILL.md` (audit, then targeted
   upgrades on the existing stack, never a rewrite).
3. **Execute surgically**: keep every prop type, handler, and data contract;
   change styling and structure, not behaviour, unless the bug is behaviour.
4. **Verify**: browser at 375px and 1280px, keyboard path, console clean,
   type check and build pass.
5. Common bug patterns with before and after code: `fix-patterns.md`.

### SYSTEM: design system and tokens, in code or in Figma
The foundation the other modes build on. Load `design-system/SKILL.md`; its
**Token reference** is the default token set whenever the project has none:
spacing `spacing/0` to `spacing/900` (0 to 96px), radius `radius/0` to
`radius/full`, 26 named text styles (Heading 1 to 6, Title 1 to 5, Body 1 to 6,
Button-lg/md/sm/Xsm, Caption 1 to 5) on the Tailwind type scale, and two-layer
colour (`Core Colors` palettes, then semantic `Color System` tokens with Light
and Dark modes). Brand hex values change; names, spacing, radius, and type
steps stay fixed.

**A. In code** (most common)
1. Read what exists first: Tailwind config or `@theme`, CSS variables, the
   shadcn `globals.css`, or the Astryx theme (`astryx theme list`,
   `astryx docs tokens`). Extend it; never fork a second system.
2. Map the token reference onto the stack: CSS custom properties for both
   colour layers, a Tailwind v4 `@theme` block (or `theme.extend`) for spacing,
   radius, and type, dark mode via `.dark` / `[data-theme]` overriding only
   the semantic layer, and text styles as utility classes or typed
   components (`<Text variant="body-3">`). For shadcn, map the semantic layer
   onto its variables (`--background`, `--foreground`, `--primary`...). For
   Astryx, author a theme with its CLI instead of raw variables.
3. Components bind to semantic tokens only, never to core palette values or
   raw hex.
4. Add a tokens or foundations page (a route or Storybook story) that renders
   every colour, space, radius, and text style from the live tokens, the code
   equivalent of the Figma Foundations frame.
5. Verify in the browser in light and dark, and check contrast.

**B. In Figma** (through the Figma MCP)
1. Follow the guide's workflow: check existing variables, styles, and
   components; create the `spacing`, `radius`, `Core Colors`, and
   `Color System` collections and the text styles; place a bound Foundations
   frame; build section by section with auto layout, binding everything;
   screenshot and fix after each section; run its checklist.
2. If the official Figma skills it names (`figma-use`, `figma-generate-design`,
   `figma-generate-library`) are not installed, rely on the Figma MCP's own
   tool descriptions for Plugin API rules.
3. The Figma MCP needs a login first (`/mcp`, then `plugin:design:figma`).

**C. Figma to code**
1. Read the design through the Figma MCP: its variables, text styles, and
   the frames to build.
2. Turn Figma variables and styles into code tokens (path A), keeping the
   same names, so the design and the code share one vocabulary.
3. Build the screens in BUILD mode against those tokens, then compare the
   browser screenshot with the Figma frame.

For landing pages in either medium, run LANDING Part A first.

---

## 4. Craft passes (`impeccable/reference/*.md`)

Load the one the task calls for; each is a focused procedure.

| Need | Pass |
|---|---|
| Too timid or flat | `bolder.md` |
| Too loud or busy | `quieter.md`, `distill.md` |
| Typography off | `typeset.md` |
| Colour flat or chaotic | `colorize.md` |
| Layout or alignment off | `layout.md`, `adapt.md` (responsive) |
| Final detail pass | `polish.md` |
| Needs personality | `delight.md`; ambitious effects: `overdrive.md` |
| Confusing UX or copy | `clarify.md`, `onboard.md` |
| Edge cases | `harden.md` |
| Slow | `optimize.md` |
| Motion | `animate.md`, then `motion/` |
| Extract a design system | `extract.md`, `document.md` |
| Brand vs product register | `brand.md` (marketing), `product.md` (app UI) |

`impeccable/SKILL.md` describes optional Node scripts (`context.mjs`, detector)
that are not bundled. Skip any step that needs them and use the reference
files directly. If the project has PRODUCT.md or DESIGN.md, read it first.

## 5. Sub-guide map

| Folder | What it is | Load when |
|---|---|---|
| `impeccable/` | Craft passes and absolute bans (pbakaus/impeccable) | Any build, review, or fix; pick a pass from section 4 |
| `motion/` | Emil Kowalski taste: `emil-design-eng`, `review-animations` (+ `STANDARDS.md`), `animation-vocabulary` | Deciding or reviewing motion; naming an effect |
| `taste/` | Direction router: main taste skill, redesign, soft/high-end, minimalist, brutalist, image-to-code, image-gen, stitch, brandkit | Choosing a look; redesigning an existing site; Stitch work |
| `ui-design/` | The fundamentals of designed vs developer-default UI | Quick polish, "why does this look off" |
| `web-design-guidelines/` | Vercel Web Interface Guidelines (fetched live) | Every REVIEW |
| `landing-page/` | Elaya's landing page system: strategy (Part A) + visual system (Part B) | Every landing or marketing page |
| `design-system/` | Elaya's token system (spacing, radius, text styles, two-layer colour with Light/Dark) plus the Figma workflow | SYSTEM mode; any time a project needs tokens, a theme, or text styles; any Figma work |
| `fix-patterns.md` | Before and after code for common UI bugs | FIX mode |

---

## 6. Resolved conflicts between sub-guides

| Topic | Sub-guide says | Decision |
|---|---|---|
| Scope | `landing-page` claims all web UI and that it wins | Applies to landing and marketing pages; app UI follows section 1 and the project's system |
| Hero heading | `landing-page` B5: white-to-grey gradient text | Solid text by default (slop rule 2). Offer the neutral fade only if the user wants it |
| Scroll reveals | `landing-page` B7: every section rises and fades in | Not by default (slop rule 15). Reveal only where it explains or sequences something |
| Tagline section | `landing-page` B11 and `design-system`: mandatory word-by-word reveal | Optional. Suggest it when the page has a strong benefit statement; use the GSAP skill or IntersectionObserver as B11 describes |
| Navigation | `landing-page` B7: translucent floating bar with blur | Allowed for the nav bar only with a high-opacity surface; never glass cards (slop rule 7) |
| Fonts | `landing-page`: only Geist, Manrope, Geist Mono, Poppins; never Inter | Those are safe defaults, not a whitelist; distinctive faces from Free Faces are welcome. Inter only with real hierarchy |
| Hyphens | `landing-page` and `design-system`: no hyphens at all in copy | Ban em dashes, double hyphens, and hyphens used as dashes. Normal compound words ("real-time") are fine |
| Durations | `landing-page`: 500ms layout, at least 200ms hover; `motion`: snappier | Use the ranges in section 1 Motion |
| Icons | `landing-page`: Phosphor, Solar, Iconamoon; never Material | Follow the project's icon set; otherwise prefer those three. Lucide is fine without overload |
| Hero heading periods | `design-system`: no periods in Heading 1 | Keep as a style preference for marketing heroes |

---

## 7. Definition of done (every mode)

- [ ] Zero slop patterns, or each exception was requested.
- [ ] Spacing, type, and colour all resolve to the scale and tokens
      (semantic tokens in components, never raw hex).
- [ ] All states present; keyboard path works; contrast passes.
- [ ] Looked at in the browser at mobile and desktop width; console clean.
- [ ] Type check and build pass; props and contracts unchanged in fixes.
- [ ] Fonts and assets checked for licence.
- [ ] One line naming the direction or the key decision.

## Credits and upstream

- `impeccable/`: https://github.com/pbakaus/impeccable (Apache 2.0)
- `motion/`: Emil Kowalski's design engineering material
- `taste/`: the taste-skill project
- `web-design-guidelines/`: Vercel
- `landing-page/`, `design-system/`: https://github.com/elayadesign/ai-design-skills
  (MIT, Elaya). Update by re-downloading `skills/landing-page-design/SKILL.md`
  into `landing-page/` and `skills/figma-designer/SKILL.md` into
  `design-system/`, then re-add the library note at the top.
