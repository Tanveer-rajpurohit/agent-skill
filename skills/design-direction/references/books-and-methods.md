# Books and methods, distilled into rules

Paraphrased rules from the canon of brand and visual design. Each rule names its source so it can be checked. Tag key: [F] fetched or searched this session (URL in `sources.md`), [K] from established knowledge of the book, not re-read this session. Nothing here is quoted text.

## 1. Concept (brief to an unexpected idea)

1. **Five phases, in order** [F, Wheeler, Designing Brand Identity]: research, clarify strategy, design identity, create touchpoints, manage assets. Do not draw before the strategy line exists; do not ship before the touchpoints are tested on real applications.
2. **Brand is the gut feeling of the audience, not the logo** [K, Neumeier, The Brand Gap]. Write what the person should feel in one sentence; every visual choice must push toward it.
3. **Differentiate or die** [K, Neumeier]. Answer three questions: who you are, what you do, why it matters. If a rival could say the same sentence, keep sharpening. The swap test in `brand-direction.md` is the visual version.
4. **Collaborate and test with the audience** [K, Neumeier]. Prototype the identity on three real touchpoints (hero, app icon, invoice or package) before calling it done.
5. **Keep the mark simple, relevant, memorable, adaptable, timeless, and focused on one idea** [K, Airey, Logo Design Love]. Test at 16px and on a billboard; draw it in 10 seconds from memory.
6. **Sketch wide on paper before software** [K, Airey]. Fifty rough marks, then three refined. Software makes the first idea look finished too early.
7. **Find the idea in the subject's own world** [K, Pentagram partner practice, Michael Bierut's How to]. The best identities come from a fact about the client (a building, a product's shape, a word in the name), not from a style.
8. **A system beats a logo** [K, Wolff Olins, e.g. the 2012 London identity; Collins rebrands]. Define behaviours (how the mark moves, crops, changes colour, holds content) so the brand can flex across hundreds of uses and still read as one.
9. **Write a provocation, then a principle** [K, Collins method]. Turn the strategy into a short tension ("calm machine", "a library that moves") and design to the tension; tensions produce the unexpected answer, adjectives do not.

## 2. Grid and layout

1. **Derive the grid from the text** [F, Muller-Brockmann, Grid Systems]. Baseline from body leading, row heights as whole multiples of the baseline, gutters equal to one line. A grid that ignores the text is decoration.
2. **Modular fields** [F, Muller-Brockmann]. Columns plus rows make modules; images and text blocks occupy whole modules. Pick 4, 6, 8, 12 columns by content, not habit.
3. **Asymmetry with order** [K, Swiss style]. Left-aligned flush columns with a deliberate empty column create tension that a centred layout never does.
4. **Layout primitives over pages** [F, Every Layout]. Build from Stack, Box, Center, Cluster, Sidebar, Switcher, Cover, Grid, Frame, Reel, Imposter, Icon. Let the browser decide breakpoints through intrinsic sizing (`flex-wrap`, `minmax`, `clamp`) rather than media queries per component.
5. **One measure axiom** [F, Every Layout]. Set `--measure: 60ch` globally and except containers; never exceed it for running text.
6. **Start with too much space, then remove** [F, Refactoring UI]. Space separates groups more cleanly than borders; more space between groups than inside them (proximity, [F] Laws of UX).
7. **Fluid space pairs** [F, Utopia]. Define a min scale at 320px and a max at about 1500px and interpolate; no per-breakpoint overrides.

## 3. Type

1. **Body text first** [F, Butterick, Practical Typography]: 15 to 25px on the web, line spacing 120 to 145 percent, line length 45 to 90 characters. Choose the body face before the display face.
2. **Avoid system fonts and most free fonts for identity** [F, Butterick]. A professional face is the cheapest visible upgrade; the owner's ban list in `typography.md` is stricter.
3. **Caps get tracking** [F, Butterick]: 5 to 12 percent extra on caps and small caps, caps only for under one line. Real small caps only.
4. **Emphasis sparingly** [F, Butterick]. Bold or italic, never both; no underline except links.
5. **Choose a scale and keep to it** [K, Bringhurst, Elements of Typographic Style]. A traditional or modular scale gives sizes that relate; arbitrary sizes read as noise.
6. **Measure 45 to 75, 66 ideal** [K, Bringhurst]. Leading opens up as measure grows.
7. **Type is a body in space** [K, Lupton, Thinking with Type]. Treat letter, line and block as three levels of decision; hierarchy comes from contrast in size, weight, colour, position and space, not size alone.
8. **Hierarchy through weight and colour, not only size** [F, Refactoring UI]. Two weights (regular and semibold or bold) and two or three text colours (ink, muted, faint) carry most interfaces.
9. **Fluid type scale** [F, Utopia]. Small screen ratio around 1.2, large screen around 1.333, map elements to scale steps (h2 is always step 4).

## 4. Colour

1. **Colour is relative** [K, Albers, Interaction of Color]. The same swatch reads differently on different grounds; judge every colour in place, on the real layout, beside its neighbours.
2. **One colour can look like two, two can look like one** [K, Albers]. Exploit it on purpose (a muted accent glows on a dull field) and test it on purpose (states that look identical in context fail).
3. **Shades defined up front** [F, Refactoring UI]. 5 to 10 shades per hue: pick base, darkest, lightest, fill the gaps by eye. Greys need 8 to 10 steps.
4. **Design in greyscale first** [F, Refactoring UI]. Hierarchy should work before colour arrives; colour then reinforces, it does not rescue.
5. **Perceptual colour space** [F, Evil Martians OKLCH]. Build ramps in OKLCH so equal L steps look equal; derive hover with relative colour (`oklch(from var(--accent) calc(l + 0.1) c h)`); keep sRGB default and wrap P3 in `@media (color-gamut: p3)`.
6. **Contrast by two measures** [F, WCAG 2.2 and APCA]. WCAG 4.5:1 is the legal floor; APCA Lc 90 preferred for body, Lc 75 minimum for body at 18px, Lc 60 for other readable text at 24px regular or 16px bold.

## 5. Hierarchy and behaviour

1. **Squint, then de-emphasise** [F, Refactoring UI]. Make secondary things quieter instead of making primary things louder.
2. **One standout per view** [F, Von Restorff, Laws of UX]. The memorable element only works if it is alone.
3. **Fewer choices per step** [F, Hick, Choice Overload]. One primary CTA per section; group the rest.
4. **Big, close targets** [F, Fitts]. Primary actions large and near the thumb or cursor path.
5. **Respond inside 400ms** [F, Doherty Threshold]. Feedback on every action within that window.
6. **Peak and end** [F, Peak-End Rule]. Spend the motion budget on one peak moment and the final CTA or confirmation.
7. **Familiar patterns** [F, Jakob's Law]. Navigation, forms and pricing behave like the web; novelty goes into the visual idea, not the controls.
8. **Group by region and proximity** [F, Common Region, Proximity]. A frame or a gap beats a label.

## 6. Brand system

1. **Name the parts** [K, Wheeler]: mark, wordmark, colour, type, imagery, voice, motion, sound. Each gets a rule and a reason in DESIGN.md.
2. **Touchpoint test** [F, Wheeler phase 4]. Apply the system to at least five real artefacts (site hero, social card, app icon, email, document) before freezing.
3. **Governance** [F, Wheeler phase 5]. Tokens, a usage page and do and don't examples; a brand without rules drifts in six months.
4. **Flexible, not loose** [K, Wolff Olins, Collins]. Fix two or three constants (type, one colour, one shape) and let imagery and layout vary.
5. **Mark small, world big** [observed in owner references, `visual-references.md` web section]. A compact mark over a rich image world reads as confident; a big logo reads as insecure.
