# Composition: options for joining image and type

For heroes, posters, covers and any section led by one image. These are ways that
have worked, not steps to follow. Pick what the subject supports, combine, or find
something better. If two projects in a row end up with the same move, choose again.

Example: `../assets/examples/poster.jpg`. More, where installed:
`../assets/references/composition/poster-*.png` (left half weak, right half strong,
same content).

## What tends to go wrong

| Avoid | Why it reads as generated |
|---|---|
| Photo in a small box, title under it, details centred below | Image, title and facts never meet, so nothing is composed |
| One heavy font for everything | No voice, no contrast. Size and space can do the work instead |
| CSS shapes, blobs or flat boxes standing in for a picture | It looks like a wireframe |
| Tiny size steps: 48, 24, 18 | Nothing leads |
| A cut-out with a halo, or light that fights the ground | Worse than leaving the photo whole |
| A long headline forced across the full width | The big-word idea needs a short word |

## Moves to choose from

| Option | What it can give | Fits when |
|---|---|---|
| Photo to the edges, its own ground becomes the page | One world instead of a framed picture | Clean areas: snow, sky, wall, water, table |
| Word stands inside the scene, behind the subject | Real depth from one photo | A clear subject, a word of about 4 to 7 letters |
| Word disappears behind the land: a ridge, spray, leaves | More natural than a floating cut-out | The photo has a foreground |
| Two colour fields, subject crossing the line | Graphic, calm, easy to brand | Flowers, products, food |
| Word changes colour where the fields meet | Ties both halves together | Two-field layouts |
| Facts sent to corners and margins, small | Large against small does the design work | Three to five short facts |
| Same image again as a tiny stamp or detail | A second scale, a quiet surprise | Editorial, packaging, culture |
| Type alone, no image | Confidence | No honest image exists |

## Type: what strong sites were doing

Read from live sites on 2026-12-26. Observations, not a pairing list.

- Large headings were often **light**: weight 300 to 400 at 40 to 88px, letter
  spacing about -0.02 to -0.05em, line height 0.95 to 1.1.
- Most used one family. A second appeared only for a job, such as mono for dates.
- The voice followed the subject: a light serif for a tax company, a plain
  grotesk for security and logistics, a semi-bold sans with mono for racing.
- Poster words differ: very tall condensed for a steep slope, a high-contrast
  display face for a flower. Ask what shape the subject has.

## Small motion, if any

One or two of these can make a still picture feel alive. None is also fine.

- Layers shift a few pixels with the pointer, the front one most.
- Something that belongs to the scene moves slowly: snow, leaf shadows, steam.
- The subject sways by two or three degrees over several seconds.

Stop it off screen and under reduced motion. Loops over five seconds need a way
to pause.

## Getting the picture

- **Photos:** Wikimedia Commons, Openverse (StockSnap, Rawpixel) and similar, with
  the licence checked per image and credit kept in a file. Cosmos, Pinterest and
  other sites are for ideas; their images usually belong to someone.
- **People:** use licensed stock for invented teams. Do not place a real,
  recognisable person in an event or brand they have no part in.
- **Objects:** render them. `../../motion/references/object-animation.md` covers
  choosing, rendering and playing an object that changes; `blender-3d` covers stills.
- **Cut-outs:** a mask from a background-removal model, checked on a strong
  colour. On black backgrounds, brightness alone makes a clean mask. For scenes,
  mask everything in front of the word (subject, ridge, spray), not only the subject.

## Building it

Title as real text between two copies of the same photo, the front one masked.
Both need the same size, `object-fit` and position.

```css
.cover       { position: relative; isolation: isolate; container-type: inline-size; overflow: clip; }
.cover > *   { position: absolute; }
.ground, .front { inset: 0; width: 100%; height: 100%; object-fit: cover; }
.word        { inset-inline: 4cqw; top: 9cqw; text-align: center; font-size: 46cqw; line-height: .86; }
.cover p     { font-size: 2.9cqw; }  /* cqw on .cover itself would use the wrong container */
```

DOM order gives the layers: ground, word, front, facts.

## Questions before calling it done

- Is the word readable with the subject over it?
- Do the facts reach 4.5:1 where they sit, not only on average?
- At 390px, was it recomposed or just shrunk?
- Would this layout suit any other product unchanged? Then the subject is not in it yet.
