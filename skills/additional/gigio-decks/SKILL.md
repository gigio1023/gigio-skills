---
name: gigio-decks
description: >
  Make a slide deck as a vector PDF that is shared in a company messenger and read alone, without a presenter: one point carried by the whole deck, figure pages paced with short message pages, built from a Python file with fit checks and page images. Use for "make a deck to share in Slack", "turn these results into slides", "slide PDF", "장표 만들어줘", "공유용 장표", "슬라이드 PDF", "장표 다듬어줘". NOT for a single chart or diagram (gigio-figures), deciding what a results report may claim (results-report), or editable PowerPoint files (a pptx skill).
---

# Gigio Decks

The reader opens a PDF in a chat on a laptop or phone, with nobody to explain it, and often sees one screenshotted page. Make a visual document in which every page stands alone. It is neither speaker slides nor a report cut into pages. A clear figure on every page is not enough: the deck as a whole has to make one point that the reader can repeat.

## Workflow

1. Settle who reads it and where each number comes from. Record the sources in a claims file beside the deck. Ask for a fact you cannot check, or leave it out.
2. Settle the argument before any page: the question the reader has, the answer in one sentence, the reasons that hold it up, and what changes now. Read [argument](references/argument.md) and write it as `POINT`. If the material gives no answer, stop and ask the user which one is meant.
3. Write the page titles in order under those reasons, for a reader with no context, and give each page a weight: message, light, standard, heavy or reference. Read [composition](references/composition.md) for the page and the thread through the deck, and [pacing](references/pacing.md) for the weights.
4. For each figure page, name the question it answers and pick the figure from [forms](references/forms.md). Do this before drawing.
5. Write `slides.py` in a new deck folder with the bundled kit. Read [the kit](references/kit.md) for setup and calls, and start from the [example deck](assets/example/slides.py).
6. Build until there are no problems, read the printed argument, then open every page as an image. Fix what you see, delete what the page does not need, and look again.
7. Give the pages to a fresh reader for the [cold read](references/cold-read.md). If the reader cannot say the point or what was done, repair the argument or the opening and use a new reader.
8. Before handing over, run the [delivery pass](references/delivery.md): numbers, what must not be disclosed, and a word search.
9. Give the user the PDF, say what changed and what the last cold reader took from it. Posting or sending it needs their word.

## Every page

- A section tag, a title that names the page or states its claim, one line of label and value conditions, one figure with labels on its marks, at most one gray foot line for the condition that changes the reading, and a page number. A status dot sits top right only when the status changes the reading.
- That is a figure page: no bullets, takeaway box, grid of text cards, navigation chips or second statement of the claim.
- Some pages are message pages: no figure, a large title and a few short nested bullets that state the gist or what the figures mean together. Page 1 is always a text-only message page (the overview); use more after a run of figures or for the decision, wherever the reader would ask what to take from it. Strong and weak pages take turns as the content asks, not in a fixed pattern.
- Titles vary in kind. A page with a verdict (the answer, a result, a decision, a limit) states it, answering "so what?" as far as the evidence supports it; a page showing how something is built or defined takes a short name. At most half of the titles after the first are sentences: see [titles](references/wording.md#titles). The value sits large on its mark, and goes into the title only when the size is the message.
- The first page is a text-only overview (`S.message`): the answer as its title and 2 to 4 short nested bullets stating what was worked on, what holds up the answer, what is still open or decided, and where each part is shown. Put no figure on page 1 so the gist hits at a glance; put the first concrete figure (the worked example or visual summary of the work) on page 2.
- The weight sets the load: at most 270 non-space characters on a light page, 450 on a standard one, 660 on a heavy one. These are ceilings, not targets. A message page holds 300. The build stops only the extremes: see [sequence](references/pacing.md#sequence).
- Text is terse. Korean is 개조식 throughout, titles included: noun or -음, -함, -임 endings, never -다. English follows academic slides from before 2023: short fragments, few articles, no final period, no slogans. See [wording](references/wording.md).
- Models, metrics, methods and components carry their exact standard names, never a letter, a number name or an alias.
- Squares only where the reader follows or counts single items. An average, share, cost or range is a bar, a dot or a range.
- Dark background and slate neutrals with two meanings: sage for the subject or confirmed, coral for a problem. The same subject keeps its color on all pages.
- A share is a percentage with its sample size stated once, never a slashed pair such as 7/21. See [numbers](references/composition.md#numbers).
- Every number traces to a source and is derived in code where it can be.

## Build

Run from this package's directory. The first command downloads the fonts once.

```bash
uv run --no-project scripts/fetch_fonts.py
uv run --no-project scripts/build.py <deck-folder>
```

Exit 0 means the checks passed, not that the deck is good: `audit/outline.txt` is there to be read, and `contact_01.png` and `page_previews/` to be looked at. Chromium setup and the meaning of each failure are in [the kit](references/kit.md).

The research behind these rules, and which of them are only house choices, is in [sources](references/sources.md).
