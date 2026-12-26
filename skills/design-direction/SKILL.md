---
name: design-direction
description: Use when a design brief, brand identity, positioning, visual direction, design system tokens, or DESIGN.md is needed before building UI or brand assets. Covers positioning, brand voice, conversion copy gates, typography, colour, layout, landing anatomy, competing visual directions, slop checks, and DESIGN.md token contracts. Ends where the frontend skill begins.
---

# Design direction

Decide what the product stands for and what it should look and feel like, then
lock it into `DESIGN.md` before any UI code. The `frontend` skill builds from it.

Priority: the brief's words, the project's `DESIGN.md`, the user's profile, this
skill, then `references/`.

## Everything here is an option

The palettes, typefaces, layouts and references in this folder are examples, not
house style. Nothing is preselected, and no listed palette or pairing is a
recommendation for your brief.

- **Research first, then choose.** Look at the product's real category every time.
  Do not trust a listed theme, a trend, or your first idea without that.
- **Choose from the product:** what it is made of, where it is used, who uses it,
  how often, and what they should feel.
- **Do not repeat yourself.** Ground colour, type pairing and hero layout must
  all differ from the last project you can see.
- **An unlisted answer that fits better wins.**

If the user's global instructions name a profile file, read its design section.
It is evidence of taste and past work, not a spec to copy.

## Workflow

1. **Brief.** Subject, audience, the one job, constraints, where it appears
   first. Check `DESIGN.md`, `.agents/product-marketing.md` and the `memory` MCP.
   If `DESIGN.md` exists, extend it and go to step 6. For positioning, voice or
   landing copy, load `references/brand-positioning-copy.md`.
2. **Research the category.** Open 3 to 5 real sites or products the audience
   already uses, and one thing from outside software that belongs to the subject
   (packaging, signage, a manual, a place). Note the colours, type and layout the
   category shares: that is the convention you will follow or break on purpose.
   `references/reference-sites.md` lists places to look. If
   `assets/references/` exists, open the two or three closest images; many
   installs do not include it.
3. **Name the defaults.** Read `../frontend/references/slop-rules.md` sections A
   and B. Write down the two or three this brief will pull you towards. They are
   off the table unless the subject itself demands one.
4. **Propose four directions.** They must differ in ground colour family, type
   voice and layout idea, not only in accent. One line each:

   `name | ground hex | ink hex | accent hex | display / text face | layout idea | why this product`

   Load `references/color.md` and `references/typography.md` for this step, and
   `references/brand-direction.md` when the idea itself is weak. Drop any
   direction that survives the swap test (a rival could use it unchanged).
5. **Pick.** Show the four with a recommendation and let the user choose. If
   working without the user, take the one most specific to the subject and record
   why the others lost.
6. **Write `DESIGN.md`** from `DESIGN-TEMPLATE.md`: tokens with roles, faces with
   licences, one wireframe, the one memorable element, the motion choice. Measure
   contrast: `python scripts/contrast.py --pairs "fg:bg" ...`.
7. **Consider the composition.** For a hero, cover or image-led section, look at
   `references/composition.md` for ways image, title and facts can share one
   picture, and for the boxed layout that tends to appear without a decision.
8. **Plan the real assets.** List each image, render or illustration the page
   needs and how it gets made (`blender-3d`, an image generator if the agent has
   one, `feralui`, licensed photos). A physical product cannot be carried by CSS
   boxes.
9. **Hand off** to `frontend`. After the build, compare desktop and 390px with
   the direction line, rerun the slop checks, fix the three weakest things.

## Floor

- One ground carries the page; no light/dark flipping section by section.
- One memorable element. Everything around it is quieter.
- Spacing on a 4/8 scale. Contrast 4.5:1 for body text, 3:1 for large text and UI.
- Colour is never the only signal. Reduced motion has its own designed state.
- All states designed: empty, loading, error, disabled, long text.
- Never copy a brand, logo or artwork. Never invent facts; mark gaps `{{name}}`.

## Load only what the step needs

| Need | Read |
|---|---|
| Colour options, contrast, OKLCH | `references/color.md` |
| Type options, pairing, scale | `references/typography.md` |
| Joining image and type: options, what goes wrong | `references/composition.md` |
| An object that builds, turns, melts or opens on hover or scroll | `../motion/references/object-animation.md` |
| Cards with a real picture and a live state | `../frontend/references/card-patterns.md` |
| Finding a stronger idea | `references/brand-direction.md` |
| Positioning, voice, copy | `references/brand-positioning-copy.md` |
| How real landing pages are built (read one section) | `references/landing-anatomy.md` |
| Two-layer tokens, dark mode, `stitch`, `feralui` | `references/design-system-tokens.md` |
| Logo, packaging, full identity | `references/brand-assets.md` |
| Patterns, interactions, fonts, `DESIGN.md` examples | `references/reference-sites.md` |
| Notes on the screenshot gallery | `references/visual-references.md` |
| Design canon (Wheeler, Bringhurst, Albers, Utopia) | `references/books-and-methods.md` |
| Citations and licences | `references/sources.md` |
