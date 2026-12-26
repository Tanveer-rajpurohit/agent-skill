# Landing page playbook

Structure, options, copy and the ship gate. Positioning and voice:
`../design-direction/references/brand-positioning-copy.md`. Real page structures
to study: one section of `../design-direction/references/landing-anatomy.md`.

## 1. One intent

One offer, one audience, one primary action. Before markup, confirm or assume in
one line each:

- **Action:** exact verb and outcome ("Start free trial", "Book a demo").
- **Audience:** who lands, from where, and their top three objections.
- **Proof:** real UI, numbers, logos, guarantees. Missing facts stay `{{metric}}`.

Then list the sections that answer those objections, in that order. The page has
those sections and no others. There is no standard section list.

## 2. Options

Choose per brief and record the choice in `DESIGN.md`. Each row lists
alternatives of equal standing, not a ranking. A better idea that is not listed
wins.

**Opening**

| Option | Fits when |
|---|---|
| Full-bleed place, material or person | The setting or feeling is the product |
| The product working, large | Seeing it explains it faster than words |
| A live demo or input | Visitors can try it in seconds |
| Type alone, set like a poster | The claim is strong and there is no honest image |
| An object: receipt, map, label, ticket, specimen | The subject has its own artefact |
| Straight to the comparison or price | Visitors arrive already deciding |

**Ground**

| Option | Fits when |
|---|---|
| One colour throughout | Sections read clearly without separation |
| One ground plus one or two contrast bands | One moment deserves the emphasis |
| Ground that shifts gradually down the page | The story has a real progression (dawn to dusk, raw to finished) |
| A full-strength colour ground | The brand can own a colour |

**Motion**

| Option | Fits when |
|---|---|
| None beyond control feedback | Speed, trust, or repeat visits matter most |
| One hero moment | There is one thing worth revealing |
| An object that changes: assembles, turns, fills, opens (`../motion/references/object-animation.md`) | The subject is a thing people make, use or buy |
| One scroll-driven scene | A process or change is clearer when scrubbed |
| Direct manipulation: drag, tilt, toggle | The product is physical or configurable |

A smooth-scroll library is only for a scroll-driven scene that needs it, never a
general finish. Do not combine scenes to look richer.

**Close**

| Option | Fits when |
|---|---|
| The action again, plainly | Most conversion pages |
| The opening image returns, changed | The page told a story |
| A useful footer: hours, stock, status, address | Visitors come for facts |
| Large wordmark | The name itself is a strong piece of lettering |

## 3. Build notes

- Make or source the real images before layout. Photographs, renders
  (`blender-3d`), drawings or product captures; not empty boxes.
- Options for image-led sections: `../design-direction/references/composition.md`.
  Options for cards: `card-patterns.md`.
- Vary the section layout because the content differs, not for variety.
- Give the page one place of real scale contrast and one of real quiet.
- Headline under about ten words, solid colour, no accent word.
- Content is visible on load. Nothing waits for scroll to exist.
- FAQ answers real objections in plain sentences.

## 4. Ship gate

- Unique title, meta description, canonical, Open Graph image; one `h1` and an
  ordered outline. `noindex` on throwaway campaign variants.
- FAQ text readable without JavaScript, with JSON-LD where it fits.
- Favicon, 404, legal links, inline form validation, skip link.
- 390px and 1280px with no horizontal scroll and a clean console.
- Every claim can be backed up; no em dashes or buzzwords.
