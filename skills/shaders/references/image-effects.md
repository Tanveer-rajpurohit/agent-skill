# Image effects

Codrops tutorials: https://tympanus.net/codrops/tag/shaders/ ,
ASCII: https://tympanus.net/codrops/?s=ascii , halftone/dither: https://tympanus.net/codrops/?s=dithering

All recipes sample `uImage` with uv and output to a fullscreen quad.

## ASCII (GPU, glyph atlas)
Bake a 1-row atlas of N glyphs sorted by ink density (` .:-=+*#%@`) into a texture once.
```glsl
uniform sampler2D uImage, uAtlas; uniform vec2 uRes; uniform float uCell, uGlyphs, uStep;
void main(){
  vec2 px = vUv*uRes; vec2 cell = floor(px/uCell);
  vec2 cuv = (cell+.5)*uCell/uRes;
  vec3 c = texture(uImage,cuv).rgb;
  float l = dot(c, vec3(.2126,.7152,.0722));
  float idx = floor(l*(uGlyphs-1.) + .5);
  vec2 g = fract(px/uCell);
  float ink = texture(uAtlas, vec2((idx+g.x)/uGlyphs, g.y)).r;
  outColor = vec4(c*ink, 1.);
}
```
`uCell` 6 to 10 css px times DPR. Flicker: `uStep = floor(time*10.)` fed to a hash per cell.

## Glitch slices (172956 look)
```glsl
float band = floor(vUv.y*40.); float on = step(.85, hash(vec2(band, uStep)));
vec2 uv = vUv; uv.x += on * (hash(vec2(band,uStep+1.))-.5)*.2;
uv.x = mix(uv.x, floor(uv.x*120.)/120., on); // stretched columns
```
Composite ASCII only where a second mask is on, over a blurred photo.

## Halftone (rotated grid, owner phase 02)
```glsl
float halftone(vec2 px, float tone, float cell, float ang){
  mat2 R = mat2(cos(ang),-sin(ang),sin(ang),cos(ang));
  vec2 q = R*px/cell; vec2 f = fract(q)-.5;
  float r = sqrt(1.-tone)*.7;            // area matches darkness
  float d = length(f)-r; float aa = fwidth(d);
  return 1.-smoothstep(-aa,aa,d);
}
```
CMYK: run per channel at 15, 75, 0, 45 degrees. Particle figures (173013): use
instanced points, size from sampled luminance, positions from the grid.

## Ordered dither (Bayer 4x4)
```glsl
float bayer4(vec2 p){ ivec2 i=ivec2(mod(p,4.)); int m[16]=int[16](0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5); return float(m[i.y*4+i.x])/16.; }
float l = dot(texture(uImage,vUv).rgb, vec3(.299,.587,.114));
float v = step(bayer4(gl_FragCoord.xy/uPix), l);
outColor = vec4(mix(uDark,uLight,v),1.);
```
`uPix` 2 to 3 for a chunky look. For 172946, blur along a direction first (8 taps).

## Duotone
```glsl
float l = dot(c, vec3(.2126,.7152,.0722)); vec3 o = mix(uShadow, uHighlight, smoothstep(.05,.95,l));
```
CSS fallback: SVG `feColorMatrix type="saturate" values="0"` then `feComponentTransfer` table.

## Pixel sort (cheap fake)
True sorting needs compute (WebGPU) or many passes. Fake: per column, threshold
luminance, and in bright spans sample from `uv.y - smear*mask` with a fixed run length.

## Iridescent glow card (CSS first)
```css
.glow{position:relative;isolation:isolate}
.glow::before{content:"";position:absolute;inset:-20%;z-index:-1;filter:blur(48px);
  background:conic-gradient(from var(--a),#f5c16c,#e86a5c,#4fb3a9,#f5c16c);animation:spin 12s linear infinite}
@property --a{syntax:"<angle>";initial-value:0deg;inherits:false}
@keyframes spin{to{--a:360deg}}
@media (prefers-reduced-motion:reduce){.glow::before{animation:none}}
```

## Editorial Hero Compositing (photo + subtle canvas/halftone)

When a shader serves typography on an atmospheric landing hero, choose one of two restrained approaches instead of loud raw CG:
1. **Halftone sea screen + calm scrim**: drive wave luminance `lum = clamp(swell * 0.62 + foam * 0.28 + centerMist * 0.38, 0.0, 1.0)` through a crisp circular dot screen (`cell = max(5.0, min(res) / 140.0)`, `radius = sqrt(lum) * 0.56`) from deep navy (`#05141f`) to pale sea mist foam (`#c2e8eb`), paired with a wide smooth scrim so centered or left-aligned display type sits effortlessly over calm dark water.
2. **Photo-integrated contour lines (`mix-blend-mode: screen`)**: layer a full-bleed photograph with a soft veil (`rgba(0,0,0,0.27)`), then overlay a `pointer-events-none` Canvas2D drawing subtle low-alpha (`0.06` to `0.18`) drifting swell contour curves with `mix-blend-mode: screen; opacity: 0.55`. Keep DPR `<= 1.5-2`, pause offscreen, and stop animation on `prefers-reduced-motion` while rendering a static still frame over the photograph.
