# Practitioner Playbook: Visualization, Long-Form Writing & Team Reporting

A concise operational field guide turning the full [`docs/research-canon/`](README.md) into concrete 10-second diagnosis tables, pre-flight checklists, prompt templates, and automated verification commands.

---

## 1. The Unified Mental Model: Why Outputs Feel "Off"

Most frustration with AI-generated charts, essays, and team readouts comes from **missing a named diagnostic concept** rather than model incapability. When a draft feels "noisy," "AI-sloppy," or "hard to act on," map the gut reaction to its exact structural cause:

| Gut Reaction | Discipline | Exact Named Concept | Immediate Fix |
| --- | --- | --- | --- |
| *"Chart looks rainbow/noisy/tiring"* | Visualization | **Chroma glare + Hue budget** (`OKLCH C > 0.17`, >3 active hues) | Tie 1–3 low-chroma hues to subjects (`blue`/`green`/`plum`); neutral for context; reserve terracotta accent for the focal finding only |
| *"Pretty bars, but still doesn't answer the question"* | Visualization | **Encoding mismatch** (Bertin / Cleveland & McGill / FT Visual Vocabulary) | Compare 3 genuinely different encodings (what one mark stands for + what position means): e.g., segmented strip, unit field, repeat matrix, quantile dotplot, or delta bar |
| *"System diagram is boxes full of paragraphs"* | Visualization | **Text-card wall** (violating Shneiderman Overview-First + concrete payload rule) | Delete box prose; show one recorded run as a 3-view `explorer` (`#trace`, `#time`, `#layers`) or one before/after concrete record |
| *"Numbers wobble / dark theme looks washed out"* | Visualization | **Proportional numerals + APCA polarity mismatch** | Set `font-variant-numeric: tabular-nums`; switch to `mode="dark"` (`#141413` canvas + lifted CVD-verified dark tokens, `APCA |Lc| >= 45`) |
| *"Essay reads like AI bullet soup or repeats itself"* | Long-Form | **Macro-redundancy (`SciSlop`) + Bullet flattening** | Write connected paragraphs around 1 evolving question; run the **Shuffle Test** on adjacent `##` sections; cut intro previews and "Looking ahead" closings |
| *"Korean sentences feel heavy and hard to parse"* | Long-Form | **Dependency Locality Theory (`관형절 중첩`) + `은/는` vs `이/가` drift** | Unpack nested modifiers >12 words into two chronological clauses; keep `은/는` for given topic/contrast and `이/가` for new focus |
| *"Too abstract—what actually happened?"* | Long-Form | **Hayakawa's Ladder of Abstraction + missing Toulmin Warrant** | Start at the lowest concrete rung (one trace, request, or count) before naming the mechanism; state why the evidence warrants the generalization |
| *"Mixed setup steps, theory, and API tables"* | Long-Form | **Diátaxis Four-Quadrant violation** | Split into separate **Tutorial**, **How-to**, **Explanation**, and **Reference** documents |
| *"Teammates don't know what to reply or decide"* | Team Reporting | **Missing Decision/Review Contract** | Match a 1-line plain-language header to the actual review mode: `FYI` (finding + consequence only), `Feedback` (proposal + trade-off), or `Sign-off` (approver, deadline, rollback guardrail if operational, default = wait unless pre-authorized) |
| *"Headline feels overclaimed or hides timeouts"* | Team Reporting | **Denominator Funnel + Claim-Strength Inflation + Flip Count** | Print `N_attempted → N_excluded → N_evaluated`, separate timeouts from conditional accuracy on completed items, ban `"demonstrated"` on 1 run, and state how many flipped cases reverse a borderline margin |
| *"Vague words like 'significantly faster'"* | Team Reporting | **Amazon Weasel-Word Ban** | Replace every unanchored magnifier with a concrete delta, count, or range |

---

## 2. Ten-Second Prompt Blueprints for Steering AI Agents

Drop these compact briefs straight into a coding or writing session before the agent writes a line of code or prose:

