# Colour

Nothing here is a default. The lists are raw material; the product decides.

## Choose

1. **Start from the subject.** Its materials, setting, time of day, existing
   brand and packaging. A storage app can take colour from cardboard and clay; a
   comic can sit on paper because it is printed on paper.
2. **Check the category.** Note the ground and accent of 3 to 5 real competitors.
   Match them only where users rely on the convention (red for danger, a bank
   that must look like a bank). Otherwise move away on purpose.
3. **Choose the ground family first,** because it covers most of the page:
   cool white, neutral white, warm white, pale tint, mid-tone, full-strength hue,
   coloured dark, near-black. Consider at least three families per brief.
4. **Then ink, then one accent** that differs in hue and temperature. Add a
   second accent only if it has a job.
5. **Judge it on the real layout** with the real image, not as swatches.
6. **Measure every pair** with `scripts/contrast.py` and record the ratios.

## Hues to draw from

Alphabetical, so the order means nothing. Ratios are WCAG contrast with
`#161617` / with white. Take one, shift it, or ignore the list.

| Colour | Hex | Dark / white | What it can do | Limits |
|---|---|---|---|---|
| Aqua Splash (Pantone 14-4812) | `#85CED1` | 10.1 / 1.8 | Ground or large panel: water, health, travel, summer | Dark text only |
| Cloud Dancer (Pantone 11-4201) | `#F0EEE9` | 15.6 / 1.2 | Quiet warm-neutral ground for objects and photography | Sits next to the cream default; needs a reason |
| Ember | `#E2582B` | 4.9 / 3.7 | Signal, one action, heat, food | White text only when large; on cream it becomes default D1 |
| Fog | `#F1F2F6` | 16.2 / 1.1 | Cool ground for tools, data, long sessions | Goes flat without one strong element |
| Graphite | `#161617` | - / 18.1 | Ink, or a neutral dark ground for media and studio tools | With one bright accent it becomes default D7 |
| High-vis yellow | `#F3EA2F` | 14.3 / 1.3 | Full ground, wayfinding, sport, logistics, highlight | Never as text on a light ground |
| Lilac | `#E1DAFC` | 13.5 / 1.3 | Pale ground or text on deep red: beauty, learning, culture | Keep away from blue-violet gradients |
| Linen | `#F4F1EA` | 16.0 / 1.1 | Paper, craft, archives | This exact hex is Claude's own habit. Last choice, never with a serif and orange |
| Oxblood | `#440001` | 1.1 / 16.9 | Coloured dark ground or ink: hospitality, fashion, night | Check on poor screens; reads as black when small |
| Olive | `#9A9A76` | 6.3 / 2.9 | Mid-tone fill, packaging, outdoors | Not for text on light |
| Sea foam | `#8FCFC6` | 10.3 / 1.8 | Soft accent on dark, calm panel, care | Dark text only |
| Steel blue | `#9DADC4` | 7.9 / 2.3 | Secondary panels, charts, weather, engineering | Not for text on light |
| Stone | `#6B6A66` | 3.3 / 5.4 | Secondary text on light grounds | 4.7 on Cloud Dancer, 4.0 on Lilac: check |
| Wine | `#621422` | 1.4 / 12.8 | Ink with warmth, deep panel, primary action | One deep red per page, this or Oxblood |

Hex values for the two Pantone names are third-party screen approximations. Use a
physical chip for print.

## Seven ways these can combine

Illustrations of range, not presets. They differ in ground on purpose. Ratios are
for the text pair named.

| Ground | Text | Second and accent | Could suit |
|---|---|---|---|
| Fog | Graphite 16.2 | Steel panels, Ember for one urgent state | Operations, finance, admin |
| Oxblood | Lilac 12.5 | Olive details 5.8 | Perfume, restaurants, music |
| Aqua Splash | Oxblood 9.4 | Cloud Dancer panels | Swimming, clinics, travel |
| High-vis yellow | Graphite 14.3 | Wine actions 10.1 | Sport, freight, festivals |
| Lilac | Wine 9.5 | Yellow highlight behind text | Learning, community, publishing |
| Graphite | Cloud Dancer 15.6 | Sea foam 10.3, Olive secondary 6.3 | Audio, camera, studio tools |
| Olive | Graphite 6.3 | Cloud Dancer panels, Wine actions on them 11.0 | Garden, outdoor gear, grocers |

More to browse: the `feralui` MCP `find_colors` (traditional Japanese colours),
photographs of the subject, its packaging, its workplace.

## Rules that hold for any palette

- Hold one ground across most of the page. One or two contrast bands at most.
- Name by role (`surface`, `surface-raised`, `surface-inset`, `ink`, `ink-muted`,
  `primary`, `accent`, `line`, `danger`). Components never use raw hex.
- Tint neutrals slightly toward the main hue. Pure white and pure black are fine
  when chosen.
- Keep saturated status colours for real status, always with an icon or label.
- Gradients are for light and atmosphere, never on text, buttons or metrics.
- When a photo or painting leads, sample the ground from it and take the accent
  from its smallest strong area.
- Text over an image sits in a calm zone; measure at that exact spot.

## Working in OKLCH

Equal lightness steps look equal, so build ramps by changing L and C at a fixed
hue. Hover and active: shift L by about 0.06. Tints and lines: `color-mix`.

```css
:root {
  --surface: oklch(96% 0.01 var(--hue));
  --ink: oklch(22% 0.03 var(--hue));
  --line: color-mix(in oklab, var(--ink) 14%, transparent);
}
```

Draw 5 to 10 shades per hue. Default to sRGB, add P3 inside
`@media (color-gamut: p3)`. Lightness above about 0.87 usually takes dark text,
but only a contrast check proves it.

## Contrast

WCAG 2.2: body 4.5:1, large text (24px, or 19px bold) 3:1, UI edges and focus
rings 3:1. APCA is a useful second opinion on dark themes (Lc 75 minimum for
body), not the compliance standard.

`python scripts/contrast.py --pairs "#161617:#F1F2F6" "#E1DAFC:#440001"`
