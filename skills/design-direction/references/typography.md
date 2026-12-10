# Typography

Typeface carries the personality. Choose it first. Owner ban list applies by default: Inter, Roboto, Arial, Open Sans, Instrument Sans, system-ui as the chosen face; Instrument Serif and Playfair Display overused; Space Grotesk plus Instrument Serif is banned as a pair (an explicit project decision like Overdot's can override). Never reuse the last project's pairing.

## Choose

1. Three adjectives for the subject's voice. Test candidates on the real headline copy.
2. Display face for that voice; text face quiet, readable at 15 to 18px, clearly different in structure (grotesque with serif, geometric with humanist, wide with narrow).
3. One family with width and weight contrast is often enough. Two maximum, a third (mono, script) only when content needs it. A mono face for "technical feel" with no code or data is a tell.
4. Check weights, real italics, numerals and script support. Devanagari and Gujarati need a matching face (Noto, Hind, Mukta).
5. Check the licence and write it into the DESIGN.md. Overdot parked faces for licence reasons (personal-use only, Adobe-kit only).

## Sources (check each licence)

- Fontshare (ITF Free Font License, commercial use and web embedding allowed, no resale): https://www.fontshare.com. Examples: Cabinet Grotesk, Clash Display, Switzer, Zodiak, Boska, Erode, Gambetta, Sentient.
- Free Faces Gallery (per-font licences): https://www.freefaces.gallery.
- Google Fonts (mostly OFL): variable families with optical size, such as Bricolage Grotesque, Fraunces, Hanken Grotesk, Geist Pixel.
- Owner uses licensed foundry faces too (PP Neue Montreal, PP Mori from Pangram Pangram, self-hosted via `next/font/local`). Check that the licence covers web use before shipping.
- Popular picks (Satoshi, General Sans, Fraunces + DM Sans) are common AI choices now; use with a twist or choose a neighbour.

## Pairing logic

| Logic | Feel |
|---|---|
| Wide assertive display plus neutral grotesque | Tech, product, sport |
| Soft grotesque display plus sharp serif text | Culture, food, lifestyle |
| High-contrast serif plus geometric sans | Fashion, editorial |
| Heavy condensed display plus humanist sans | Packaging, events |
| Quirky display plus very plain body | Playful consumer |
| Sans display plus mono for real data | Fintech, dev tools, science |
| One variable family, weight and width extremes | Product systems, minimal |

Weight extremes (200 and 900, as in the owner's PP Mori studies) beat four neighbouring weights.

## Scale, measure, rhythm

- Modular ratio: 1.2 dense UI, 1.25 general, 1.333 editorial, 1.5 poster. 6 to 8 steps. At most four sizes in one view (Overdot rule).
- Display may break the scale at 3x to 10x body. Fluid: `clamp(2.5rem, 1.2rem + 6vw, 7rem)`.
- Body 16 to 18px, never below 14px for required reading; optional meta 11 to 12px.
- Measure 45 to 75 characters (`max-width: 62ch`). Leading: body 1.5 to 1.65, subheads 1.25 to 1.35, display 0.9 to 1.1; serif text a touch looser.
- `text-wrap: balance` on headings, `pretty` on paragraphs.
- Tracking: display -0.02em to -0.05em, body default, small caps or caps labels +0.04em to +0.14em. Prefer not setting labels in caps.
- Tabular numerals (`font-variant-numeric: tabular-nums`) for data, prices, counters. Variable fonts: use `opsz`, `wght`, `wdth` axes, `font-optical-sizing: auto`.
- Real weights and italics only. No faux bold or italic.

## Tells to avoid (from Anthropic frontend-design and the owner)

Accenting one word in a headline with italic, bold or colour; tracked ALL-CAPS eyebrow above every heading; numbered 01/02/03 on non-sequences; middle-dot meta strings; "WORD, fragment" labels; arrows appended to every link; gradient-filled text.

## Alignment and display

Left-align paragraphs; centre only short ceremonial lines. Treat the headline as an image: size, crop, overlap, stepped second line (Overdot indents it 1.4em). Tiny corner metadata against huge type creates scale drama.

## Loading

WOFF2, `font-display: swap`, preload one or two files, subset when self-hosting, at most 2 families and 4 to 6 files, metric-matched fallback with `size-adjust`. Next.js: `next/font/google` or `next/font/local`. Published artifacts accept only Google Fonts stylesheets.

## Sourced numbers (see `books-and-methods.md` for tags)

- **Body** (Butterick): 15 to 25px on screen, line height 1.2 to 1.45 for text faces (the 1.5 to 1.65 above suits long reading in open faces; pick by x-height), 45 to 90 characters per line. Bringhurst's 66 characters is the target, `--measure: 60ch` the Every Layout axiom.
- **Caps** (Butterick): under one line, tracking +0.05em to +0.12em. Real small caps only.
- **Emphasis**: bold or italic, never both; no underline except links.
- **Hierarchy** (Refactoring UI, Lupton): size, weight, colour and position together. Two weights and two or three text colours carry most UI. De-emphasise secondary text instead of enlarging primary.
- **Fluid scale** (Utopia): min viewport 320px with ratio about 1.2, max about 1500px with ratio about 1.333; generate `clamp()` steps at utopia.fyi and map roles to steps (h1 step 5, h2 step 4, body step 0, meta step -1).
- **Grid tie-in** (Muller-Brockmann): baseline unit = body line height; vertical spacing in whole multiples of it.
- **Owner pattern**: mono for metadata and labels, dot-matrix or pixel display only when the idea is about signal, data or screens (see `visual-references.md` web section).
