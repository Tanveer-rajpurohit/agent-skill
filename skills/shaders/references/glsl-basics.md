# GLSL basics

Sources: https://thebookofshaders.com , https://iquilezles.org/articles/

## Fullscreen quad (WebGL2)
```glsl
#version 300 es
in vec2 aPos; out vec2 vUv;
void main(){ vUv = aPos*0.5+0.5; gl_Position = vec4(aPos,0.,1.); }
```
Draw one triangle `[-1,-1, 3,-1, -1,3]` instead of two to skip the diagonal seam.

## Aspect-correct uv
```glsl
vec2 p = (vUv - 0.5) * vec2(uRes.x/uRes.y, 1.0);
```

## Hash and value noise
```glsl
float hash(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float vnoise(vec2 p){
  vec2 i=floor(p), f=fract(p); vec2 u=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),u.x), mix(hash(i+vec2(0,1)),hash(i+1.),u.x), u.y);
}
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<5;i++){ s+=a*vnoise(p); p=p*2.02+17.; a*=.5; } return s; }
```
Domain warp (iq "warp"): `fbm(p + 4.0*vec2(fbm(p), fbm(p+5.2)))`.
Keep octaves at 4 to 5 on fullscreen passes.

## SDFs (iq distfunctions2d)
```glsl
float sdCircle(vec2 p, float r){ return length(p)-r; }
float sdBox(vec2 p, vec2 b){ vec2 d=abs(p)-b; return length(max(d,0.))+min(max(d.x,d.y),0.); }
float sdSegment(vec2 p, vec2 a, vec2 b){ vec2 pa=p-a, ba=b-a; float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.); return length(pa-ba*h); }
float smin(float a, float b, float k){ float h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25; }
```
Antialias any SDF: `float aa = fwidth(d); float m = 1. - smoothstep(-aa, aa, d);`

## Cosine palette (iq palettes)
```glsl
vec3 palette(float t, vec3 a, vec3 b, vec3 c, vec3 d){ return a + b*cos(6.28318*(c*t+d)); }
// iridescent: palette(t, vec3(.5), vec3(.5), vec3(1.), vec3(0.,.33,.67))
```

## Mask idea (owner)
```glsl
float r = uProgress * 1.6 + (fbm(p*3.) - .5) * .15;   // noisy growing radius
float mask = smoothstep(r, r - .02, length(p - uClick));
vec3 col = mix(sheet, scene, mask);
```

## WGSL equivalents
`fract`, `mix`, `smoothstep`, `fwidth` exist; vectors are `vec2f`; no implicit
int/float casts. In three TSL use node functions (`mx_noise_float`, `uv()`, `time`).
