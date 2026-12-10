# Gating (progressive enhancement)

Pattern from the `shaders` npm package (attribution unverified):
static fallback first, a tiny gate, then a heavy lazy module.
https://www.npmjs.com/package/shaders

## Layers
```text
[static poster / CSS gradient]  always rendered, SSR
        │
[gate.ts] ~1 KB: capability + preference + visibility checks
        │ pass
[import("./heavy")] three / shader code, mounts canvas over fallback
```

## Gate
```ts
export type GateResult = { ok: true; webgpu: boolean } | { ok: false; reason: string };
export async function canRunShader(opts: { needsPointer?: boolean } = {}): Promise<GateResult> {
  if (typeof window === "undefined") return { ok: false, reason: "ssr" };
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return { ok: false, reason: "motion" };
  if (opts.needsPointer && !matchMedia("(pointer: fine)").matches) return { ok: false, reason: "pointer" };
  const conn = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection;
  if (conn?.saveData) return { ok: false, reason: "save-data" };
  const webgpu = "gpu" in navigator && (await (navigator as Navigator & { gpu: { requestAdapter(): Promise<unknown> } }).gpu.requestAdapter()) != null;
  if (!webgpu && !document.createElement("canvas").getContext("webgl2")) return { ok: false, reason: "no-gl" };
  return { ok: true, webgpu };
}
```
Owner adds `isIntegratedOrLowGpu()` from `claude/src/world/gpuTier.ts` to lower quality rather than refuse.

## React mount
```tsx
"use client";
import { useEffect, useRef, useState, type ComponentType } from "react";
import { canRunShader } from "./gate";
export function ShaderHero({ poster }: { poster: string }) {
  const ref = useRef<HTMLDivElement>(null);
  const [Heavy, setHeavy] = useState<ComponentType | null>(null);
  const [inView, setInView] = useState(false);
  useEffect(() => {
    const io = new IntersectionObserver(([e]) => setInView(e.isIntersecting), { rootMargin: "200px" });
    if (ref.current) io.observe(ref.current);
    return () => io.disconnect();
  }, []);
  useEffect(() => {
    if (!inView || Heavy) return;
    let alive = true;
    canRunShader().then(async (g) => {
      if (!g.ok || !alive) return;
      const m = await import("./HeavyShader");
      if (alive) setHeavy(() => m.default);
    });
    return () => { alive = false; };
  }, [inView, Heavy]);
  return (
    <div ref={ref} className="relative">
      <img src={poster} alt="" className="absolute inset-0 h-full w-full object-cover" />
      {Heavy && inView && <div aria-hidden className="absolute inset-0"><Heavy /></div>}
    </div>
  );
}
```
Unmounting when out of view frees GPU memory; the module stays cached.
Fade the canvas in only after its first frame renders, so there is no blank flash.
