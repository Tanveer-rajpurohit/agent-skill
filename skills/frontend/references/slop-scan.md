# Slop scan

The owner's 20 banned patterns (SKILL.md section 2 and global your global agent instructions file) are
authoritative. This file adds greppable detectors and extra tells. Run
`python scripts/slop_scan.py <dir>` first, or the ripgrep block below, then
report `file:line`, pattern, replacement.

Sources for the extra tells: Anthropic's frontend-design skill guidance, and
unslop by Damir Sokolovsky (https://github.com/heydamir/unslop, CC BY 4.0),
adapted and paraphrased here. Run it on source, never on node_modules or build output.

## A. Extra tells (beyond the 20)
| Id | Tell | Replace with |
|---|---|---|
| S1 | One accented word in a headline (span with different colour, weight, italic) | Whole headline in one style |
| S2 | ALL-CAPS tracked labels and eyebrows above headings | Sentence-case label, or nothing |
| S3 | Numbered markers (01, 02, 03) when content is not a sequence | Plain headings |
| S4 | Fade-and-slide-up on every section | Render immediately (see rule 15) |
| S5 | Hover transition on every card | Hover only on clickable cards |
| S6 | Identical rounded cards with the same soft shadow | Vary size, density, and emphasis |
| S7 | Spaced em-dash labels ("Name - Role") | Colon or separate lines |
| S8 | Arrow glyph appended to every link | Arrow only on the primary forward action |
| S9 | Emoji used as icons | Real icon set or none |
| S10 | Heading weight 800 or 900 | 600 or 700 |
| S11 | `transition-all`, `hover:scale-*` on cards | List properties; border or background shift |
| S12 | `animate-pulse` on things that are not live or loading | Static, or a real skeleton |
| S13 | Glow shadows (coloured large blur shadows) | Layered neutral shadow |
| S14 | Greeting headlines ("Welcome back, Alex!") | State or task summary |
| S15 | Fake data: round numbers, John Doe, Acme, lorem | Marked placeholders or believable specifics |
| S16 | Unsourced social proof ("Trusted by 10,000+ teams") | Real, sourced, or removed |
| S17 | Glossy 3D blobs or orbs as decoration | Product imagery, pattern, or nothing |
| S18 | Empty grey-box syndrome on consumer landings (repeated `border-b bg-surface` strips, `tabular-nums` boxes everywhere, zero world photography/art) | Full-bleed world bands, `image-generator` art/photography, macro air (`140px+`), open hero |
| S19 | Checkerboard alternating white/black section flipping (`bg-white` -> `bg-black` -> `bg-white` -> `bg-black`) | One continuous dominant ground with at most 1 to 2 deliberate contrast/primary bands |
| S20 | Dead static UI + unstyled OS chrome (zero GSAP/Lenis scroll life, browser-default blue `::selection`, chunky default scrollbar, native `<select>`) | `Lenis` + `gsap.ticker`, `ParallaxRevealImage`, themed `::selection`, custom `5px` scrollbar, themed dropdowns |

**Confirm hits in context (do not force sterile boxes):** Keep `rounded-full` pill shapes focused (primary CTA or max 1 compact segmented bar/nav pill; flag `rounded-full` pill-itis on tag clouds, badges, or headings). Keep `backdrop-blur` only on a single frosted pill navbar over a full-bleed hero image (glass *cards* are slop). Warm parchment (`#FAF9F5`), soft pearl (`#FEFEFA`), or Veritas stone (`#F1F0EE`) beat dead pure white when paired with strong type scale and cohesive accent mapping.

Not greppable (judge in the browser): S1 partly, S4 intent, S6, S16 truth, S17, S18 visual warmth, S19 checkerboard rhythm, S20 tactile motion feel, rules 4, 8, 10, 18, 19.

## B. Ripgrep block
```bash
# run from the project root; extend -g globs as needed
G='-g *.{tsx,jsx,css,html,md,mdx} -g !node_modules -g !.next -g !dist'
rg -n $G 'bg-clip-text|text-transparent'                          # 2 gradient text
rg -n $G '(from|via|to)-(purple|violet|indigo|fuchsia)-\d+'       # 1 purple/blue gradients
rg -n $G 'border-l-4|border-left:\s*[3-9]px'                      # 6 left-border cards
rg -n $G 'backdrop-blur|backdrop-filter'                          # 7 glass
rg -n $G 'hover:opacity-|hover:scale-|transition-all|transition:\s*all'  # 17, S11
rg -n $G 'animate-pulse'                                          # S12
rg -n $G 'font-(extrabold|black)|font-weight:\s*[89]00'           # S10
rg -n $G '\btracking-(wide|wider|widest)\b|letter-spacing:\s*0?\.[1-9]' # S2 with uppercase
rg -n $G 'uppercase'                                              # S2 confirm tracked labels
rg -n $G ' -- |\x{2014}'                                             # 13, S7 em dashes
rg -n $G -i 'seamless|elevate|supercharge|unleash|revolutioniz|cutting[- ]edge|effortless|world[- ]class|harness the power' # 14
rg -n $G -i 'lorem ipsum|john doe|jane doe|acme|your headline'    # S15
rg -n $G -i 'trusted by [0-9,]+\+?|join [0-9,]+\+?'               # S16
rg -n $G -i 'welcome back'                                        # S14
rg -n $G '(opacity-0|opacity:\s*0).*(translate-y|translateY)|whileInView|data-aos|animate-in fade-in' # 15, S4
rg -n $G '[0-9]{2}\s*</?(span|p|div)|>\s*0[1-9]\s*<'              # S3 numbered markers
rg -n $G '(→|->|&rarr;)\s*<'                                      # S8 arrow glyph in links
rg -n $G -e '\p{Extended_Pictographic}'                           # 5, S9 emoji
rg -n $G 'Space Grotesk|Instrument Serif|font-family:\s*.?Inter'  # 10, 11
rg -n $G '(shadow-\[0_0_|box-shadow:\s*0 0 [0-9]{2,}px)'          # S13 glow
rg -n $G '(p|m|gap|top|left|w|h)-\[[0-9]*[1235789](px|rem)\]'    # 19 off-scale spacing
rg -n $G 'cursor-glow|mousemove.*(glow|trail)|particles'          # 16
rg -n $G '<em>|italic'                                            # 12, S1 accented word
```
Every hit is a candidate. Confirm in context before reporting; hits inside
code comments, the DESIGN.md itself, or a deliberate user-requested choice are exempt.
