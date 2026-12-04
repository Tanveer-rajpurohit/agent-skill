# Reference library (read on demand)

Loaded by the frontend skill and GEMINI.md section 5a when doing design work.


These are my go-to sources for raising the bar. Use them while working, and
when a task would benefit, point me to the exact page with a link so I can
browse it myself. None of them replaces the skills above; they feed them.

**UI systems and components**
- **Astryx** (Meta, beta, React 19 + StyleX, works alongside Tailwind with
  explicit cascade layers): https://astryx.atmeta.com
  - Components: `/components` · Templates: `/templates` · Themes: `/themes`
  - Playground: `/playground` · Docs: `/docs/getting-started` · Blog: `/blog`
  - CLI (installed globally): `astryx search "<need>"`, `astryx build "<idea>"`,
    `astryx template --list`, `astryx component <Name>`, `astryx theme list`,
    `astryx docs tokens`. Read the CLI output, not the package files.
  - Repo: https://github.com/meta/astryx
- **shadcn/ui**: https://ui.shadcn.com (components, blocks, themes, registry
  directory). Use the `shadcn` skill and the CLI through `pnpm dlx shadcn@latest`.

**Interaction and motion ideas**
- **The Kitchen** by dqnamo: https://www.dqnamo.com/kitchen
  Interface studies and small experiments: tactile button, hold to confirm,
  dynamic button, scramble text, logo trace loader, iridescent foil, ticket,
  stamp, playing cards, receipt printer, cassette player, magnetic drop zone,
  model selector. Each lives at `/experiments/<name>`. Use it as the quality
  bar and for ideas, then build our own version; do not copy its code.
- **Prompt Motion**: https://prompt-motion.com
  240+ AI motion graphics videos, each with the prompt or skill that made it
  (made with Claude Opus, mostly via Remotion, HyperFrames, or plain HTML).
  - Feed filters: Product UI, Phone, Charts, Diagrams, Kinetic type, Shapes,
    Particles, Characters, Photos, Music, Code
  - Tested templates: `/templates` · Rewrite a prompt for my project: `/customize`
  - When I want a video, find the closest entry, adapt its prompt to the
    brief, then build it with `hyperframes` or `remotion`.

**Backgrounds and gradients**
- **Feral UI Gradient Builder**: https://feralui.dev/gradients
  Free (no signup, no watermark) studio with 20+ styles: mesh, grainy, aurora,
  wave, animated, linear, radial, conic, pixel, skyline wallpaper. Exports SVG,
  PNG, JPG, CSS, and looping MP4; copied SVG pastes into Figma as editable layers.
  - Style pages: `/gradients/mesh-gradient`, `/grainy-gradient`,
    `/aurora-gradient`, `/wave-gradient`, `/animated-gradient`,
    `/pixel-gradient`, `/gradient-wallpaper`
  - **`feralui` MCP is installed** (`https://feralui.dev/mcp`, no auth). Tools:
    `create_gradient` (2 to 5 colours + style, returns image, PNG link, and a
    studio link to edit/export), `find_colors` (about 100 traditional Japanese
    colours, by name, family, or nearest hex), `list_styles`, `get_presets`.
    Use it whenever a hero, section, wallpaper, or OG image needs a background:
    pull a palette with `find_colors` (or from the brand), generate, show me
    the studio link, then use the exported SVG/CSS (or MP4 for animated ones).
  - Slop guard: no purple-to-blue blends (rule 1) and grain only where it
    earns it (rule 20). Colours come from the brand or a considered palette.
- **Feral UI, the rest of the site** (https://feralui.dev, full map in
  `/llms.txt`): physics-driven React interaction studies. Worth a look for
  ideas: Imgrain gradient/wallpaper library (`/library`), MotionView looping
  MP4 templates from images (`/motionview`), Brandkit bento brand boards
  (`/brandkit`), Screenery app-screen transitions (`/scenes`), and delete or
  confirm interactions like Crumple, Vacuum, Stamp, Hologram, Blinds, Bloom.
  Like The Kitchen: use them as the bar and build our own version.

**Shapes, patterns, and fonts**
- **Book of Shapes**: https://bookofshapes.com
  Generative, customisable SVG patterns (grid, radial, noise, flow, isometric,
  distortion, organic, physics). Use for distinctive backgrounds, section
  dividers, logo marks, and brand shapes instead of generic blobs or
  gradients. Commercial use is allowed; redistributing the patterns as a pack
  is not. The website is free. An MCP exists (`https://mcp.bookofshapes.com/mcp`)
  but needs a licence key from the waitlist, so it is not installed yet.
- **Free Faces Gallery**: https://www.freefaces.gallery
  Curated free typefaces, filterable by Serif, Sans Serif, Slab, Monospace,
  Display, Cursive; one page per face at `/typefaces/<name>`. Use it when a
  design needs a typeface with character (and to avoid slop rules 10 and 11).
  Licences vary per font: check the licence on the face's page before using it
  in commercial work, and tell me what it allows.

**How to use this library**
1. During design work, pick from these sources deliberately and say which one
   and why (for example "display face from Free Faces, pattern from Book of
   Shapes, hold-to-confirm idea from The Kitchen").
2. When you are unsure which direction I want, show me 2 or 3 specific
   reference links from here rather than describing options in the abstract.
3. Check the licence of every font, pattern, or asset before it ships.

