# Online reference sites (when to use each)

Fetched 2026-12-09 unless noted. Use these as the quality bar and as raw material; build our own version, never copy code or redistribute assets.

## Book of Shapes: https://bookofshapes.com

- **What:** minimal, generative, customisable SVG patterns by Nikolaj Sokolowski. Categories with counts at fetch time: grid 36, radial 26, flow 20, noise 19, isometric 13, distortion 12, organic 10, physics 6.
- **Licence (https://bookofshapes.com/license):** commercial use allowed in print, screen and products, modified or not, no fee. Not allowed: selling or giving away the patterns themselves (SVG packs, clipart sets, template libraries, generators), and offering them as choosable assets inside an app, site builder or template. A pattern can be part of the product, not the product. Attribution optional ("Pattern from bookofshapes.com" appreciated). MCP output falls under the site terms.
- **Use when:** a hero, section divider, packaging back, OG card or logo construction needs a structured texture that is not a blob or mesh gradient. Flow and noise suit organic or data subjects; grid and isometric suit technical and architectural subjects; radial suits marks and seals.
- **Do not:** ship a theme or template that lets end users pick Book of Shapes patterns.

## dqnamo Lab / Kitchen: https://www.dqnamo.com/lab and https://www.dqnamo.com/kitchen

At fetch time both pages listed the same 17 interface studies. What each teaches:

| Experiment | Lesson to take |
|---|---|
| Tactile Button | Depth and a pressed state built from shape and edge, not opacity; fixes slop rule 17 |
| Scramble Text | Text change made legible through a short character scramble; good for status and data labels with mono type |
| Receipt Printer | A success state as a physical artefact; turns checkout into a peak moment (Peak-End) |
| Cassette Audio Player | Skeuomorphic controls whose motion carries state (reels turn while playing) |
| Hold to Confirm | Gesture weight matched to stakes, plus a timed undo; use for destructive actions |
| Magnetic Drop Zone | Target anticipates the drag; feedback before the event lands |
| Dynamic Button | Width animates with the label so layout never jumps |
| Playing Cards | Composable object plus a fanned collection; tilted stacks with real physics |
| Ticket | Perforated shape and sectioned layout; parallax depth kept subtle |
| Stamp | Reusable frame (postage edge) that turns any content into an object |
| Scroll Fade List | Soft overflow fade as a scroll affordance, no scrollbar chrome |
| Advanced Model Selector | Dense data (benchmarks) folded into a picker without clutter |
| Animated Signature | SVG stroke draw on mount; one human moment |
| Logo Trace Loader | Loader that traces then fills the mark; brand inside a wait state |
| Iridescent Foil | Layered CSS foil reacting to scroll and pointer; premium finish on one object only |
| Detent Knob | Notched rotation with snap; haptic feel through easing |
| Contactless Payment | Tap, light, tick and chime as one choreographed confirmation |

- **Use when:** choosing the single signature interaction or a success, loading or confirm state. Pick one per product.

## Feral UI gradients: https://feralui.dev/gradients

- **What:** free studio (mesh, grainy, aurora, wave, animated, linear, radial, conic, pixel, wallpaper), exports SVG, PNG, JPG, CSS, MP4. The `feralui` MCP (`create_gradient`, `find_colors`) is installed.
- **Use when:** a field of light or atmosphere is needed (sunrise, heat, mist) with colours from the brand. Pixel style fits pixel-art or dot-matrix directions.
- **Do not:** purple-to-blue blends, grain everywhere, gradients on text or buttons.

## Free Faces Gallery: https://www.freefaces.gallery

- **What:** curated free typefaces, filterable by serif, sans, slab, mono, display, cursive.
- **Use when:** the display face needs character on no budget. Read the licence on each face's page and record it in DESIGN.md; many are personal-use or OFL with conditions.

## UI Skills DESIGN.md catalog: https://www.ui-skills.com/design-md

- **What:** at fetch time 18 public DESIGN.md files from real companies and open-source systems (e.g. Amplitude, Atlassian, Vercel, Clerk, Mintlify, Nuxt, Ant Design, Unicef, DSFR), each at `/design-md/<name>`.
- **Use when:** writing or checking a DESIGN.md: compare token naming, section order and how prose gives reasons. Borrow structure, never a brand's values. Check site terms before copying text.

## Picking quickly

| Need | Go to |
|---|---|
| Texture, divider, mark construction | Book of Shapes |
| Signature interaction or state | dqnamo Lab |
| Atmospheric background | Feral UI (MCP) |
| Display face with character | Free Faces |
| DESIGN.md structure examples | UI Skills catalog |
