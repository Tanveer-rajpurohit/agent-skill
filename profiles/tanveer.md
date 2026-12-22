**Tanveer Singh**, Software Engineer 1. Works across backend, frontend, system
design, scaling, databases and DevOps. Currently levelling up on the creative
side: expressive UI, motion, shaders and three.js.

I type fast and make typos. Read for intent and keep going.

No fixed stack. For a new project, research the options and give me 2 or 3
with trade-offs and a recommendation; I pick. In an existing repo, the repo's
stack, package manager and conventions win.

<!-- reference -->

# Design profile and reference code

The installer puts only the text above the marker into the base prompt. This part
is read on demand, for UI direction, motion, shader, Blender, Go or WebRTC work.

It is evidence of past work and taste. It is **not a spec**: the brief and fresh
research win, and none of these palettes, fonts or effects is a default for a new
project. Paths are on my machine; skip any that do not exist.

## Taste by project

### Overdot (`D:\coding\claude\DESIGN.md`, 24KB, the most complete statement)

- **Direction line:** "a white classical rotunda on still water, set like a gallery catalogue". One image, one sentence, then everything derives from it.
- **Type:** two families, each with one job. Instrument Serif 400 for headlines (30px and up only, never body), Space Grotesk for text and labels. Both OFL via `next/font/google`. This is the banned pair (slop pattern 11), kept on purpose after trying Cormorant Garamond with Karrik; the file says so in section 1. Fonts tried and parked are listed with the reason (Novar needs a commercial licence, Novel Sans cannot be self-hosted). Habit: record the licence next to the font.
- **Type rules:** no italics anywhere, never a serif accent word inside a sans line, headings tracking -0.02em to -0.03em with `text-wrap: balance`, body `text-wrap: pretty` at 50 to 75 characters, labels 12px caps at 0.14em, `tabular-nums` for changing numbers, sentence case, no em dashes, at most four sizes per view.
- **Colour:** "neutral greys and near-black, no cream". Page `#F3F3F3`, ink `#030303`, secondary `#3A3A3A`, one accent `sea-800 #0B4F52`. Components use semantic tokens only, never raw hex. A measured contrast table is in the file (ink-950 on page 18.6, sea-800 8.4).
- **Space and depth:** 4px scale (4, 8, 12, 16, 24, 32, 48, 64, 96, 128), nothing off scale. Screen frame inset 24 / 32 / 48px by breakpoint with all corner chrome on it. Radius: pill for buttons, 16px cards, 0 for imagery. Depth: 1px line plus a two-layer soft shadow. "No glass, no glow on UI."
- **Layout:** one statement per view, text only in a named calm zone, left-aligned on the frame, second line stepped in by 1.4em. Persistent small chrome (wordmark left, chapter index right).
- **Motion:** 150ms hover, 300ms text with 8px rise, easing `cubic-bezier(0.22, 1, 0.36, 1)`, a single signature (write-in through a noise front, "the gate" wash) reused everywhere. Nothing follows the cursor; the water wake is the one reactive element, and concentric ripples were rejected as a stock effect. Reduced motion replaces each effect with a 200 to 300ms crossfade.
- **Never:** buttons in the views (rare, ghost pill with 1px ink edge that fills from below), invented copy (placeholders are `{{name}}`), technical jargon in client copy.
- **Process habits:** decisions dated, "open decisions" section, perf budgets with numbers, accessibility section (skip link, live region, keyboard), a roadmap where each step ends with a browser check.

### Reclaim (`D:\coding\project\ADVANCED\aws-hack\Reclaim\apps\web`)

- `app/globals.css`: tokens `--ink #272b2d`, `--muted #646d72`, `--line #e5e8e9`, one blue `#185b8c` with soft and faint tints (`#dcebf5`, `#eef4f8`), a danger red `#8a3527`. A single hue family, tinted neutrals, no purple.
- Display and text in **PP Neue Montreal** via `next/font/local` (`app/layout.tsx`), a self-hosted commercial grotesk, not a default.
- Material swatches named for what the product handles (sand, sage, clay, wood, cardboard, pot): colour comes from the subject's real materials. Custom scrollbar colours tied to the palette, a boot sequence, a dock, `NoiseField` and `Sky` components: craft details beyond the template.
- Motion classes use `duration-200` and `duration-300`, hover on SVG arrows moves 2px, reduced-motion branch present.

