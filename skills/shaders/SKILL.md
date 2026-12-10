---
name: shaders
description: Use when writing GLSL or WGSL shaders, WebGL or WebGPU code, three.js, React Three Fiber or drei scenes, image effects (ASCII, halftone, dither, duotone, pixel sort, glitch), noise or iridescent gradients, cursor trails and pointer effects, postprocessing passes, or a 3D hero. Covers picking CSS/SVG vs canvas2d vs WebGL vs WebGPU, progressive enhancement gating, performance budgets, DPR caps, reduced motion and a11y.
---

# Shaders

Shader work for the web, written to the owner's patterns. Load one reference
at a time:

| Need | Read |
|---|---|
| SDF, noise, fbm, palettes, hash | `references/glsl-basics.md` |
| ASCII, halftone, dither, duotone, pixel sort, glow cards | `references/image-effects.md` |
| R3F canvas, ShaderMaterial, drei, postprocessing, TSL | `references/r3f-setup.md` |
| Budgets, DPR, reduced motion, offscreen pause, a11y | `references/performance-a11y.md` |
| Static fallback, capability gate, lazy heavy module | `references/gating.md` |
| Links | `references/sources.md` |

## Decision tree

```text
Is the effect static or a simple loop on one element?
├─ yes ─> CSS (filter, mix-blend-mode, gradients, @property) or SVG filter
│         (feTurbulence, feDisplacementMap, feColorMatrix for duotone)
└─ no: per-pixel work driven by time, pointer or an image?
   ├─ coarse grid (< ~5k cells), text glyphs, no blur ─> canvas2d
   │    (ASCII drawn with fillText from a pre-sampled small buffer)
   └─ full-res per-pixel, blur, noise, feedback, 3D
      ├─ one fullscreen quad, no scene ─> raw WebGL2 (owner: CaseMediaCanvas)
      ├─ meshes, camera, lights, React app ─> R3F + drei (owner: comic/reference)
      └─ compute, huge particle counts, storage buffers
           ─> three WebGPURenderer + TSL, WebGL2 fallback is automatic
```

Pick the lowest rung that holds. A CSS blur with a conic gradient covers most
"iridescent glow card" looks (reference 173001/173007) without a canvas.

## Hard rules

1. **Static first.** Server-render a poster image or CSS gradient that looks
   finished. The canvas fades in on top only after the first frame draws.
2. **Gate separately from the heavy module.** A tiny gate checks WebGL2 or
   WebGPU, `prefers-reduced-motion`, `(pointer: fine)` for cursor effects,
   `saveData`, and low GPU tier, then `import()`s the shader module. No three.js
   in the main bundle for a decorative effect.
3. **DPR cap.** `Math.min(devicePixelRatio, 2)` hard ceiling; 1.5 for
   fullscreen fragment-heavy passes, 1.0 on low tier. Owner uses 1.35 / 1.5.
4. **Pause when unseen.** IntersectionObserver plus `visibilitychange` stop the
   rAF loop (R3F: `frameloop="demand"` or `"never"`). Unmount offscreen canvases
   that hold big textures.
5. **Reduced motion.** Render one still frame, no loop, no pointer trail.
6. **A11y.** Canvas is `aria-hidden="true"` and `pointer-events-none` unless it
   is the interaction. Real text stays in the DOM. Never put meaning only in a
   shader.
7. **Budget.** Under 4 ms GPU per frame on a mid laptop; no `getImageData` in
   the loop; no per-frame allocations; precompile with
   `KHR_parallel_shader_compile` and compile only the variant in use.
8. **Glyph and dot effects.** Cells 6 to 10 CSS px, animate glyph change at
   8 to 12 steps/s (quantise time), not 60.
9. **Colour.** Work in linear, output sRGB. three: `texture.colorSpace =
   SRGBColorSpace` for colour maps only.
10. Slop rules from `your global agent instructions file` apply: no purple-to-blue blends, no grain
    everywhere, no cursor glow follower unless asked.

## Owner patterns (with evidence)

- **Everything is a mask 0..1** mixing A to B: ink wave from click distance vs
  noisy radius, trails from ping-pong textures, halftone from cell distance vs
  tone radius. `D:\coding\Web.Dev\learn\shaders\comic\PLAN.md`.
- **GSAP animates numbers, numbers are uniforms.** `comic/reference/src/gl/SharedUniforms.tsx`, `wave.ts`.
- **Shader chunks as TS template strings** tagged `/* glsl */`:
  `comic/reference/src/shaders/chunks/{noise,halftone,inkWave,trail,filters,color}.ts`,
  `D:\coding\claude\src\world\shaders\{noise,reveal,posters}.ts`.
- **Ping-pong feedback for pointer trails** with segment distance, exp decay,
  speed clamp: `comic/reference/src/gl/trailSim.ts`,
  `claude/src/components/CaseMediaCanvas.tsx` (FLOW_SIZE 256, FADE_RATE 1.9).
- **GPU tier helpers** `isMobileOrTablet`, `isIntegratedOrLowGpu`,
  `isFirefoxBrowser`: `claude/src/world/gpuTier.ts`; used to pick DPR in
  `claude/src/estate/EstateExperience.tsx` (`dpr={[min, max]}`).
- **Lazy single-variant compile** to avoid ANGLE/D3D11 stalls:
  header comment in `CaseMediaCanvas.tsx`.
- **Fixed overlay canvas** `aria-hidden`, `pointer-events-none fixed inset-0`:
  `CaseMediaCanvas.tsx:1012`, `WriteInCanvas.tsx:373`.
- **Reduced motion check** via `matchMedia` before starting loops:
  `MenuPortalCanvas.tsx:182`, `CaseMediaCanvas.tsx:548`.
- **Filters** Grey, Manga, Ink (Sobel), CMYK screen angles:
  `comic/docs/phases/07-filters.md`. Production checklist:
  `comic/docs/phases/08-production.md`.
- **Stack** Vite or Next, React 19, R3F 9, three 0.186, GSAP + `@gsap/react`,
  Tailwind 4, pnpm.

## Effects the owner likes (reference screenshots)

- ASCII/glyph glitch over a blurred photo, with horizontal smeared slices
  (172956): glyph grid + row-band displacement, see image-effects.md.
- Halftone particle figures (173013): image luminance drives dot radius.
- Iridescent blurred glow cards (173001, 173007): conic/palette gradient,
  heavy blur, slow hue drift.
- Dithered motion-blurred photo (172946): ordered Bayer dither + directional blur.

## Workflow

1. Pick the rung from the tree. Write the static fallback first.
2. Write the gate, then the lazy module. Uniforms in one shared object.
3. Write the shader from chunks. Quantise time for glyph effects.
4. Wire pause, DPR cap, reduced motion. Check GPU time in DevTools Performance.
