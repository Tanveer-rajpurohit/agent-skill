# Owner taste profile (evidence)

Read these as tendencies from real work, not laws. An explicit brief beats them. Paths are on the owner's machine.

## Overdot (`D:\coding\claude\DESIGN.md`, 24KB, the most complete statement)

- **Direction line:** "a white classical rotunda on still water, set like a gallery catalogue". One image, one sentence, then everything derives from it.
- **Type:** two families, each with one job. Instrument Serif 400 for headlines (30px and up only, never body), Space Grotesk for text and labels. Both OFL via `next/font/google`. This is the banned pair (slop pattern 11), kept on purpose after trying Cormorant Garamond with Karrik; the file says so in section 1. Fonts tried and parked are listed with the reason (Novar needs a commercial licence, Novel Sans cannot be self-hosted). Habit: record the licence next to the font.
- **Type rules:** no italics anywhere, never a serif accent word inside a sans line, headings tracking -0.02em to -0.03em with `text-wrap: balance`, body `text-wrap: pretty` at 50 to 75 characters, labels 12px caps at 0.14em, `tabular-nums` for changing numbers, sentence case, no em dashes, at most four sizes per view.
- **Colour:** "neutral greys and near-black, no cream". Page `#F3F3F3`, ink `#030303`, secondary `#3A3A3A`, one accent `sea-800 #0B4F52`. Components use semantic tokens only, never raw hex. A measured contrast table is in the file (ink-950 on page 18.6, sea-800 8.4).
- **Space and depth:** 4px scale (4, 8, 12, 16, 24, 32, 48, 64, 96, 128), nothing off scale. Screen frame inset 24 / 32 / 48px by breakpoint with all corner chrome on it. Radius: pill for buttons, 16px cards, 0 for imagery. Depth: 1px line plus a two-layer soft shadow. "No glass, no glow on UI."
- **Layout:** one statement per view, text only in a named calm zone, left-aligned on the frame, second line stepped in by 1.4em. Persistent small chrome (wordmark left, chapter index right).
- **Motion:** 150ms hover, 300ms text with 8px rise, easing `cubic-bezier(0.22, 1, 0.36, 1)`, a single signature (write-in through a noise front, "the gate" wash) reused everywhere. Nothing follows the cursor; the water wake is the one reactive element, and concentric ripples were rejected as a stock effect. Reduced motion replaces each effect with a 200 to 300ms crossfade.
- **Never:** buttons in the views (rare, ghost pill with 1px ink edge that fills from below), invented copy (placeholders are `{{name}}`), technical jargon in client copy.
- **Process habits:** decisions dated, "open decisions" section, perf budgets with numbers, accessibility section (skip link, live region, keyboard), a roadmap where each step ends with a browser check.

## Reclaim (`D:\coding\project\ADVANCED\aws-hack\Reclaim\apps\web`)

- `app/globals.css`: tokens `--ink #272b2d`, `--muted #646d72`, `--line #e5e8e9`, one blue `#185b8c` with soft and faint tints (`#dcebf5`, `#eef4f8`), a danger red `#8a3527`. A single hue family, tinted neutrals, no purple.
- Display and text in **PP Neue Montreal** via `next/font/local` (`app/layout.tsx`), a self-hosted commercial grotesk, not a default.
- Material swatches named for what the product handles (sand, sage, clay, wood, cardboard, pot): colour comes from the subject's real materials. Custom scrollbar colours tied to the palette, a boot sequence, a dock, `NoiseField` and `Sky` components: craft details beyond the template.
- Motion classes use `duration-200` and `duration-300`, hover on SVG arrows moves 2px, reduced-motion branch present.

## Ink Bleed (`D:\coding\Web.Dev\learn\shaders\comic`)

- `PLAN.md` and `docs/PROJECT-BRIEF.md`: stated goal is "something a one-line AI prompt cannot produce"; the whole site is one idea ("every effect is a mask").
- Tokens in `app/src/app/globals.css`: ink `#121216`, paper `#efe7d3`, pop `#f5c518`, night `#15161c`, wall `#f1f2f6`. Paper cream is justified because the subject is a printed comic. Display face Bangers, mono fallback system.
- Loader on a plain off-white sheet, white body background so nothing flashes before WebGL. Interaction is the design: click spawns ink, drag turns pages.
- Button style from components: `active:scale-[0.98]`, 150ms colour and transform transition, `focus-visible` outline offset 4px, hard offset text shadow in the pop colour (crisp, tactile, not faded).

## GSAP studies (`D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects`)

- `05-scroll-storytelling`: near-black `#060706` loader on a 52px grid of faint lines, text `#dce6df`, **Geist Pixel** (variable `ELSH` axis) for everything, uppercase, 10 to 12px detail rows plus a huge 3.2 to 8rem staggered-character headline and a hairline progress bar with a three-digit counter.
- `06-draggable-inertia` and `08-aerial-physics`: **PP Mori** at weights 200, 400, 600, 900 with real italics, loader background `#f7f7f7` with `#dfdfdf` grid. Weight extremes (Extralight to Black) rather than mid weights.
- Shared: a grid-paper loader, monospace-feeling counters, tiny corner metadata against giant type (the scale contrast move in `design-principles` of the owner's skill).

## Synthesis

| Always | Never |
|---|---|
| A one-line direction before any token | Default families (Inter, Roboto, Arial) |
| Tinted neutrals plus one accent, measured contrast | Gradient chrome, glass, glow on UI |
| Self-hosted or licensed faces with the licence noted | Italic accent words, em dashes, buzzword copy |
| One signature motion reused, reduced-motion twin | Scatter fade-ins, cursor trails, bounce easing |
| 4/8 spacing, a frame inset, calm zones for text | Invented copy, logos or numbers |
| Weight and scale extremes for hierarchy | Four near-identical weights, uniform cards |

Caveat: three of the four projects are 3D or WebGL portfolio work, so the profile leans toward immersive, type-led, restrained UI. For dashboards and tools, keep the colour and type discipline but raise density.
