# Slop rules

Slop is a choice made because it is the statistical default, not because the subject needs it. Each item is allowed only as a named, justified decision. Detectors are for `rg` (ripgrep) over `src/` and `app/`. A hit is a prompt to look, not proof.

## The owner's 20 banned patterns

| # | Pattern | Detector |
|---|---|---|
| 1 | Purple-to-blue gradient backgrounds or accents | `rg -n "from-(indigo\|violet\|purple\|blue)-\d+.*to-(indigo\|violet\|purple\|blue)"` and `rg -in "linear-gradient\(.*(#6366f1\|#8b5cf6\|#a855f7\|#3b82f6)"` |
| 2 | Gradient hero text | `rg -n "bg-clip-text\|text-transparent\|background-clip:\s*text"` |
| 3 | Floating pill above the headline | `rg -n "rounded-full.*(border\|bg-).*(New\|AI-?powered\|Introducing)"` then look above each `<h1>` |
| 4 | Three icon boxes in a row | `rg -n "grid-cols-3"` near icon components; look for three identical cards |
| 5 | Emojis in headings | `rg -nP "<h[1-6][^>]*>[^<]*[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]"` |
| 6 | Coloured left-border accent cards | `rg -n "border-l-4\|border-left:\s*[3-9]px"` |
| 7 | Glassmorphism | `rg -n "backdrop-blur\|backdrop-filter"` |
| 8 | Untouched shadcn defaults | compare `components/ui/*` with the registry; `rg -n "--radius:\s*0\.5rem"` and default `neutral` or `slate` base unchanged |
| 9 | Lucide icon overload | `rg -c "from \"lucide-react\"" src` and count icons per section |
| 10 | Default Inter everywhere | `rg -in "font-family:.*inter\|from \"next/font/google\".*Inter\|Inter\(" ` |
| 11 | Space Grotesk plus Instrument Serif | `rg -in "Space_Grotesk\|Space Grotesk\|Instrument_Serif\|Instrument Serif"` (project override allowed if recorded in DESIGN.md) |
| 12 | Serif italic accent word | `rg -n "<(em\|i)>"` inside headings; `rg -n "italic" ` next to `font-serif` |
| 13 | Em dashes in marketing copy | `rg -n "—\| -- " content src/content` |
| 14 | Buzzwords | `rg -in "seamless\|elevate\|supercharge\|unleash\|effortless\|next-gen\|cutting-edge\|revolutionary\|empower\|streamline"` |
| 15 | Heavy section fade-in on scroll | `rg -n "whileInView\|ScrollTrigger.*opacity\|data-aos\|animate-fade"` on every section |
| 16 | Cursor-following glow or trails | `rg -n "mousemove.*(glow\|trail\|follow)\|cursor-glow\|pointermove.*style"` |
| 17 | Opacity-fade hover buttons | `rg -n "hover:opacity-\|hover:bg-.*/\d\d"` on buttons |
| 18 | Low-contrast dark mode | run `scripts/contrast.py` on every text and surface pair; fail under 4.5:1 |
| 19 | Arbitrary spacing | `rg -n "\b(7\|13\|22\|18\|26\|34)px\b\|\[(7\|13\|22)px\]"` and off-scale `p-[`, `m-[`, `gap-[` values |
| 20 | Grain or noise overlay everywhere | `rg -n "feTurbulence\|noise\.(png\|svg)\|grain"` on `body::before` or full-page fixed layers |

## Extra tells (Anthropic frontend-design, web craft, and owner calibration list)

Typography and chrome: tracked ALL-CAPS eyebrow above every heading (`rg -n "tracking-(widest\|\[0\.\d+em\])" | rg uppercase`); **pill-itis / badge fatigue** (`rounded-full` sprayed above headings, on dates, status tags, card labels, nav items, and stacked tag rows — restrict pills to primary buttons or 1 control group; use borderless text or `4px` micro tags elsewhere); accenting one word in a headline; numbered `01 / 02 / 03` on non-sequences (`rg -n "\b0[1-9]\b" `); meta strings joined with middle dots (`rg -n " · "`); monospace for small labels with no code; arrow glyph appended to every link (`rg -n "→\|ArrowRight"`).

