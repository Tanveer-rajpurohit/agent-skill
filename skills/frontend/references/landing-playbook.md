# Landing page playbook (strategy, copy, SEO, ship)

Harmonized from landing-page conversion rules (`landing-page` + `cro` + `design-direction`). For visual rhythm and layout patterns from real captures, also read `../design-direction/references/landing-anatomy.md`. For copy/positioning rigor, read `../design-direction/references/brand-positioning-copy.md`.

## 1. One intent

A landing page is not a multi-intent portal. It wins one conversion path:
**one offer -> one audience -> one primary action.**

Before writing markup, confirm (or state a 1-line assumption if missing):
- **Primary action & offer**: exact verb + outcome (`Start free trial`, `Book a demo`, `Install CLI`), never `Submit` or `Learn more`.
- **Audience & top 3 objections**: who lands, traffic source (ads/search/social/email), and what stops them from acting.
- **Real proof**: logos, numbers, live product UI, screenshots, or guarantees. Never invent metrics, logos, or testimonials (mark missing facts `{{metric}}`).

## 2. Layout archetypes & studio moves

Always open at least 2 captures in `../design-direction/assets/references/web/` + read `../design-direction/references/landing-anatomy.md` before coding, and pick the hero track that matches the brief:

- **Track A. Atmospheric / World-First (Consumer, Outdoors, Brand, Craft)**: Visitor must *feel* a setting before reading ("ocean at 6am", calm, place). Hero = full-bleed photography or halftone/shader world + clean nav (bordered pill or single floating frosted nav pill over photography) + large 2-line headline (`64-88px`) + 1 short subhead. **Zero KPI cards, coordinate strips, or multi-column tickers inside the hero.** Drop the live product/forecast card directly below the hero.
- **Track B. Product-in-World (SaaS / B2B / Devtools)**: Left outcome headline + subhead + primary/secondary CTAs + oversized product UI window inside the world (`landing-agentwork.webp`, `landing-solidroad.webp`).
- **Track C. Minimal Conversion / Comparison**: Waitlist, single download, or `X vs Y` evaluation intent.

### Five moves that elevate a landing above grey CSS boxes

1. **Generate & weave world assets**: Use `image-generator` subagent / `feralui` / `blender-3d` to place cohesive photography, halftone ocean/terrain plates, and `mix-blend-mode: multiply` spot ink sketches into hero, essay prose, split panels, card headers, and footer.
2. **Dissolving full-bleed bands (`painted-coast-footer` pattern)**: Run a `500-600px` dark sea/landscape plate full-bleed behind section headers and fade its bottom edge smoothly into the paper ground (`linear-gradient(..., rgba(..., 0.32) 65%, var(--surface) 100%)`) behind sharp bordered cards.
3. **Macro breathing rhythm**: Give quiet editorial essays, live forecast islands (`max-w-[820px-1120px]`), and FAQ sections `140px-240px` of air (`py-24 lg:py-40`) so scale contrast and silence do real work.
4. **Live device/UI bridge**: Show real interactive product UI inside a phone frame bridging pricing cards, or inside a dark halftone forecast card, instead of padding the page with extra B2B feature/comparison tables.
5. **Monumental footer close**: Return to the dark hero world (`#05141f` / `#000`) and finish with a giant bottom-cropped display wordmark (`140-260px` or `18-24vw`, tight negative tracking `-0.04em` to `-0.05em`).

Build section by section on **one continuous dominant ground** (allow at most 1 to 2 intentional primary/secondary brand or contrast bands total; never flip white/black/white/black every section, and never dump uniform `py-16 border-b` stripes):
1. **Hero**: Track A (world + headline + subline) or Track B (headline + CTA + product-in-world).
2. **Statement or Editorial Essay**: calm human voice with `SplitText` or word-opacity scroll reveal, staying on the continuous ground.
3. **Interactive Forecast / Product Proof**: crisp card (`ParallaxRevealImage` clipPath + parallax photo or themed interactive controls using custom styled dropdowns/popovers, never raw `<select>`) showing real domain numbers.
4. **Audience & Capabilities**: 50/50 edge-bleeding photo split, pinned subtle `22vw` watermark + `01/02/03` bordered progression rows, or visual feature rows (zero pill-confetti grids or sterile Lucide boxes).
5. **Pricing**: 2 clean plans crowned with halftone/brand imagery or bridged by a real mobile app frame.
6. **FAQ & Footer**: 5-8 sharp objections (title-left/accordion-right or clean 3-col grid), closing cleanly into the footer wordmark on the unified ground.

## 3. Rules harmonized with core standards

- **Headings**: solid high-contrast text (no gradient hero text); `text-wrap: balance`; no trailing periods on hero H1; no italics for accent words.
- **Browser Chrome & Micro-Interactions**: include `SmoothScrollProvider` (`Lenis` + `gsap.ticker`), themed `::selection`, custom `5-6px` scrollbar with `@media (forced-colors: active)`, and tactile hover/active states (`RollingText` or crisp border/translate shifts).
- **Motion**: content renders immediately on load (never blanket `whileInView` fade-ins on every section); bake at least 2 real GSAP moments (`ParallaxRevealImage` unfold + scrub, pinned watermark/counter, or `SplitText` hero/statement choreography), keeping reduced-motion static fallbacks intact.
- **Navigation**: clean single bar; if blurred over hero imagery, keep high-opacity surface (`rgba`), never glass cards elsewhere.
- **Copy**: active voice, sentence case, zero em dashes (`—` / ` -- `), zero buzzwords (`seamless`, `elevate`, `supercharge`, `unleash`, `effortless`). Every claim must pass the supportability check.
- **Icons**: one consistent set (Phosphor, Solar, Iconamoon, or Lucide sparingly without bullet overload), uniform stroke weight.

## 4. SEO, AEO & ship gate

- **Indexing**: `noindex` ad-only/ephemeral campaign variants; index evergreen pages with unique `<title>`, `<meta name="description">`, Open Graph / Twitter cards, canonical URL, and semantic `h1 -> h2 -> h3` outline.
- **AEO**: write FAQ answers as direct plain-text Q&A (add FAQ JSON-LD schema where appropriate).
- **Ship requirements**: favicon, real 404 route, legal/privacy links in footer, inline accessible form validation, skip-to-content link, verified at `390px` and `1280px` with zero horizontal overflow or console errors.
