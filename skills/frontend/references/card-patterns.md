# Card patterns: options beyond the icon box

For features, services, team, news and product cards. A set of ideas that work,
not a menu that must be used. Combine them, change them, or invent one from the
subject.

Examples from our own demo: `../../design-direction/assets/examples/`. Look at the
image before building; words do not carry proportion or finish.

## What to avoid, and what could replace it

| Avoid | Could be instead |
|---|---|
| Three equal boxes with icon, heading, two lines | A picture that differs per card and proves the point |
| A stock icon standing in for the idea | The product, a render, a photo, a real state |
| Flat colour blocks where a picture should be | Make or find the picture first, then lay out |
| Hover that lifts, scales or glows the whole card | Something inside changes: ground, shape, light, the object |
| One heavy font at three close sizes | One large light heading, small quiet details |
| Every card in a different style | One idea, repeated with different content |
| A card that is only good on hover | A resting state that already works |

Maybe it is not a card at all: compared items may suit a table, steps a sequence,
one important item a large feature.

## Options

### One object, many states (`objects.jpg`)
Same kind of object in each card, different material and colour, on its own flat
ground. On hover the object changes (parts gather, turn, become spheres) while a
pale tint fills the card and the picture insets. Heading and lists sit outside
the picture.
- **Could fit:** a few services or features from one company.
- **Ask:** what object does this subject own? A studio had cubes. A bakery, a bike
  shop or a bank would not.
- **Goes wrong when:** the objects are generic blobs, or only the colour differs.

### Quiet card, live background (`background.jpg`)
Plenty of empty space, a small portrait, a light serif name. On hover the ground
takes a soft brand colour and fine lines grow in beside the photo.
- **Could fit:** team, contacts, customer stories, quotes.
- **Vary with:** any pattern from the brand: waves, contour lines, stitches, a
  waveform from the person's own recording.
- **Goes wrong when:** the pattern sits behind text, or the space gets filled up.

### Grid that lights up (`grid.jpg`)
Hairline cells, some left empty on purpose. The active cell gets a brighter edge,
a dot field that follows the pointer, and a solid button.
- **Could fit:** news, docs, technical or security products, dense indexes.
- **Vary with:** light ground, another texture, cells of different sizes.
- **Goes wrong when:** every cell glows, or it becomes the usual near-black page
  with one neon accent (slop D7). Dark needs a reason from the subject.

### Product meets its ingredient (`ingredient.jpg`)
Product on a calm ground. On hover it tilts, the ground changes and large flat
shapes of the ingredient appear behind it.
- **Could fit:** food, drink, cosmetics, materials, plants.
- **Goes wrong when:** shapes are random blobs. Draw the real thing: an olive with
  its hole, an aubergine with its stem.

### The shape changes
A photo loses a corner at the brand's own angle, or a flat colour card fills with
a photo while a notch opens in its edge.
- **Could fit:** editorial, racing, logistics, announcements.
- **Goes wrong when:** the angle or notch means nothing to the brand.

## Worth keeping in mind

- Picture first. Most of the quality in the examples is in the render or photo.
- Touch has no hover: the change can play when a card reaches the middle of the
  screen. Keyboard focus can trigger the same state.
- An effect suggests the card opens something. If it does not, show the richer
  state from the start.
- Motion of 300 to 600ms with a long ease-out felt right. It should reverse
  from wherever it is, not restart.
- Under reduced motion, switch state without the movement.

## How the examples were built

**Object sequence.** 24 transparent frames from Blender
(`../../design-direction/scripts/object_states.py`), packed 6 across into one WebP
of 512px frames (370 KB to 1.1 MB each), played by `../scripts/frame-scrub.js`,
which can turn round mid-way. Render three test frames before the full set. Load
sheets when the section is near, and keep a still image underneath.

```js
import { frameScrub } from './frame-scrub.js';
const film = await frameScrub(canvas, { speed: 3.4 });  // data-sheet, data-cols, data-frames, data-rest
card.addEventListener('pointerenter', () => film.to(film.end));
card.addEventListener('pointerleave', () => film.to(film.rest));
```

**Tint and inset**, without moving the layout. `.on` is set by pointer, focus or
scroll position:

```css
.card::before { content: ''; position: absolute; inset: 0; background: var(--tint); opacity: 0; transition: opacity .3s; }
.art          { clip-path: inset(0 round 4px); transition: clip-path .5s cubic-bezier(.22, 1, .36, 1); }
.on::before   { opacity: 1; }
.on .art      { clip-path: inset(12px round 3px); }
```

**Lines growing in.** About 20 bars, each with `--p` from 0 to 1 for colour and
delay, and `--w` for its width:

```css
.bars i     { flex: 0 1 11px; transform: scaleX(0); transform-origin: right; transition: transform .5s calc(var(--p) * 260ms); }
.on .bars i { transform: scaleX(var(--w)); }
```

**Dot field.** A radial gradient at the pointer, seen through a dot mask, behind
the text:

```css
.dots { background: radial-gradient(circle at var(--x) var(--y), var(--bright), var(--dim) 60%);
        mask: radial-gradient(circle 1.2px, #000 96%, #0000) 0 0 / 7px 7px; }
```

## Questions before calling it done

- Swap the pictures between cards. Does anyone notice?
- Is it still good at 390px with no hover, and does nothing stick out sideways?
- Is the idea from this subject, or from the example above?
- Did the last project use the same pattern? Try another.
