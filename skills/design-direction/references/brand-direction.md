# Brand direction method (brief to a distinctive visual idea)

Synthesised from the Anthropic frontend-design skill, `product-marketing`/`copywriting` protocols, and studio identity practice (positioning statements, moodboards, concept territories). Paraphrased, not quoted.

## 1. Frame the brief (10 minutes)

Write five lines before any visual thinking:
1. **Subject.** What it is, concretely. Materials, vocabulary, setting.
2. **Audience.** One specific person.
3. **Job.** What they must do or feel in the first three seconds.
4. **Constraints.** Channels, print or screen, languages and scripts, licences, performance budgets.
5. **Anti-goals.** Three things it must not look like (competitor cues, the user's bans, current AI defaults in `../../frontend/references/slop-rules.md`).

Positioning in one sentence: for [audience], [brand] is the [category] that [difference] because [reason to believe]. If you cannot write the reason to believe, the visual idea will be decoration.

## 2. Find the obvious, then leave it

1. Write the obvious idea first (the first picture the brief's keywords produce: chai gets awning and glass, fintech gets blue and a shield, AI gets a glowing orb). Label it OBVIOUS. It is a rejected baseline, not a candidate.
2. Generate **four ideas from different territories**. Useful territories:

| Territory | Question | Example output |
|---|---|---|
| Material | What is it physically made of or made with? | Print, ink, concrete, enamel, thread |
| Vernacular | What visual language already exists in its world? | Timetables, ledgers, field guides, hazard signs |
| Metaphor | What is it like, away from its category? | A catalogue, a map, a score, a flight deck |
| Format | What shape could the experience take? | A walk-through, a specimen sheet, a receipt |
| Constraint | What if one thing were forbidden? | One colour, one weight, no images |

3. Each idea gets: a one-line name, the signature visual move (what you would screenshot), the type and colour implication, and the risk.
4. Pick the one that passes the **swap test** (replace the brand name with a rival's and see how much must change; a lot is good), the **subject test** (a visual choice that exists only because of this subject), and the **squint test** (one thing still stands out).
5. Say why the others lost. A good direction line is one image plus one form of presentation, for example "a harbour at 5am, set like a tide table".

Calibration: output tends to fall into three traps: the warm SaaS look (cream,
serif, terracotta), defensive engineering grey (steel boxes, mono telemetry in
every section), and the studio kit (pale ground, smooth scroll, numbered rows,
giant footer wordmark). Landing in any of them means redoing step 2 from the
subject's real world.

## 2a. Match register to subject (Editorial vs Technical)

Decide how the brand talks before how it looks, and let layout follow:

- **Feeling-led** (consumer, culture, food, sport): plain human headings, sensory
  proof (photographs, drawings, the object), numbers kept inside the product UI.
- **Evidence-led** (tools, infrastructure, finance, health): the claim, then the
  proof next to it: real screens, tables, benchmarks, limits stated honestly.

Most products sit between the two. Choose the mix from the audience, not from what
the category usually does.

## 3. Moodboard with principles, not surfaces

Collect 20 to 40 images from outside the category (print, architecture, specimens, nature), keep 8. For each, one sentence on the principle taken (proportion, edge tension, texture logic), never the surface. Pull 3 to 6 from `assets/references/` and 1 or 2 from a different category.

## 4. The token plan (Anthropic's two-pass process)

Before code, write a compact plan:
- **Colour:** 4 to 6 named hex values with roles.
- **Type:** faces and the job of each.
- **Layout:** one-sentence concept plus ASCII wireframes, with alignment stated.
- **Principles:** what makes this one unique, and the single memorable element.

Then review the plan against the brief. If a part matches what you would produce for any similar page, revise it and note what changed. Only then build. Spend boldness in one place; cut one accessory before shipping.

## 5. DESIGN.md as the contract

Format (observed on the Firecrawl example at ui-skills.com): YAML frontmatter with `version`, `name`, `description`, then token groups `colors` (flat hex), `typography` (named styles with `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`), `spacing` (numeric scale plus `base`), `rounded` (`sm`, `md`, `lg`, `full`), and `components` that reference tokens with brace syntax like `{colors.primary}`. Prose H2 sections follow: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Motion, Components, Voice & Content, Do's and Don'ts. The template is `DESIGN-TEMPLATE.md`.

Rules that make it useful:
- Tokens carry numbers, prose carries the reason. A rule with no reason gets broken.
- Components reference tokens, never raw hex.
- Put measured contrast in Colors and the reduced-motion twin in Motion.
- Do's and Don'ts are project-specific. "Use whitespace well" is noise; "never put text outside the calm zone" is a rule.
- Date decisions and keep an open-decisions list.
- Code follows the file. When they disagree, change one on purpose.

## 6. Hand-off and critique

Give the `frontend` skill the DESIGN.md path and the mode. After the build, render at desktop and 360px, compare with the nearest reference for finish, rerun the slop checklist, fix the three worst things, repeat once.

## 7. Hero and structure heuristics

- Open with the most characteristic thing in the subject's world: a headline, image, live demo or interactive moment. A big number with a small label plus gradient accent is the default, so use it only when it is truly right.
- Structural devices (rules, numbering, eyebrows, labels) must encode information. Number only real sequences.
- Non-user-triggered motion is for one orchestrated moment. Motion answering a user action is welcome.
- Copy is design: plain, active, sentence case, specific. Errors say what happened and what to do.

## 8. Sourced upgrades (full list in `books-and-methods.md`)

- **Run Wheeler's five phases in order** (research, strategy, identity, touchpoints, assets). Steps 1 and 2 above are phases 1 and 2; do not skip to visuals.
- **Write the gut feeling** (Neumeier, The Brand Gap): one sentence on what the audience should feel. Then the three questions: who, what, why it matters. Rival-swappable answers fail.
- **Write a tension, not adjectives** (Collins-style provocation): "calm machine", "field guide for money". Generate the territories from the tension.
- **Find the fact** (Pentagram practice): one concrete truth about the client (shape of the product, a place, a word in the name) that only this brand owns. The best idea usually grows from it.
- **Design a system, not a logo** (Wolff Olins, Collins): fix 2 or 3 constants (one face, one colour, one shape), define how the mark crops, moves and holds content, let imagery vary.
- **Mark test** (Airey, Logo Design Love): legible at 16px, memorable after one look, drawable from memory, one idea. Sketch 50 roughs before refining 3.
- **Touchpoint proof**: render the direction on hero, app icon, social card, email and one physical item before freezing.
- **An image world is one option:** painting, film photo, pixel scene or render can
  carry the brand with a small mark and quiet UI on top. Type, an object or the
  product itself can carry it too.
