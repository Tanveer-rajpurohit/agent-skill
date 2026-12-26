# Object animation: a real-looking thing that changes

A rendered object that assembles, turns, melts, fills or opens when someone
hovers, scrolls or arrives. Blender does the light and materials beforehand; the
page only shows pictures. That is why it looks far better than CSS shapes and
still runs on a phone.

See `../assets/object-states.jpg`: blocks gathering inside glass, a cube turning in
layers, cubes becoming balls. **They show the technique and the finish.** They
suited a design studio. Another subject has its own object.

## Is it the right tool?

| Option | Fits when |
|---|---|
| Nothing moves | The still already says it, or people come here to get a task done |
| CSS or SVG | Flat shapes, line art, icons |
| **Rendered frames (this file)** | Glass, metal, food, clay, soft shadows; one fixed camera; a change with a start and an end |
| Live three.js | Visitors turn it freely, swap parts or colours, or it reacts all the time |
| Video | Long, full-screen, plays by itself, no need to reverse |

One object scene per page is usually plenty. A row of cards can share one idea.

## Finding the object

Questions that tend to lead somewhere:

- What do these people make, repair, pour, grow or hand over?
- What does it look like half finished?
- What is inside it that nobody sees?
- What changes between the customer's before and after?

| Subject | Could be |
|---|---|
| Bakery | Dough rising and browning |
| Coffee | Beans gathering into a cup shape, a pour filling glass |
| Bank, accounts | Loose coins or paper settling into order |
| Skincare | A drop spreading into a sheet, a stone turning smooth |
| Software | Avoid an abstract cube by habit. Look for a thing its users handle |

Kinds of change: gather, separate, turn in layers, fill, melt, open, grow, wear
away, heat, cool, change material.

## What tends to go wrong

| Avoid | Why |
|---|---|
| Chrome blobs, glass spheres, floating gradient shapes | Belongs to no subject (slop S17) |
| Reusing our cubes, or any earlier project's object | It says nothing about this one |
| An object that only spins | No change, so no reason to look twice |
| Every part moving at once, evenly | Mechanical. Small random delays feel natural |
| Different light or camera per card | The set falls apart |
| An ugly first frame | Most phones see mainly that one |
| Going straight to the full render | Minutes lost on a wrong angle |

## Making it

Scripts are in `../scripts/`. Blender needs to be installed; check the version, as
names change between releases. Without Blender, use a licensed photo, SVG or
three.js, and say so. Do not fake the object with CSS boxes.

1. **Write the change as one number, `t` from 0 to 1.** Each part gets a function
   of `t`. `object_states.py` has three worked examples: positions easing from
   scattered to grid, layers turning, and a cube-to-ball morph.
2. **Look at three frames first:** start, middle, end, at 400px and 32 samples.
   Paste them on the real ground colour. Fix shape, angle and light here.
3. **Render the set:** 24 frames at 640px, 28 to 40 samples with denoise. On a
   small laptop card (RTX 2050) that took 2 to 3 minutes per object. Run it in the
   background and build the page meanwhile.
4. **Pack it:**
   `python pack_frames.py <frames folder> <name> <site folder> --rest 0 --ground "#hex"`
   It prints the file size, the memory use and the `data-` attributes to paste, and
   writes a preview strip to look at.
5. **Play it** with `frame-scrub.js` (copy it into the project).

```sh
blender -b --factory-startup -P object_states.py -- C:/full/path/frames motion 400 32 24 0,12,23
```

```html
<div class="art">
  <img src="wheel-rest.webp" alt="Bicycle wheel with half its spokes laced">
  <canvas data-sheet="wheel.webp" data-cols="6" data-frames="24" data-rest="0"></canvas>
</div>
```

```css
.art > *                       { position: absolute; inset: 0; width: 100%; height: 100%; }
.art:has([data-ready]) img     { visibility: hidden; }
```

```js
import { frameScrub } from './frame-scrub.js';
const film = await frameScrub(canvas, { speed: 3.4 });   // higher is quicker
card.addEventListener('pointerenter', () => film.to(film.end));
card.addEventListener('pointerleave', () => film.to(film.rest));
```

`import` needs a web server. If the page must open by double-click, paste the
function into a plain script without `export`.

### Ways to trigger it

| Trigger | How |
|---|---|
| Hover and keyboard focus | `film.to(film.end)` and back. It turns round mid-way |
| Touch | `IntersectionObserver` with `rootMargin: '-46% 0px'`: plays at mid-screen |
| Page load | Once, after fonts and sheet are ready, then show a sharp still |
| Scroll | `film.to(progress * film.end)` |

## Settings that worked

- `film_transparent` on, plus `film_transparent_glass` for glass, so the page
  colour shows through.
- Glass that has to stay readable: IOR about 1.1 to 1.2 and thin bright edges. Real
  glass at 1.45 bends the inside beyond recognition.
- Long lens (85 to 100mm), camera slightly above. One large soft light, one small
  rim light, world colour tinted like the card.
- `Standard` view transform for clean flat brand colours. `AgX` for anything hot or
  very bright, though it greys saturated colour.
- Real contact shadow: a plane with `is_shadow_catcher` and `visible_glossy = False`,
  otherwise shiny objects reflect it as milky white. Leave it out if the object
  tilts on the page.
- Glow: emission strength around 1. At 3 everything turns white.
- Always an absolute output path. A relative one landed in the root of the drive.

## Size and care

- 24 frames at 512px gave 370 KB to 1.1 MB. Glass is the heaviest.
- Memory matters more than download: a 3072 by 2048 sheet takes about 25 MB while
  open. Three per page was fine. For a large hero, play smaller frames and swap in
  a sharp still at the end.
- Load a sheet when its section is near. The still image covers the wait.
- Reduced motion: `frame-scrub.js` jumps straight to the end state.
- The canvas is decoration for screen readers. The still's `alt` describes the thing.

## Questions before calling it done

- Cover the text. Does the object still tell you what this business does?
- Would the first frame alone be good enough to print?
- Did the look come from the subject, or from our example?