### A. Visualization Brief (`gigio-figures` v3.1)
- **Reader & takeaway:** [Who reads this, and the 1-sentence answer they should retain.]
- **Mode & destination:** `editorial` (720 px Notion) | `paper` (605 px serif + PDF) | `dark` (`#141413`) | `explorer` (390 px phone HTML).
- **Rule:** Use the 9 questions to settle the design, compare up to 3 distinct encodings on real rows when form affects comprehension, never draw Wilson CI on shared/repeated runs, run `viz_theme.check` or `render.py` + `audit_figure.py deliver`, and inspect the rendered PNG before replying.

### B. Long-Form Technical Essay Brief (`clear-writing` + `long-form-craft.md`)
- **Primary purpose (Diátaxis diagnostic):** Explanation (or composite RFC/postmortem with clearly labeled sections).
- **Driving question:** [Single tension that evolves across sections.]
- **Rule:** Open on a concrete source-verified case (never inventing missing numbers), keep connected paragraphs over bullet soup, use Given–New topic strings with zero meta-signposting, unpack heavy Korean `관형절 중첩`, state competing causes honestly when unresolved, sandwich code/figures, and stop cleanly the moment the final claim lands.

### C. Shared Team Evaluation Readout Brief (`results-report` + `write-notion`)
- **Header (match review mode in plain language):** `FYI` (finding + consequence only) | `Feedback` (proposal + trade-off) | `Sign-off` (`<owner> · <deadline>`, rollback guardrail if operational, default = wait unless pre-authorized).
- **Rule:** First screen = 2–4 line callout (headline finding + causal mechanism + key delta + any discrepancy or gap) + main figure + 1-line construction + denominator funnel (`N_attempted → N_excluded → N_evaluated`). Use metrics-as-rows (`<= 5` cols) for 2–3 systems, weave claim strength naturally into prose (no `(**측정됨**)` badges or backtick-wrapped plain numbers), frame real decisions as concrete options, put exact seeds/commits once inside a 1-level toggle, and run `check_report_figures.py` before delivery.

---

## 3. Automated Verification Commands

Run these deterministic checks before shipping any figure, essay, or team readout (prefer `uv run --no-project`; fall back to system `python3` when `uv` is unavailable):

| Artifact Type | Command | What It Enforces |
| --- | --- | --- |
| Matplotlib script (static) | `uv run --no-project python skills/minimal/gigio-figures/scripts/audit_figure.py static fig.py` | Dual axes, 3D projections, rainbow colormaps, hatch alerts |
| HTML/SVG/Explorer render | `uv run --no-project python skills/minimal/gigio-figures/scripts/render.py page.html --width 390 --state '#trace'` | Console errors, 390 px overflow, text floor, WCAG + APCA contrast, HTML+SVG card-wall check, `tabular-nums` |
| Whole figure batch | `uv run --no-project python skills/minimal/gigio-figures/scripts/audit_figure.py deliver out/*.figure.json` | 0 unresolved errors, answered notes, filled `look` visual inspection, invalid Wilson CI block, cross-figure subject hue consistency |
| Golden bespoke starters | `uv run --no-project skills/minimal/gigio-figures/scripts/starters.py out_dir` | Generates 5 tested editorial/dark/paper+PDF starters |
| Draft prose audit | `uv run --no-project python skills/minimal/clear-writing/scripts/check_draft.py draft.md` | Padding, dense table cells, option aliases, opaque IDs, bold overuse |
| AI slop scan | `uv run --no-project python skills/minimal/clear-writing/scripts/check_slop.py draft.md` | Repeated syntactic templates, Korean connective commas, contrast tics |
| Report ↔ Figure consistency | `uv run --no-project python skills/minimal/results-report/scripts/check_report_figures.py report.md out/*.figure.json` | Delivery errors, cross-figure color swaps, single-run claim-strength inflation, unanchored weasel words, verbatim editorial title echoes |

---

## 4. Deep-Dive Canon Index

- **Live visual benchmarks:** [`ai-labs-visual-references.md`](ai-labs-visual-references.md) · [`frontend-and-editorial-viz-references.md`](frontend-and-editorial-viz-references.md) · [`pixel-verified-visual-teardown.md`](pixel-verified-visual-teardown.md)
- **Foundational theory:** [`visualization-theory-canon.md`](visualization-theory-canon.md) · [`writing-and-longform-canon.md`](writing-and-longform-canon.md) · [`team-reporting-and-eng-comm-canon.md`](team-reporting-and-eng-comm-canon.md)
