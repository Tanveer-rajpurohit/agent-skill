# R3F setup

Docs: https://r3f.docs.pmnd.rs , https://drei.docs.pmnd.rs ,
https://threejs.org/docs/#api/en/materials/ShaderMaterial ,
https://github.com/pmndrs/postprocessing , https://react-postprocessing.docs.pmnd.rs ,
TSL: https://github.com/mrdoob/three.js/wiki/Three.js-Shading-Language

## Canvas
```tsx
"use client";
import { Canvas } from "@react-three/fiber";
export default function Scene() {
  return (
    <Canvas aria-hidden dpr={[1, 1.5]} gl={{ antialias: false, powerPreference: "high-performance" }}
      frameloop="always" className="pointer-events-none fixed inset-0">
      <FullscreenQuad />
    </Canvas>
  );
}
```
Owner adaptive DPR: `dpr={[isMobile ? 0.75 : 0.85, dpr]}` (EstateExperience.tsx).
drei `<PerformanceMonitor onDecline={() => setDpr(1)} />` lowers it at runtime.

## Fullscreen ShaderMaterial with stable uniforms
```tsx
import { useFrame } from "@react-three/fiber";
import { useMemo } from "react";
import * as THREE from "three";
const vert = /* glsl */ `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`;
const frag = /* glsl */ `uniform float uTime; varying vec2 vUv; void main(){ gl_FragColor=vec4(vUv,.5+.5*sin(uTime),1.); }`;
export function FullscreenQuad() {
  const uniforms = useMemo(() => ({ uTime: { value: 0 } }), []);
  useFrame((_, dt) => { uniforms.uTime.value += dt; });
  return (
    <mesh frustumCulled={false}>
      <planeGeometry args={[2, 2]} />
      <shaderMaterial vertexShader={vert} fragmentShader={frag} uniforms={uniforms} depthWrite={false} />
    </mesh>
  );
}
```
Mutate `.value`; never recreate the uniforms object (causes recompile).
GSAP: `gsap.to(uniforms.uProgress, { value: 1, duration: 1.2 })` (owner pattern).

## Ping-pong (trails, feedback)
drei `useFBO(256, 256, { type: THREE.HalfFloatType })` twice; each frame render
sim into B reading A, swap. Owner: `comic/reference/src/gl/trailSim.ts`.

## Postprocessing
```tsx
import { EffectComposer, Bloom } from "@react-three/postprocessing";
<EffectComposer multisampling={0}><Bloom mipmapBlur intensity={0.6} luminanceThreshold={0.8} /></EffectComposer>
```
Custom pass: extend `Effect` from `postprocessing` with a `mainImage(inputColor, uv, outputColor)` fragment.
Each pass is a fullscreen read+write; keep it to 2 or 3.

## WebGPU + TSL
```ts
import { WebGPURenderer, MeshBasicNodeMaterial } from "three/webgpu";
import { uv, time, sin, vec4, color, mix } from "three/tsl";
const mat = new MeshBasicNodeMaterial();
mat.colorNode = mix(color("#0e2a2a"), color("#f2b25c"), sin(time.add(uv().x.mul(6))).mul(.5).add(.5));
```
In R3F 9: `<Canvas gl={async (props) => { const r = new WebGPURenderer(props as any); await r.init(); return r; }}>`
(the `as any` cast is from the R3F docs; for JSX node materials, `extend(THREE)` with `import * as THREE from "three/webgpu"`).
WebGPURenderer falls back to a WebGL2 backend when `navigator.gpu` is missing.
