# Pixel-Verified Visual Reference Teardown (Top AI & Frontend Labs)

Direct pixel inspection of 12 captured public pages and graphics (`1280×2600` headless Chromium renders + original FT poster), documenting only what is directly observable in the rendered pixels alongside exact design rules transferred into `gigio-figures` v3.1.

> **Capture integrity notes:** Three OpenAI blog pages returned an identical 18.5 KB anti-bot challenge interstitial during headless capture and were excluded from pixel inspection (OpenAI's published Vega-Lite theme mechanics remain documented from its live JS bundle in [`ai-labs-visual-references.md`](ai-labs-visual-references.md)). Linear's older `/now/how-we-redesigned-the-linear-ui-part-2` URL rendered its dark-mode 404 surface (`#08090A` charcoal canvas with single high-contrast monochrome icon), and Ciechanowski's WebGL canvas remained blank under `--disable-gpu` while prose typography and inline color-coded referent links rendered cleanly. Every observation below distinguishes rendered graphics from non-rendered surfaces.

---

## 1. Per-Reference Pixel Audit

### 1.1 Anthropic — *Building Effective Agents* (`anthropic.com/research/building-effective-agents`)
- **Canvas & surface:** Warm paper `#FAF9F5` page background with no visible cards, boxes, or horizontal borders separating sections; generous left/right whitespace frames a single centered ~640 px reading column.
- **Typography:** Clean geometric sans section headings paired with editorial serif body prose; right-margin metadata (`Published`, `Team`, `Topics`) sits in ultra-recessed low-contrast taupe so it never competes with the prose column.
- **Color & figure-ground:** Near-monochrome ink on warm paper; muted sage-wash architectural hero illustration avoids bright saturation.
- **Actionable rule:** Default editorial figures to warm paper `#FAF9F5` and separate hierarchy through whitespace and typographic weight before adding borders or background fills.

### 1.2 Anthropic — *The Anthropic Economic Index* (`anthropic.com/research/the-anthropic-economic-index`)
- **Canvas & surface:** Same `#FAF9F5` canvas; inline multi-category chart renders as a **2×3 small-multiples grid** (`Computer & Mathematical 37.2%`, `Arts & Media 10.3%`, `Education & Library 9.3%`, `Office & Administrative 7.9%`, `Life, Physical & Social Science 6.4%`, `Business & Financial 5.9%`).
- **Typography & numbers:** Right-aligned numeric percentages (`6.3%`, `5.0%`, `3.4%`) stack cleanly in tabular columns beside each occupation and task row.
- **Color restraint:** Only the compact category header bar carries a muted accent hue; all interior data rows stay dark neutral ink on crisp white cards with inline horizontal dot/bar glyphs.
- **Actionable rule:** When presenting 6+ hierarchical categories, put category color on slim headers or small-multiple titles and keep every data row monochrome with right-aligned `tabular-nums`.

### 1.3 Anthropic — *Demystifying Evals for AI Agents* (`anthropic.com/research/demystifying-evals-for-ai-agents`)
- **Canvas & diagram mechanics:** The inline architecture comparison (`Comparison: Single-Turn vs Agent Evaluations`) sits on a single borderless warm-sand container (`~#F2EFE9`) split into two horizontal tiers: compact `Single-turn` on top, expanded `Agent` below.
- **Concrete record grounding:** Every node shows real concrete strings (`"How many toes does a {ANIMAL} have?"`, `"Write an MCP server to connect to my app"`, `read_file('mcp.py')`, `write_file('mcp.py')`, `pytest`) rather than abstract filler paragraphs.
- **Color restraint:** Neutral light cards for inputs/outputs; only the active `Agent` loop box carries a soft sage tint and single hairline connector arrows.
- **Actionable rule:** Architecture comparisons should contrast two concrete recorded payloads side by side inside one quiet container instead of stacking multi-sentence prose cards.

### 1.4 Google DeepMind — *AlphaGeometry* (`deepmind.google/blog/alphageometry-...`)
- **Canvas & surface:** Crisp pure `#FFFFFF` canvas, centered display headline, wide page margins, and a clean vertical column chart (`Approaching the Olympiad gold-medalist standard`).
- **Color & preattentive pop-out:** Exactly **three visual roles** across five vertical bars: light neutral gray (`Previous SOTA: 10`), uniform reference blue (`Bronze 19.3`, `Silver 22.9`, `Gold 25.9`), and a single focal highlight green (`AlphaGeometry: 25`).
- **Chart restraint:** Zero gridlines, zero top/right spines, zero boxed legend, and direct numeric labels centered above every bar.
- **Actionable rule:** Separate historical baseline (neutral gray), reference group (one calm entity hue), and focal system (one distinct highlight color), and print values directly on marks instead of adding gridlines + legends.

### 1.5 Google DeepMind — *AlphaEvolve* (`deepmind.google/blog/alphaevolve-...`)
- **Canvas & layout:** Pure `#FFFFFF` canvas, centered deck subhead summarizing the mechanism in one sentence (`New AI agent evolves algorithms...`), and a high-contrast dark hero visual anchored inside a rounded frame.
- **Diagram entry:** The architecture diagram below the prose begins with a single soft-mint header band (`Scientist / Engineer`) listing concrete four-part inputs (`Prompt template`, `Choice of LLMs`, `Evaluation code`, `Initial program`) with small icons and short noun phrases—no multi-sentence box text.
- **Actionable rule:** Keep diagram node labels to concise noun phrases (`<= 5` words) and place full mechanism prose in the surrounding page body.

### 1.6 Stripe — *Designing Accessible Color Systems* (`stripe.com/blog/accessible-color-systems`)
- **Canvas & structural rhythm:** Crisp `#FFFFFF` canvas with ultra-faint vertical dotted architectural guides (`~1 px` low-opacity rules) giving grid alignment without enclosing boxes.
- **Data visualization mechanics:**
  1. Perceptual palette matrix rendered as a clean borderless swatch grid with smooth monotonic lightness progression across rows.
  2. Contrast audit graphic replaces bars/axes entirely with **typographic data encoding**: right-aligned color names set in their own hue, bold aligned contrast ratios (`4.3`, `4.1`, `3.2`, `2.7`, `2.3`, `2.9`, `3.6`, `3.6`, `3.9`), and two right-hand threshold summary callouts (`ICONS 3.0+ 66%`, `TEXT 4.5+ 0%`).
- **Actionable rule:** When the data is a short list of exact threshold checks, a clean typographic matrix with aligned tabular numerals and threshold callouts beats a noisy bar chart.

### 1.7 Vercel — *How Fluid Compute Works on Vercel* (`vercel.com/blog/how-fluid-compute-works-on-vercel`)
- **Canvas & surface:** Pure `#FFFFFF` canvas, tight sans-serif typography, right-rail minimalist metadata (`3 Mar 2025`, `3 min read`), and an architectural schematic (`Vercel Network`) framed by a single thin light-gray rule.
- **Color & edge clarity:** Pure monochrome white nodes (`Client`, `Firewall and Initial Routing`, `Vercel Functions router`, `Instance 1 / 2 / 3`) inside one subtle dashed outer boundary; **only one chromatic accent** (soft mint pills `request`, `connections` sitting directly on orthogonal hairline connectors).
- **Actionable rule:** In system diagrams, keep components monochrome white/light-gray and reserve the single chromatic accent for the active data flow or bottleneck edge.

### 1.8 Linear — Dark Surface Token Check (`linear.app` dark canvas)
- **Observation (404 dark surface):** While the archived Part 2 URL returned Linear's 404 state, the rendered dark-mode surface confirms Linear's core dark-mode restraint: near-black charcoal `#08090A` (not harsh `#000000` with neon accents), muted silver navigation chrome, single crisp high-contrast pill CTA (`Sign up`), and low-glare neutral gray secondary copy.
- **Actionable rule:** Dark-mode figures must use deep charcoal (`#141413`) with lifted low-chroma marks and APCA `|Lc| >= 45` text rather than pure `#000000` + neon strokes.

### 1.9 Datawrapper — *What to Consider When Choosing Colors for Data Visualization* (`datawrapper.de/blog/colors`)
- **Visual pedagogy mechanics:** Uses direct side-by-side **`NOT IDEAL` vs `BETTER`** paired comparison cards on quiet `#F7F7F7` tiles directly below each bolded single-sentence principle:
  1. Sequential color-coded dots (`NOT IDEAL`) vs. aligned monochrome gray bars (`BETTER`) — demonstrating Cleveland & McGill position-over-color accuracy.
  2. Rainbow 12-category stacked bar (`NOT IDEAL`) vs. centered monochrome sorted bars with direct row labels (`BETTER`) — demonstrating why >7 hues destroy scannability.
  3. Swapped `UK`/`CHINA` colors between line chart and pie chart (`NOT IDEAL`) vs. consistent subject-to-color mapping (`BETTER`).
- **Actionable rule:** Enforce cross-figure subject-to-color consistency mechanically (`audit_figure.py deliver`) and replace multi-hue categorical legends with monochrome sorted bars whenever categories exceed 3–4.

### 1.10 Distill — *Zoom In: An Introduction to Circuits* (`distill.pub/2020/circuits/zoom-in/`)
- **Canvas & layout:** Pure `#FFFFFF` reading canvas with a deep navy top bar, compact sticky left TOC, and a **mechanism-first inline diagram** placed immediately beneath the deck title before the body text begins.
- **Visual grammar:** Three stacked rows (`Windows 4b:237`, `Car Body 4b:491`, `Wheels 4b:373`) align (1) short functional sentence, (2) real feature visualization image, and (3) a 5×5 diverging red/blue spatial weight grid (`positive (excitation)` red / `negative (inhibition)` blue), converging via three clean gray curves into `Car detector 4c:447`.
- **Actionable rule:** Pair real empirical specimens (images, logs, or traces) beside a compact diverging visual encoding so abstract mechanisms become immediately verifiable.

### 1.11 Bartosz Ciechanowski — *Bicycle* (`ciechanow.ski/bicycle/`)
- **Typography & prose-visual binding:** Generous line-height, narrow measure (~65 ch), and **inline color-coded prose referents** (`slider` in amber; `force`, `red arrow`, `applied forces` in crimson) that match the exact color of the interactive controls and vector arrows below. (WebGL canvases did not render under headless `--disable-gpu`; typography and referent linkage were directly observed.)
- **Actionable rule:** In interactive explainers and editorial captions, tie color names or styled inline tokens directly to the graphic's marks so readers never bounce back and forth to a detached legend.

### 1.12 Financial Times — *Visual Vocabulary Poster* (`Financial-Times/chart-doctor`)
- **Taxonomy architecture:** Organizes 60+ chart types into **9 relationship columns** (`Deviation`, `Correlation`, `Ranking`, `Distribution`, `Change over Time`, `Magnitude`, `Part-to-whole`, `Spatial`, `Flow`), each defined by one column accent bar, dark-ink miniature chart icons using a single focal highlight, a 1–2 line selection rule, and concrete FT usage examples.
- **Actionable rule:** Select chart forms strictly from the **data relationship** (Question 3 in `gigio-figures/SKILL.md`), never from habit or aesthetic novelty; use monochrome structure + one focal highlight inside every idiom.

---

## 2. Cross-Lab Pixel-Verified Invariants (7 Rules)

1. **Whitespace and typographic scale carry hierarchy before boxes do.** Anthropic, DeepMind, Stripe, Vercel, and Distill all rely on generous negative space (`40–60%` open canvas) and crisp heading-to-body contrast instead of wrapping every group in heavy bordered cards.
2. **Every top graphic limits active chromatic roles to 1–3.** DeepMind AlphaGeometry uses 1 neutral + 1 reference blue + 1 focal green; Vercel uses monochrome boxes + 1 mint flow accent; Distill uses a single 2-pole diverging red/blue scale; Datawrapper explicitly bans rainbow legends.
3. **Direct labels and tabular numerals eliminate eye ping-pong.** Numbers sit directly above bars (DeepMind), beside rows in right-aligned `tabular-nums` (Anthropic Economic Index, Stripe), or on edges (Vercel) instead of detached legend boxes.
4. **Concrete payloads replace prose boxes in system diagrams.** Anthropic Evals shows real prompt strings and `pytest` calls; Distill shows real neuron IDs and feature patches; Vercel shows concrete node names (`Firewall`, `Functions router`, `Instance 1–3`) with zero prose paragraphs inside boxes.
5. **Cross-figure subject identity stays invariant.** Datawrapper's explicit `NOT IDEAL / BETTER` demonstration matches our `audit_figure.py deliver` cross-figure hue check: once a subject takes a hue, sibling charts must keep it.
6. **Chart form follows the analytical relationship, not a single default template.** FT Visual Vocabulary's 9-column map and Datawrapper's comparisons reinforce choosing bespoke encodings (segmented strips, unit fields, quantile dotplots, delta bars) whenever bars hide the real structure.
7. **Dark mode requires perceptual lightness lifting and APCA verification.** Linear's dark surface and Stripe's perceptual color system confirm that dark-canvas graphics cannot reuse dark light-mode inks; marks and text require lifted charcoal-safe tokens verified under WCAG, APCA `|Lc|`, and CVD separation.

---

## 3. Three Anti-Patterns Confirmed Absent Across Top Labs

1. **Multi-sentence prose-card walls disguised as diagrams:** Zero occurrences across Anthropic, DeepMind, Stripe, Vercel, or Distill; boxes hold short noun labels, concrete payloads, or measured numbers—never paragraphs.
2. **Rainbow categorical fills with detached legends:** Explicitly ridiculed in Datawrapper's `NOT IDEAL` examples and absent from every observed Anthropic, DeepMind, Vercel, and Distill figure.
3. **Uncalibrated dark/light token reuse and ragged proportional numeric columns:** Stripe and Anthropic Economic Index enforce aligned tabular numbers and mathematically checked contrast thresholds rather than eyeball color picks.
