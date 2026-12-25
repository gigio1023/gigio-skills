---
name: gigio-figures
description: >-
  Design, draw, redraw or check charts, result figures, paper figures, timelines, system views and interactive explainers for reports, Notion pages, papers, slides and HTML. Use before writing plotting, SVG or HTML figure code, and for "chart these results", "make this look like a paper figure", "show how this works inside", "이 결과를 차트로 보여줘", "논문 figure처럼 그려줘", "차트가 복잡해", "그래프 한글 깨져", "시스템 내부를 보여줘" or "보고서 그림을 다시 그려줘". NOT for deciding what the data supports (results-report) or laying out a page (write-notion).
---

# Gigio Figures

A figure gives one reader one answer. You choose or invent the encoding. This skill supplies the questions to settle first, the values fixed across a document, and checks for defects a reader would hit.

## 1. Answer nine questions before drawing

Write one line for each in working notes. Color comes sixth: starting from color or type gives a theme with no design. See [design language](references/design-language.md) for concepts, actions and failure signs.

1. **Reader:** who learns or decides what here?
2. **Sentence:** what will they say after a few seconds? Without one, deliver a sentence or a table.
3. **Relationship:** magnitude, ranking, change, distribution, part to whole, correlation, flow, containment or sequence?
4. **Encoding:** what does one mark stand for, and what does its position mean?
5. **Precision:** is the main comparison read from aligned position or length?
6. **Emphasis:** which marks carry the finding, and what recedes?
7. **Certainty:** which n, repeats, missing values or unequal conditions limit the sentence?
8. **Words:** which title, reading key, labels and conditions are needed, and where do they go?
9. **Place:** at what width, on what device, in which document?

## 2. Choose a route, then one mode per document

| The reader wants to | Do |
| --- | --- |
| look up or scan known metrics | a table or a familiar chart, such as sorted thin bars from zero; invent nothing |
| grasp one finding | compare three encodings, then draw the winner |
| see how a system or a run works | follow one recorded case |

| Mode | For | Look |
| --- | --- | --- |
| `editorial` (default) | shared reports, Notion, slides | warm paper or white, sans; title, reading key and conditions inside the image (reads cleanly on both light and dark hosts) |
| `dark` | dark decks, dark dashboards, paired dark exports | `#141413` charcoal, sans, lifted CVD/APCA-verified dark tokens |
| `paper` | papers, benchmark reports, "like a paper figure" | white, serif, two tones; numbered caption on the page, only data and labels in the image |
| `explorer` | systems, pipelines, agent or request runs | HTML working at phone width (390 px); overview first, recorded values on demand |

The request decides, then the host document's convention, then these tables.

## 3. Compare encodings when form affects reading

For a finding where encoding choice materially changes comprehension, compare up to three genuinely different encodings from the real rows at reading width (changing what one mark stands for or what position means; sorting, recoloring, and rotating do not count). Record `"route": "finding"` (or `"lookup"` / `"system"`) and `"candidates"` inside `.figure.json` instead of adding separate choice files to the repository. [Idioms](references/idioms.md) are starting points; skip comparison when an accepted figure in this document already answers the same kind of question or for routine metric lookups.

## 4. Draw

Use whatever draws the encoding best: Matplotlib, SVG, HTML or Vega-Lite. [Modes](references/modes.md) holds the tokens; `viz_theme.py` and `figkit.py` are optional helpers. If another chart skill is active, take its medium mechanics and keep one color set.

- **Show amounts as things.** Where the reader should feel an amount, draw one mark per ticket, run or dollar and state the key: "One square is one ticket."
- **Tie color to subjects.** One subject: color it and leave the rest neutral. Two or three: one low-chroma hue each, consistent across every figure in the document, with a tint for a variant. Beyond that, color only the ones the text discusses. Reserve the accent for the finding only.
- **Name every mark**, line style, band and reference line beside it, or in one legend row when labels collide.
- **Keep magnitude true.** Bars start at zero and a partial unit keeps its fraction. Separate panels for different units or denominators. Zero, missing, not run and unscored look distinct and are named.
- **Show uncertainty that could change the decision.** Draw repeats as individual marks. Match an interval to the sampling unit; Wilson assumes independent trials and does not fit runs sharing items.
- **Split before shrinking.** One question per figure; lookup values go to a table.

## 5. Systems, runs and proposals

Never explain a system with paragraphs in boxes joined by arrows. A box may hold a name, a number or a quoted record; explanations go on the page. Read [explorer](references/explorer.md) first. Where the host cannot run HTML, publish one still frame with a link.

- **Existing system:** take one recorded run and show a step-through trace of one item, a timeline of the whole run, or layers opening to real counts, sizes and times.
- **Proposal:** show one real record in today's shape and in the proposed shape, how many accumulate, what a caller asks and gets back, then the same recorded case replayed. Mark new steps "proposed" with no measured numbers.

## 6. Check

Every figure writes a `.figure.json` record with its sentence, what one mark means, its source and the name of each color (`viz_theme.check` for Matplotlib; `<script type="application/json" id="figure-record">` read by `render.py` for SVG/HTML).

```bash
python3 scripts/render.py figure.html --width 720           # SVG/HTML; repeat --width 390 for phones
python3 scripts/audit_figure.py static make_figs.py         # Matplotlib source
python3 scripts/audit_figure.py deliver out/*.figure.json   # whole set (checks cross-figure colors too)
```

An error is a reader-facing defect and blocks delivery. A note is a question: change the figure or answer it in `note_answers`. Open the PNG at reading width and fill `look` (`claim_read`, `mark_means`, `first_mark`, `removable`), ideally with a fresh reader who only sees the images. Redraw when `claim_read` differs from question 2; walk every explorer state at 390 px. Literature and maintenance rules live in [sources](references/sources.md).
