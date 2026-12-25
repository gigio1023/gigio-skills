# Academic Prose Craft and Cadence

Harmonized with `clear-writing`, adapted for peer-reviewed ML, systems, and security manuscripts. Apply these patterns while drafting sections; delegate deep sentence-by-sentence polish or Korean-English bilingual revision to `clear-writing`.

## Contents

- [1. Rhythm and pivot sentences](#1-rhythm-and-pivot-sentences)
- [2. Eliminate structural prose drag](#2-eliminate-structural-prose-drag)
- [3. Punctuation and dashes (syntax test, not a global ban)](#3-punctuation-and-dashes-syntax-test-not-a-global-ban)
- [4. Terminology, suitcase words, and mathiness](#4-terminology-suitcase-words-and-mathiness)
- [5. Zero workflow residue](#5-zero-workflow-residue)

## 1. Rhythm and pivot sentences

Long academic sentences are fine when they carry genuine technical precision (conditions, quantifiers, causal chains). Monotony happens when every sentence has the same length and cadence.

- **Use a short pivot sentence at the turn:** after 2–3 dense sentences setting up prior work or experimental observations, land the bottleneck, key insight, or reversal in an 8–14 word sentence.
  - *Example:* `Existing detectors score only the final response after generation finishes. By then, the tool call has already executed. We shift enforcement to the pre-execution boundary.`
- **Lead with the actor and action:** name which component performs the operation (the planner, the deterministic verifier, the adversary, the training objective) rather than hiding responsibility behind vague passives.

## 2. Eliminate structural prose drag

- **Cut trailing participial tails:** avoid ending consecutive sentences with `, demonstrating that ...`, `, thereby achieving ...`, or `, highlighting the importance of ...`. Split into two direct sentences or use an explicit causal clause (`because`, `which cuts`).
  - *Drag:* `We prune low-norm attention heads, thereby reducing KV-cache footprint by 28% and demonstrating the viability of static compression.`
  - *Direct:* `Pruning low-norm attention heads cuts KV-cache memory by 28%. Because the mask stays static, serving requires no runtime overhead.`
- **Restrain sentence-initial connectors:** do not chain `Moreover,`, `Furthermore,`, `Additionally,`, `In addition,`, and `Notably,` across adjacent sentences. Connect paragraphs through **old-to-new topic progression** (echo the previous sentence's ending concept at the start of the next sentence).
- **Fix grammar slips and boilerplate:** eliminate `although ... but` within one sentence and strip empty academic clichés (`has attracted increasing attention`, `delve into`, `in the realm of`, `a myriad of`, `simple yet effective`, `extensive experiments demonstrate the effectiveness`).
- **Avoid table-as-subject openings:** lead with the finding and place `(Table~\ref{tab:...})` or `(Fig.~\ref{fig:...})` at the end of the claim.

## 3. Punctuation and dashes (syntax test, not a global ban)

Do **not** impose an arbitrary blanket ban on em-dashes or colons. Instead, apply `clear-writing`'s syntax test:

- **Keep** a dash or colon when it genuinely clarifies a sharp contrast, appositive definition, or compact emphasis that would lose clarity as two disconnected sentences or nested commas.
- **Revise** when dashes or colons become a crutch for avoiding clear clause structure (e.g., stacking multiple dashes inside one sentence, or using dashes/colons in more than ~25% of sentences in a section).
- Automated checks treat high colon/dash density strictly as an advisory `WARNING` to inspect, never an `ERROR`.

## 4. Terminology, suitcase words, and mathiness

- **One term per concept:** pick one canonical field term for each mechanism, metric, and baseline, and keep it identical from Abstract through Appendix. Never rename a baseline across sections.
- **Unpack suitcase words:** replace umbrella adjectives (`understands`, `truly reasons`, `safe`, `completely solves`, `provably secure`) with the exact measured operation and scope (e.g., *"passes 91% of unit tests on held-out Python tasks"*). Retain genuine technical terms such as *robust regression*, *adversarial robustness under $\ell_\infty \le 8/255$*, or *differential privacy $(\varepsilon, \delta)$*.
- **Cut decorative mathiness:** include equations only when they define the actual algorithm, objective, or bound used in the paper and referenced in the proof or implementation.

## 5. Zero workflow residue

Never leak drafting instructions, session metadata, or prompt artifacts into manuscript prose:

- Strip phrases like `as requested`, `based on the supplied results`, `in this updated draft`, `per the outline`, or structural tags such as `[intro.move1]`.
- Keep internal experiment IDs, local filesystem paths, and opaque aliases (`Config-X`, `Run-2`) out of paper text; translate every configuration into its reproducible descriptive name.
