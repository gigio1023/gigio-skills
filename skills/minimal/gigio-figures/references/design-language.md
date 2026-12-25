# Design Language

Answer these nine questions in order before writing plotting, SVG or HTML code. Theme tweaks fix surface polish only; most rejected figures fail earlier at sentence, relationship, encoding or density.

## Nine-question design framework

| Question | Concepts | Action | Failure sign |
| --- | --- | --- | --- |
| 1 Reader | explanatory vs exploratory; author- vs reader-driven (Segel & Heer) | Name the decision that follows | Figures follow the order of the analysis |
| 2 Sentence | takeaway; bottom line up front | Say it as on a phone call | The title only names a topic |
| 3 Relationship | FT Visual Vocabulary; expressiveness (Mackinlay) | Name one relationship before a chart | Two relationships share a panel |
| 4 Encoding | marks and channels (Bertin, Munzner); grammar of graphics (Wilkinson); unit visualization (Park et al.); design fixation (Jansson & Smith); parallel prototyping (Dow et al.) | Fill in "one ___ is one ___" and "further right means ___"; sketch three genuinely distinct encodings | The chart would fit any dataset |
| 5 Precision | graphical perception (Cleveland & McGill); proportional ink (Wilke); lie factor (Tufte) | Put the main comparison on aligned position, then length | The finding depends on comparing areas |
| 6 Emphasis | preattentive pop-out (Treisman); layering (Tufte); redundant coding | One accent; subjects keep their hue across figures | All bright, or all gray |
| 7 Certainty | frequency framing (Gigerenzer & Hoffrage); uncertainty display (Franconeri, Padilla, Hullman); within-the-bar bias (Newman & Scholl) | Show counts and single runs first; add intervals only when a decision turns on them | An interval that no decision uses, or Wilson on repeated shared items |
| 8 Words | direct labeling; split attention (Sweller, Mayer); reading key | Keep title, reading key and conditions beside the data; say each thing once | The reader asks what a square is, or meets the same sentence twice |
| 9 Place | reading width; WCAG contrast; color vision (Machado); overview first, details on demand (Shneiderman) | Draw at final width; lay out again for a phone | Type enlarged to survive shrinking |

## Decomposing wide or multi-condition tables

When raw data has three or more condition columns, more than 12 rows or multiple units, decompose it before sketching encodings:

1. **State the sentence.** Write one directional sentence. If the data supports none yet, deliver a compact table first.
2. **Inventory every column.** Note its role (`factor`, `matched unit`, `outcome`, `constant condition`), cardinality, unit and denominator (`n`).
3. **Prune and split.** Move zero-variance columns (e.g., `24/24` on every arm) into the condition line. Split metrics with different units (`%`, `s`, `USD`) or different denominators into separate panels or separate figures—never dual axes, never 100% stacked bars across unequal `n`.
4. **Assign channels in accuracy order.** Primary comparison on aligned position/length; second factor as small multiples (`<= 12` panels) or grouped bands; entity identity in consistent low-chroma hue; focal finding in the single accent.
5. **Run the blind-read check.** Open the exported PNG at reading width without surrounding prose. Have a fresh reader fill `claim_read`, `mark_means`, `first_mark` and `removable`. Split or simplify whenever the image feels tiring or misses the step-1 sentence.

## Anti-patterns and fixes

| Anti-pattern | Fix |
| --- | --- |
| Paragraphs in rounded boxes joined by arrows | Show a real recorded case, step-through trace, timeline or concrete before/after record |
| Dual y-axes (`twinx` / `twiny`) | Vertically aligned panels sharing one x-axis |
| Error bars on bars (within-the-bar bias) | Show individual runs (`run_dots`) or point-and-range (`dot_interval`) |
| Dense hatch patterns (`hatch="///"`) | Direct text labels, clean hue/tint fill, or sparse pattern on `<= 5%` of marks with text key |
| Rainbow colormaps (`jet`, `rainbow`, `turbo`) | Monotonic `sequential` or neutral-centered `diverging` ramp |
| Blanket or invalid Wilson intervals | Omit intervals by default; match any drawn interval to the independent sampling unit |
