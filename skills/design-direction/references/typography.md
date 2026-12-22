# Typography

Nothing here is a default. Faces are listed so you can compare several, then
look further. Never reuse the last project's pairing.

## Choose

1. **Read the real headline aloud.** Who is speaking: a mechanic, a librarian, a
   referee, a host? Write that voice down; it is a better brief than adjectives.
2. **Shortlist three display faces from different groups** below or from the
   sources. Set the actual headline in each at the actual size. Pick by looking.
3. **Text face:** quiet, readable at 15 to 18px, different in structure from the
   display face. Often one family with width or weight range is enough. Two at
   most; a third only for real code or data.
4. **Check** weights, numerals, language support and licence. Write the licence
   into `DESIGN.md`.

Habits to avoid as the chosen face: Inter, Roboto, Arial, Open Sans, system-ui.
Overused as "taste": Space Grotesk, Instrument Serif, Playfair Display, Fraunces,
Georgia. Use one only if the brand already owns it or the user asks.

## Options by voice

All on Google Fonts (checked 2026-12) unless marked FS for Fontshare. Order means
nothing.

| Voice | Faces to compare |
|---|---|
| Exact, engineered | Host Grotesk, Schibsted Grotesk, Hanken Grotesk, Switzer (FS) |
| Friendly, spoken | Familjen Grotesk, Gabarito, Bricolage Grotesque, Rethink Sans |
| Reading, literary | Newsreader, Literata, Source Serif 4, Sentient (FS) |
| Institution, record | STIX Two Text, Libre Caslon Condensed, Spectral, Besley |
| Loud, poster | Anybody (width axis), Big Shoulders, Unbounded, Clash Display (FS) |
| Tight, sporting | Archivo (width axis), Sofia Sans Extra Condensed, Barlow Condensed |
| Hand-made, odd | Young Serif, Caprasimo, Gloock, Texturina, Grenze Gotisch |
| Signal, machine | Doto, Geist Pixel, Martian Mono, Sometype Mono |
| Plain and very legible | Atkinson Hyperlegible Next, Radio Canada Big, Commissioner |
| Indian scripts with Latin | Anek (Latin, Devanagari, Gujarati; width axis), Mukta, Hind Vadodara, Rasa, Tiro Devanagari Hindi |

Sources beyond this: https://www.fontshare.com (ITF Free Font License),
https://www.freefaces.gallery (licence per font), independent foundries when
there is a budget. Confirm web use before shipping.

## Pairing

Contrast one thing clearly and keep the rest related.

| Contrast | Tends to feel |
|---|---|
| Wide display, narrow text | Product, sport |
| Soft display, sharp serif text | Food, culture |
| Heavy condensed display, humanist text | Packaging, events |
| Odd display, very plain text | Playful, consumer |
| Old-style serif display, engineered sans text | Record, law, archive |
| One family at two extreme widths or weights | Systems, minimal |

Weight extremes (200 with 900) beat four neighbouring weights.

## Scale

Pick a ratio and generate the steps; do not eyeball sizes. The user's own
instructions on ratio win.

| Ratio | Use |
|---|---|
| 1.2 | Dense app screens, tables |
| 1.25 to 1.333 | General sites, editorial |
| 1.5 to 1.618 | Expressive landing pages with few text levels |

- Three or four sizes in one view. The largest can break the scale if it is
  treated as an image.
- Fluid: `clamp()` between a 320px and a 1500px viewport (utopia.fyi). A fluid
  size must still grow with browser zoom, so keep a `rem` part in it.
- Body 16 to 18px on reading pages, 14px minimum in dense UI, 11 to 12px only for
  optional detail.
- Line height: body 1.45 to 1.65, subheads 1.25 to 1.35, display 0.9 to 1.1.
- Measure 45 to 75 characters. `balance` on headings, `pretty` on paragraphs.
- Tracking: large display slightly negative by eye, body untouched, short caps
  +0.05em to +0.12em. Fix it per face; there is no universal value.
- `tabular-nums` for prices, tables and counters.

## Layout with type

Align paragraphs left; centre only short ceremonial lines. Hierarchy comes from
size, weight, colour and position together: quiet the secondary text before
enlarging the primary. A headline can be cropped, stacked, stepped or set very
small in a large field. Choose one such move, and only if it suits the voice.

## Loading

WOFF2, `font-display: swap`, preload one or two files, subset when self-hosting,
four to six files in total, fallback matched with `size-adjust`. In Next.js use
`next/font/google` or `next/font/local`. Real weights and italics only.
