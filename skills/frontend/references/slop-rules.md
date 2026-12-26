# Slop rules (the only copy)

Slop is a choice made because it is the habit, not because the subject needs it.
Every other skill points here. The user's explicit request and a dated decision
in the project's `DESIGN.md` both override this list.

**Use it twice.** Before building, read sections A and B and write down which
defaults this brief will pull you towards. After the first render, look at the
page, name the defaults it fell into anyway, and replace them. Swapping one
default for the next one on the list is not a fix: go back to the subject.

## A. Current defaults

These are what a capable model produces when nobody chooses. Any one of them can
be right for a subject. Two or more together is a template.

| Id | Default | Ask instead |
|---|---|---|
| D1 | Cream or off-white ground (`#F4F1EA`, `#FAF9F5`) with a terracotta or amber accent | What colours does the subject already own? See `../../design-direction/references/color.md` |
| D2 | High-contrast serif display (Georgia, Fraunces, Playfair, Instrument Serif) for a "crafted" feel | What voice does the headline have when read aloud? |
| D3 | One italic or coloured accent word in a headline | One style for the whole headline |
| D4 | `01 / 02 / 03` labels on things that are not a sequence | Plain headings |
| D5 | Monospace for small labels when nothing is code or data | The text face at a smaller size |
| D6 | Pill-shaped buttons and tags everywhere | A radius taken from the product's own shapes |
| D7 | Near-black ground with one neon or acid accent | A coloured dark, or a light ground |
| D8 | The studio landing kit: pale ground, Lenis, parallax image unfold, numbered rows, giant cropped footer wordmark | Pick at most one of these, with a reason, and invent the rest |
| D9 | Defensive grey: steel boxes, telemetry strips, coordinates in the header | Real imagery, real product UI, or fewer boxes |
| D10 | A photo in a small centred box with a title and centred lines stacked under it | Could image, title and facts share one picture? See `../../design-direction/references/composition.md` |

## B. The 20 banned patterns

| # | Pattern | Replace with |
|---|---|---|
| 1 | Purple-to-blue gradient grounds or accents | One brand hue on a tinted neutral |
| 2 | Gradient text | Solid text with real size contrast |
| 3 | Floating pill or badge above the headline | Nothing, or a real breadcrumb or release link |
| 4 | Three icon cards in a row | A comparison, a dense list, one feature shown properly, or an idea from `card-patterns.md` |
| 5 | Emojis in headings | Specific words |
| 6 | Cards with a coloured left border | A neutral border or a surface step |
| 7 | Glass cards | An opaque surface |
| 8 | Untouched shadcn or Astryx defaults | Project tokens, type and radius |
| 9 | An icon beside every bullet | Icons on actions, navigation and status only |
| 10 | A default font (Inter, Roboto, Arial, system) with no hierarchy | A chosen face with real size and weight contrast |
| 11 | Space Grotesk with Instrument Serif | Another pair, or one family |
| 12 | Serif italic accent word in a sans headline | One face, one style |
| 13 | Em dashes or double hyphens in copy | A comma, colon or full stop |
| 14 | Buzzwords (seamless, elevate, supercharge, unleash, effortless, cutting-edge) | The concrete outcome |
| 15 | Every section fading in on scroll | Content that is simply there |
| 16 | Cursor glow, trails, particles | Nothing |
| 17 | Buttons that only fade on hover | A colour, border or position change, plus a pressed state |
| 18 | Low-contrast dark mode | 4.5:1 for body text |
| 19 | Spacing off the 4px scale | Multiples of 4 (1px and 2px optical nudges are fine) |
| 20 | Grain or noise over everything | Clean surfaces; texture on one object if the subject has it |

## C. Smaller tells

| Id | Tell |
|---|---|
| S2 | Tracked all-caps eyebrow above every heading |
| S5 | Hover effects on cards that are not clickable |
| S6 | Identical rounded cards with the same soft shadow |
| S7 | "Name - Role" and middle-dot meta strings as decoration |
| S8 | An arrow after every link |
| S10 | Heading weight 800 or 900 where 600 would do (a poster face is different) |
| S11 | `transition-all`, cards that scale on hover |
| S12 | `animate-pulse` on something that is neither live nor loading |
| S13 | Coloured glow shadows |
| S14 | "Welcome back, Alex!" instead of a status or task summary |
| S15 | John Doe, Acme, lorem ipsum, suspiciously round numbers |
| S16 | Social proof with no source |
| S17 | Glossy 3D blobs, chrome spheres, angled screenshots with a glow |
| S19 | Sections flipping light, dark, light, dark |
| S20 | A fully themed page with raw OS chrome left in it: blue `::selection`, native `<select>` popup |
| S21 | `rounded-full` on dates, tags, statuses and nav items alike |

## D. Not slop

Do not flatten a design to avoid a scanner hit. These are fine with a reason:
numbers on real steps or severity levels, one blurred nav bar over a photograph,
a cream ground because the subject is paper, one planned scroll scene, mono type
for real code or readings. Write the reason in `DESIGN.md`.

## E. Scan and check

`python scripts/slop_scan.py <src>` prints `file:line:id name:snippet`. Hits are
candidates; confirm each in context. The scanner cannot see D8, D9, D10, 4, 8, 9, 18,
S5, S6, S17 or S19, so judge those in the browser.

1. **Swap.** Put a rival's name on it. If nothing else has to change, it is generic.
2. **Squint.** One thing still leads.
3. **Grey.** Hierarchy survives without colour.
4. **Subject.** Name one visual choice that exists only because of this subject.
5. **Repeat.** Ground, font pairing and hero layout all differ from the last project.
6. **States.** Empty, loading, error, long text, 360px, reduced motion.

Sources: the defaults in A come from Anthropic's published notes on Claude's
frontend habits, D7 to D9 from our own reviews. Some tells in C are adapted from
unslop by Damir Sokolovsky (https://github.com/heydamir/unslop, CC BY 4.0).
