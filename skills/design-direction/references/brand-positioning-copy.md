# Brand positioning, verbal voice, and conversion copy

Synthesised from marketing context, copywriting, and CRO practices (`product-marketing`, `copywriting`, `cro`). Use before designing landing pages, brand guidelines, pricing pages, or rewriting product copy.

## 1. Shared positioning doc (`.agents/product-marketing.md`)

Check if `.agents/product-marketing.md` exists in the repo first. If it exists, read it (including any **Learnings** log) before asking questions or drafting copy. If it does not exist and the task needs positioning/copy, auto-draft V1 from the repo (`README`, existing pages, `package.json`) and confirm gaps with the user.

Sections to capture (keep concise, verbatim customer phrasing over corporate polish):
1. **Product & Category**: one-liner, what it does, category shelf, pricing/business model.
2. **Audience & JTBD**: target role/stage, primary job to be done, trigger scenarios.
3. **Pain & Cost**: what breaks today and what it costs (time, money, risk).
4. **Competitive Landscape & Differentiation**: direct, secondary, and indirect alternatives + the concrete mechanism that makes this different.
5. **Switching Dynamics (JTBD Four Forces)**: Push (frustrations) + Pull (appeal) vs Habit (inertia) + Anxiety (switching fear).
6. **Objections & Anti-Personas**: top 3 buyer objections with honest answers + who is NOT a fit.
7. **Brand Voice**: 3-5 voice attributes (each with "means / does not mean / real example"), tone shifts (landing vs docs vs error states), owned terms vs banned words.
8. **Proof & Conversion Goal**: real metrics/customers/testimonials (never invented), single primary CTA goal.
9. **Learnings**: dated table of tested angles/copy that won or failed so later edits do not repeat losing bets.

## 2. Copywriting protocol

### Diagnose the input first
| Situation | Input | Action |
|---|---|---|
| **A. Blank or slop** | One-line ask or generic company-speak | Build the argument from `product-marketing.md` / `DESIGN.md`. Latitude on angle, zero fabrication on facts |
| **B. Real voice present** | Rough draft with a real point of view | Preserve the author's argument and vocabulary ("stuff"/"ship" stays "stuff"/"ship"); fix buried lead, structure, and AI tells |
| **C. Point edit** | "Tighten this headline" | Change only what was asked plus minimal fit around it |

### Draft and verify
1. **Decompose and lock**: Draft headline, subhead, primary CTA, each section heading/body, and proof separately. Generate 2-3 candidates for the headline and CTA, cut the weakest, sharpen the winner, then check flow end-to-end.
2. **Three-question gate** (apply to every key line):
   - Can the reader picture it (concrete object/scene, not abstraction)?
   - Can it be proven true or false (falsifiable claim, not "best-in-class")?
   - Could a rival paste this exact line without changing a word (swap test)?
3. **Claims must be supportable**: Never invent numbers, logos, testimonials, or unverified guarantees ("bank-grade", "always up to date"). If a requested claim lacks evidence, decline it, offer the closest truthful phrasing, and state what evidence unlocks it (or mark `{{metric}}`).
4. **Leave-it-alone test**: Revert any edit in B/C that is merely different rather than measurably clearer.
5. **Zero AI tells**: No `not X, it's Y` staging, no forced triads, no em dashes (`—` or ` -- `), no buzzwords (`seamless`, `elevate`, `supercharge`, `unleash`, `effortless`, `cutting-edge`), no exclamation marks.

## 3. Page & conversion CRO check

Audit marketing and pricing pages in impact order:
1. **5-second clarity**: Visitor immediately sees what it is, who it is for, and the outcome without decoding metaphors.
2. **Headline + subhead**: Specific outcome + mechanism + audience; mirrors ad/search intent if applicable.
3. **One primary CTA**: Verb + what they get (`Start free trial`, `Book a demo`, `Run local scan`), never `Submit` or `Learn more`. Do not place competing primary actions side by side above the fold.
4. **Proof next to claims**: Place numbers, live product UI, or attributed quotes directly beside the claim they back, not buried at the footer.
5. **Objection & risk handling**: Address pricing/setup/lock-in objections in-page (FAQ, free tier, cancel terms, honest "in progress" trust notes).
6. **Form friction**: Minimum required fields, inline validation, clear next step after submit.
