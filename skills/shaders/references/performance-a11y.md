# Performance and a11y

## Budget
| Item | Target |
|---|---|
| GPU frame | < 4 ms mid laptop, < 8 ms phone |
| DPR | min(dpr, 2); 1.5 fullscreen fragment; 1.0 low tier |
| fbm octaves fullscreen | 4 to 5 |
| Post passes | 2 to 3 |
| Sim textures | 256 square, HalfFloat |
| Shader JS chunk | lazy, not in main bundle |
| Glyph animation | 8 to 12 steps/s |

Fill cost scales with pixels: 1440x900 at DPR 2 is 5.2M px; at 1.5 it is 2.9M (44% less).

## Loop control
```ts
let raf = 0, visible = true, inView = true;
const loop = (t: number) => { draw(t); raf = requestAnimationFrame(loop); };
const sync = () => { cancelAnimationFrame(raf); if (visible && inView) raf = requestAnimationFrame(loop); };
document.addEventListener("visibilitychange", () => { visible = !document.hidden; sync(); });
new IntersectionObserver(([e]) => { inView = e.isIntersecting; sync(); }).observe(canvas);
```
R3F: toggle `frameloop` between `"always"` and `"never"`, or `invalidate()` with `"demand"`.

## Rules
- No `getImageData`/`readPixels` per frame. Sample images on the GPU.
- No allocations in `useFrame` (reuse Vector3, arrays).
- Resize with ResizeObserver, debounce, set canvas size from clientWidth * dpr.
- Compile only the variant used; `KHR_parallel_shader_compile` to poll status (owner CaseMediaCanvas).
- Dispose textures, geometries, render targets on unmount. Handle `webglcontextlost`: show static fallback.

## Reduced motion
```ts
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
if (reduce) { draw(0); return; } // one still frame, no pointer trail
```
Listen for `change` so toggling at runtime stops the loop.

## A11y
- `<canvas aria-hidden="true" class="pointer-events-none">` for decoration.
- Text stays real DOM text; meet WCAG AA contrast against the worst frame.
- No flashing over 3 times per second (WCAG 2.3.1); glitch effects stay under this.
- Interactive canvas: keyboard path and visible focus, plus a DOM equivalent.
