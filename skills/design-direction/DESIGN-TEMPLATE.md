---
version: alpha
name: "{{Project name}}"
description: "{{One sentence: what it is, for whom, the visual idea}}"
colors:
  # Role names, not appearance names. 4 to 6 core values, rest derived.
  surface: "{{#hex, chosen for this product}}"
  surface-raised: "{{#hex}}"
  surface-inset: "{{#hex slightly darker than surface for inputs}}"
  ink: "{{#hex deep, tinted toward dominant hue}}"
  ink-secondary: "{{#hex}}"
  ink-tertiary: "{{#hex}}"
  ink-muted: "{{#hex, 4.5:1 on surface}}"
  primary: "{{#hex dominant hue}}"
  accent: "{{#hex sharp accent, different hue and temperature}}"
  line: "{{#hex or alpha}}"
  danger: "{{#hex}}"
typography:
  display:
    fontFamily: "{{Display face}}"
    fontSize: "{{clamp(2.5rem, 1.2rem + 6vw, 7rem)}}"
    fontWeight: 400
    lineHeight: 1.0
    letterSpacing: "-0.03em"
  heading:
    fontFamily: "{{face}}"
    fontSize: "{{1.5rem}}"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  body:
    fontFamily: "{{Text face}}"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0"
  label:
    fontFamily: "{{face}}"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.02em"
spacing:
  base: 4
  scale: [4, 8, 12, 16, 24, 32, 48, 64, 96, 128]
rounded:
  sm: "{{4px}}"
  md: "{{12px}}"
  lg: "{{24px}}"
  full: "9999px"
components:
  button-primary:
    backgroundColor: "{{colors.primary or colors.ink}}"
    textColor: "{{colors.surface}}"
    rounded: "{{sm, md, lg or full, from the product's own shapes}}"
    padding: "12px 24px"
  card:
    backgroundColor: "{colors.surface-raised}"
    rounded: "{rounded.md}"
    padding: "24px"
---

# {{Project name}} design system

## Overview

Direction in one line: **{{the big idea}}**.
Positioning & audience: {{who, primary job, and link to .agents/product-marketing.md if present}}.
Category convention: {{what the 3 to 5 sites researched share, and whether this follows or breaks it}}.
Directions considered (different ground, type voice and layout):

| Direction | Ground / ink / accent | Type | Layout idea | Chosen or why not |
|---|---|---|---|---|
| {{A}} | {{#hex / #hex / #hex}} | {{faces}} | {{idea}} | {{reason}} |

Defaults avoided: {{the two or three this brief pulled towards}}.
The one memorable element: {{element}}.
Plan review changes: {{what was revised after the swap test}}.

## Colors

Dominant: {{hue and role}}. Accent: {{where it appears, at most 5 to 10 percent}}. Neutrals tinted toward {{hue}}.
Why this ground for this product: {{one line}}.

| Pair | Ratio | Use |
|---|---|---|
| ink on surface | {{n}} | body |
| ink-muted on surface | {{n}} | secondary text |
| surface on primary | {{n}} | buttons |

## Typography

Display: {{face, source, licence}}. Text: {{face, source, licence}}. Mono or third face: {{only if content needs it}}.
Scale ratio {{1.25}}, steps {{6 to 8}}. Measure 45 to 75 characters. Display tracking {{-0.03em}}, labels {{no all caps / caps with +0.08em}}.
Rules: {{no italics for accent words, sentence case, tabular numerals for data}}.

## Layout

Grid: {{12 columns, gutter, frame inset 24/32/48}}. Alignment: {{left}}. Density: {{airy / dense, why}}.
```text
{{ASCII wireframe of the hero and one other view}}
```
Breakpoints: {{360, 768, 1280}}. The one place the grid breaks: {{element}}.

## Elevation & Depth

{{Borders vs shadows vs flat. Exact shadow values. No glass or glow unless it is the idea.}}

## Shapes

{{Radius family, the brand's repeated container shape, icon style: one pack, one stroke width.}}

## Motion

Signature moment: {{what, duration, easing e.g. cubic-bezier(0.22, 1, 0.36, 1)}}. Feedback: 100 to 200ms. Animate transform and opacity only.
Reduced motion: {{what replaces each animation}}. Nothing animates on every section.

## Components

{{Buttons (one primary per view), inputs, cards, navigation, empty/error/loading states. Each with all states.}}

## Voice & Content

Voice: {{three adjectives, two lines it would say, two it never would}}. Active voice, sentence case, no em dashes in marketing copy.
Placeholders use `{{name}}` markers so missing content is obvious.

## Do's and Don'ts

Do: {{5 specific rules from this project}}.
Don't: {{5 specific bans, including the slop patterns this brief is most at risk of}}.