Palette and section rhythm: **checkerboard alternating white/black backgrounds** flipping light -> dark -> light -> dark section-by-section (hold ONE coherent canvas ground across ~80% of the page; allow at most 1 to 2 deliberate contrast/accent bands total); warm cream + generic `#D97757` terracotta SaaS template; near-black plus neon green/purple; timid five-grey dashboard shells.

Layout, motion, and browser polish: **dead static frontends with zero GSAP scroll reveals or tactile micro-interactions** (slop Rule 15 bans lazy clone fade-ups, NEVER alive GSAP `ParallaxRevealImage`, `SplitText`, Lenis smooth scroll, or `ScrollTrigger` sequences); **unpolished OS chrome** (default blue `::selection`, chunky unstyled browser scrollbars, unstyled native white OS `<select>` menus on themed UIs); identical rounded cards with `shadow-(md|lg)`; centered hero + 2 buttons + screenshot; defensive developer grey-box bloat on consumer landings.

## Earned Craft vs False-Positive Slop

Never retreat into boring flat boxes just to avoid a regex hit. These devices are **explicitly allowed** when justified by the subject and reference archetype:
- **Single frosted pill nav** (`backdrop-filter: blur(8px)` on a high-opacity pill over a full-bleed hero image) -> clean; glassmorphism *cards* remain banned.
- **Sequential numbering (`01`, `02`, `03`)** on genuine ordered process steps, severity tiers (`Calm / Moderate / Rough`), or specimen indices.
- **Warm paper (`#f9f7f2`) or gallery white (`#FFFFFF` / `#000000`)** paired with authoritative typography scale (`64px+` headings, macro `140px+` section spacing, giant cropped wordmark footers) and real imagery/artwork.
- **Deliberate scroll choreography**: Hero line stagger reveal, subtle canvas/photo parallax (`scrub: true`), hairline rule draws, and single-moment reveals (never blanket `whileInView` fade-up on every identical grid card).

Motion: fade-and-slide-up on every section; bounce or elastic easing (`rg -n "bounce\|elastic\|back\.out"`); animating width, height, margin (`rg -n "transition-all"`); marquee ticker as filler.

Copy: weightless slogans ("Build faster. Ship smarter."); invented testimonials, numbers, logos; `Lorem ipsum`, `John Doe`, `Acme` left in (`rg -in "lorem\|john doe\|acme"`); "Something went wrong" with no next step.

Craft: only the happy path designed; no visible focus (`rg -n "outline-none"` without a `focus-visible` partner); no `prefers-reduced-motion` handling (`rg -L "prefers-reduced-motion"` over CSS); boilerplate meta description, missing OG image and alt text; CSS specificity fights cancelling section padding.

Imagery: glossy 3D blobs and chrome spheres, floating angled screenshot with glow, corporate-Memphis illustration, stock people, mixed icon or photo grading on one page.

## unslop-derived tells (CC BY 4.0)

Adapted from Damir Sokolovsky, heydamir/unslop (https://github.com/heydamir/unslop), licensed CC BY 4.0. The categories used here: purple gradients, glows, emoji labels, shouty copy (ALL CAPS and exclamation marks), uneven spacing. The detectors above for patterns 1, 5, 19 and the glow check (`rg -n "box-shadow:.*0 0 \d+px\|drop-shadow\|shadow-\[0_0"`) are this skill's own wording of those categories; credit is kept for the source.

## Five-minute check before delivering

1. **Swap test.** Replace the brand name with a rival's. If nothing else must change, it is generic.
2. **Squint test.** One thing still stands out.
3. **Grayscale test.** Hierarchy survives without colour.
4. **Subject test.** Name one visual choice that exists because of this subject.
5. **Font test.** Not on the ban list, not last project's pairing.
6. **Palette test.** Not a banned combination; any cream or dark has a one-line reason.
7. **Copy test.** Read every headline aloud; delete lines that fit any site. Zero em dashes, zero buzzwords.
8. **State test.** Empty, error, loading, long-text, 360px.
9. **Motion test.** One signature moment, reduced-motion twin present.
10. **Grep test.** Run the detectors above; justify or fix each hit.

When a reference image uses a banned device, it was the idea of that design. Borrow the reasoning, not the device.
