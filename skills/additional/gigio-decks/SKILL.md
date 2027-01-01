---
name: gigio-decks
description: >
  Make a slide deck as a vector PDF that is shared in a company messenger and read alone, without a presenter: one point carried by the whole deck, light editorial pages that set the evidence beside what it means, built from a Python file with layout checks and page images. Use for "make a deck to share in Slack", "turn these results into slides", "slide PDF", "장표 만들어줘", "공유용 장표", "슬라이드 PDF", "장표 다듬어줘". NOT for a single chart or diagram (gigio-figures), deciding what a results report may claim (results-report), or editable PowerPoint files (a pptx skill).
---

# Gigio Decks

The reader opens a PDF in a chat on a laptop or phone, with nobody to explain it, and often sees one screenshotted page. Make a visual document in which every page stands alone and the whole deck makes one point that the reader can repeat.

The form follows research talks, data journalism and product decks from before 2024: white paper, a headline that states the finding, and the evidence beside what it means. [Sources](references/sources.md) says where each rule comes from and which ones are house choices; making a deck does not need it.

## Workflow

1. Settle who reads it and where each number comes from. Record the sources in `claims.md` beside the deck. Ask for a fact you cannot check, or leave it out. What the source leaves untested may stand on a page as untested.
2. Settle the argument before any page: the question the reader has, the answer in one sentence, the reasons that hold it up, and what changes now. Read [argument](references/argument.md) and write it as `POINT`. If the material gives no answer, stop and ask the user which one is meant.
3. Write the page titles in order under those reasons, for a reader with no context, and choose a layout for each page from the table below. A deck on research or results opens with a brief cover, an index and an overview figure: see [the opening](references/argument.md#the-opening). Read [composition](references/composition.md) for the page and [pacing](references/pacing.md) for the order and the limits.
4. For each figure, name the question it answers and pick the form from [forms](references/forms.md). Do this before drawing.
5. Copy the [example deck](assets/example/slides.py) into a new deck folder and replace its data and its pages. The calls are in [the kit](references/kit.md).
6. Build until there are no problems and read the printed argument. Then open every `page_previews/NN.png` at full size for the [page review](references/delivery.md#page-review), and the contact sheet for the rhythm. Fix what you see, delete what the page does not need, build and look again.
7. Give the pages to a fresh reader for the [cold read](references/cold-read.md). If the reader cannot say the point or what was done, repair the argument or the opening and use a new reader.
8. Run the [delivery pass](references/delivery.md): the source of every number, what must not be disclosed, and a search for private terms.
9. Give the user the PDF. Say what changed, what the last cold reader took from it and what stayed unverified. Posting or sending it needs their word.

## Layouts

| Layout | Use it for | In the example |
| --- | --- | --- |
| `S.cover` | Page 1: what was studied, for what purpose, and two to four findings with page references. With `kpis`, three or four numbers with their baselines instead of the context | 01 |
| `S.index` | Page 2 of a deck with several parts: what each part answers and where it stands | 02 |
| `S(...)` | One figure that needs the whole width: the overview figure of the study on page 3, a system diagram, a line chart | 03, 05, 08 |
| `S.split` | The usual evidence page: a figure on one side, two or three takeaways on the other | 04 |
| `S.booktabs` | Exact values over rows and columns, alone or beside takeaways | 06 |
| `S.compare` | Before and after, or two options, grouped into two to four themes | 07 |
| `S.message` | Words only: a decision, limits, or what several pages mean together | 09 |

## Every page

- **One idea, with room around it.** The character limits are ceilings. A page that nearly fills its limit usually holds two ideas: give the second its own page.
- **Title.** A page with a verdict states it in one clause. A page that shows how something works takes a short name. One line where possible, two at most. See [titles](references/wording.md#titles).
- **Scope line.** What was measured, on how many and under which condition, as a phrase under the title. A condition that changes the reading goes here or into a takeaway; the gray foot line holds sources and definitions.
- **Evidence and meaning together.** Takeaways say what follows from the figure: the consequence, the exception, the limit. They do not read the chart aloud.
- **At most two colors, each with a meaning.** `ACCENT` is the subject, `ALERT` a problem, `TEAL` a second subject or something confirmed, and everything else is slate. One subject keeps one color through the deck.
- **Rules and white space instead of boxes.** A box is a part of a diagram. Statements, comparisons and lists are held together by alignment and thin lines.
- **Labels on the marks.** Bars start at zero, the series name stands at the end of its line, and a legend appears only where neither fits. See [forms](references/forms.md#axes-and-labels).
- **Exact names.** Models, metrics, methods and components carry their standard names, never a letter, a number name or an alias.
- **Honest numbers.** A share is a percentage with its sample size stated once, never a slashed pair such as 7/21. Uncertainty is drawn or stated. Every number traces to a source and is derived in code where it can be. See [numbers](references/composition.md#numbers).
- **Terse text.** Korean ends in a noun or a short claim and never in a spoken ending; English uses short fragments. See [wording](references/wording.md).

## Build

Run from this package's directory. The first command downloads the fonts once.

```bash
uv run --no-project scripts/fetch_fonts.py
uv run --no-project scripts/build.py <deck-folder>
```

The build fails on a broken argument, text that does not fit, labels that collide, contrast below WCAG AA, a page of boxes, a crowded page and a mostly empty one. Exit 0 means that these checks passed, not that the deck is good: read `audit/outline.txt` and every `NOTE`, such as the one for a deck whose pages are mostly full, and look at the images. Setup and the meaning of each failure are in [the kit](references/kit.md#failures).