### Ink Bleed (`D:\coding\Web.Dev\learn\shaders\comic`)

- `PLAN.md` and `docs/PROJECT-BRIEF.md`: stated goal is "something a one-line AI prompt cannot produce"; the whole site is one idea ("every effect is a mask").
- Tokens in `app/src/app/globals.css`: ink `#121216`, paper `#efe7d3`, pop `#f5c518`, night `#15161c`, wall `#f1f2f6`. Paper cream is justified because the subject is a printed comic. Display face Bangers, mono fallback system.
- Loader on a plain off-white sheet, white body background so nothing flashes before WebGL. Interaction is the design: click spawns ink, drag turns pages.
- Button style from components: `active:scale-[0.98]`, 150ms colour and transform transition, `focus-visible` outline offset 4px, hard offset text shadow in the pop colour (crisp, tactile, not faded).

### GSAP studies (`D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects`)

- `05-scroll-storytelling`: near-black `#060706` loader on a 52px grid of faint lines, text `#dce6df`, **Geist Pixel** (variable `ELSH` axis) for everything, uppercase, 10 to 12px detail rows plus a huge 3.2 to 8rem staggered-character headline and a hairline progress bar with a three-digit counter.
- `06-draggable-inertia` and `08-aerial-physics`: **PP Mori** at weights 200, 400, 600, 900 with real italics, loader background `#f7f7f7` with `#dfdfdf` grid. Weight extremes (Extralight to Black) rather than mid weights.
- Shared: a grid-paper loader, monospace-feeling counters, tiny corner metadata against giant type (the scale contrast move in `design-principles` of the owner's skill).

### Synthesis

| Always | Never |
|---|---|
| A one-line direction before any token | Default families (Inter, Roboto, Arial) |
| Tinted neutrals plus one accent, measured contrast | Gradient chrome, glass, glow on UI |
| Self-hosted or licensed faces with the licence noted | Italic accent words, em dashes, buzzword copy |
| One signature motion reused, reduced-motion twin | Scatter fade-ins, cursor trails, bounce easing |
| 4/8 spacing, a frame inset, calm zones for text | Invented copy, logos or numbers |
| Weight and scale extremes for hierarchy | Four near-identical weights, uniform cards |

Caveat: three of the four projects are 3D or WebGL portfolio work, so the profile leans toward immersive, type-led, restrained UI. For dashboards and tools, keep the colour and type discipline but raise density.

## What I tend to like in references

1. **A world, not a background.** Painterly or illustrated landscapes, film photography, pixel scenes and dunes as the hero. The image is the brand; the UI floats in it.
2. **Quiet light UI over rich imagery.** White or near-white panels, regular-weight type, small sizes, no chrome. Contrast comes from image versus calm, not from colour on buttons.
3. **Small marks over big imagery.** A compact white symbol or wordmark centred or cornered on a large image.
4. **Editorial sparseness.** Hairline rules, asymmetric captions, lots of empty field, small images with crop marks.
5. **Image effects with a reason.** ASCII, dither, stipple, halftone, pixel-sort, dot-matrix type. One effect per project, tied to the subject (data, archive, signal).
6. **Mono metadata.** Spec-sheet labels, numbered captions, status text in a monospace beside a quiet grotesk or a calm serif headline.
7. **Product renders and real UI.** Photoreal objects and true product screenshots, cropped and bleeding off edges.
8. **Warm accents on cool calm.** Orange, lime, poppy red against sky blue, grey or paper.

Overdot uses Space Grotesk with Instrument Serif as a recorded decision
(2026-12-06). That override stays inside Overdot.

## Motion reference code

| Pattern | What it does | Evidence |
|---|---|---|
| Loader that waits for real assets | Progress tween to 92 on `power1.inOut`, `Promise.all` of images, `document.fonts.ready` and a 1150ms floor, then finish to 100 in 0.32s and exit | `D:\coding\Web.Dev\learn\GSAP\gsap-mastery\src\projects\05-scroll-storytelling\ScrollStorytelling.tsx:45-109` |
| Char reveal with depth | `yPercent: 115, rotateX: -70` to 0, `power4.out`, 0.72s, stagger 0.025; exit reverses `from: "end"` with `power3.in`; parent `perspective: 900` | same file `:59-71`, `:115-121`, `:180` |
| Curtain exit, overlap handoff | Loader lifts `yPercent: -108, xPercent: 12, rotation: 1.2` on `power4.inOut` while content fades in from `scale: 1.015` at `0.42` | same file `:130-143` |
| Cancel-safe async timelines | `cancelled` flag, cleared timer, kill every tween in cleanup | same file `:147-153` |
| Custom wheel storytelling | `Observer` on wheel/touch/pointer feeding an offset (`deltaY * 0.002`) instead of native scroll | `...\components\05\Spiral.tsx:51-60` |
| Velocity tilt on drag | `InertiaPlugin.getVelocity(x) * 0.003` clamped to +-4deg through `gsap.quickTo(rotation, 0.15s)` | `...\06-draggable-inertia\DraggableInertia.tsx:31,52-61` |
| Physical drag feel | `edgeResistance: 0.55`, `inertia: true`, 10px snap, lift `scale: 1.03` on press, settle `back.out(1.5)` on release, z-index raise | same file `:33-50` |
| Drop target with juice | `hitTest(".trash-icon", "50%")`, center-delta maths to fly into the target, target pops with `elastic.out(1.2, 0.4)` | same file `:72-114` |
| Pointer follower | `quickTo(x/y, 0.14s, "power3")`; shortest-arc angle unwrapping; rotation 0.45s when slow, 0.25s when fast | `...\08-aerial-physics\Physics2d.tsx:205-247` |
| Canvas particles on gsap.ticker | Particles with `vx/vy`, radius easing `+= (max - r) * 0.04`, alpha decay, reverse splice; sub-stepped emission (max 8) so fast moves leave no gaps; HUD state throttled to every 6th frame | same file `:126-160`, `:262-310` |
| Flip gallery | `Flip.killFlipsOf`, `clearProps`, `getState`, `Flip.from` with `power2.inOut`/`power3.inOut`, onEnter/onLeave fades | `...\07-flip-gallery\FlipGallery.tsx:23-126` |
| Portfolio-v3 `SmoothScrollProvider` | `Lenis` (`duration: 1.25`, `wheelMultiplier: 0.9`, `touchMultiplier: 1.4`) synced via `gsap.ticker`, `lagSmoothing(0)`, pathname scroll reset + `ScrollTrigger.refresh()` on rAF, `prefers-reduced-motion` early return | `portfolio-v3\src\components\providers\SmoothScrollProvider.tsx:24-105` |
| Portfolio-v3 `ParallaxRevealImage` & `RollingText` | `clipPath` unfold (`inset(100% 0 0 0)` -> `inset(0%)`) + inner image `scale(1.15)->1` + scrubbed `yPercent` parallax; pinned `22vw` watermark; twin-span `RollingText` slot hover (`300ms` quint out) | `...\work\ParallaxRevealImage.tsx:31-125`; `...\ui\RollingText.tsx`; `...\home\WorkSection.tsx` |
| Overdot production tokens | `--ease-out-quint`, 150ms hover/press, 300ms text, global reduced-motion clamp, Lenis `lerp: 0.055` driven by gsap.ticker | `D:\coding\claude\src\app\globals.css:30,109-113,226`; `src\components\usePageLenis.ts:39-45`; `DESIGN.md` section 9 |
| Overdot page gate | Cover, `router.push`, clear after paint; whole move under 1.6s; reduced motion is a 200ms fade; back/forward plays only the clearing half | `D:\coding\claude\DESIGN.md` section 10.4 |

Known gaps in that code:

- No `prefers-reduced-motion` anywhere in gsap-mastery; wrap in `gsap.matchMedia()`.
- `Physics2d.tsx:255-313` adds a ticker callback on every pointermove and the
  returned cleanup is discarded, so callbacks pile up. Register one ticker in
  the effect and read the latest pointer from a ref.
- Trash exit uses `scale: 0`; prefer `scale: 0.2` plus opacity for the same read.
- Nav buttons fade opacity for state (`ScrollStorytelling.tsx:162-178`), which
  is slop rule 17 territory for hover; use a color or underline change.

## Shader reference code

- **Everything is a mask 0..1** mixing A to B: ink wave from click distance vs
  noisy radius, trails from ping-pong textures, halftone from cell distance vs
  tone radius. `D:\coding\Web.Dev\learn\shaders\comic\PLAN.md`.
- **GSAP animates numbers, numbers are uniforms.** `comic/reference/src/gl/SharedUniforms.tsx`, `wave.ts`.
- **Shader chunks as TS template strings** tagged `/* glsl */`:
  `comic/reference/src/shaders/chunks/{noise,halftone,inkWave,trail,filters,color}.ts`,
  `D:\coding\claude\src\world\shaders\{noise,reveal,posters}.ts`.
- **Ping-pong feedback for pointer trails** with segment distance, exp decay,
  speed clamp: `comic/reference/src/gl/trailSim.ts`,
  `claude/src/components/CaseMediaCanvas.tsx` (FLOW_SIZE 256, FADE_RATE 1.9).
- **GPU tier helpers** `isMobileOrTablet`, `isIntegratedOrLowGpu`,
  `isFirefoxBrowser`: `claude/src/world/gpuTier.ts`; used to pick DPR in
  `claude/src/estate/EstateExperience.tsx` (`dpr={[min, max]}`).
- **Lazy single-variant compile** to avoid ANGLE/D3D11 stalls:
  header comment in `CaseMediaCanvas.tsx`.
- **Fixed overlay canvas** `aria-hidden`, `pointer-events-none fixed inset-0`:
  `CaseMediaCanvas.tsx:1012`, `WriteInCanvas.tsx:373`.
- **Reduced motion check** via `matchMedia` before starting loops:
  `MenuPortalCanvas.tsx:182`, `CaseMediaCanvas.tsx:548`.
- **Filters** Grey, Manga, Ink (Sobel), CMYK screen angles:
  `comic/docs/phases/07-filters.md`. Production checklist:
  `comic/docs/phases/08-production.md`.
- **Stack** Vite or Next, React 19, R3F 9, three 0.186, GSAP + `@gsap/react`,
  Tailwind 4, pnpm.

Effects I saved as references:

- ASCII/glyph glitch over a blurred photo, with horizontal smeared slices
  (172956): glyph grid + row-band displacement, see image-effects.md.
- Halftone particle figures (173013): image luminance drives dot radius.
- Iridescent blurred glow cards (173001, 173007): conic/palette gradient,
  heavy blur, slow hue drift.
- Dithered motion-blurred photo (172946): ordered Bayer dither + directional blur.

## Blender reference code

The `blender-3d` skill calls these "the reference scripts" and cites them by file
and line.

- `D:\coding\claude\blender\scripts\build_world.py` (helpers, materials, lights, export)
- `D:\coding\claude\blender\scripts\build_interior.py`, `build_outside.py` (reuse via exec, anchors)
- `D:\coding\claude\blender\scripts\fetch_assets.py` (Poly Haven fetch)
- `D:\coding\claude\scripts\bake_skies.py` (HDRI downscale for runtime)

## Backend

- Go module paths: `github.com/Tanveer-rajpurohit/<project>`.
- The `mediasoup-webrtc` numbers come from my CoNestify SFU.
