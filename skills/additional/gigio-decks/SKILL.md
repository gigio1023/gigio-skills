---
name: gigio-decks
description: >
  Make a slide deck as a vector PDF that is shared in a company messenger and read alone, without a presenter: one claim and one figure per page, paced from light to heavy, built from a Python file with fit checks and page images. Use for "make a deck to share in Slack", "turn these results into slides", "slide PDF", "장표 만들어줘", "공유용 장표", "슬라이드 PDF", "장표 다듬어줘". NOT for a single chart or diagram (gigio-figures), deciding what a results report may claim (results-report), or editable PowerPoint files (a pptx skill).
---

# Gigio Decks

The reader opens a PDF in a chat on a laptop or phone, with nobody to explain it, and often sees one screenshotted page. Make a visual document in which every page stands alone. It is neither speaker slides nor a report cut into pages.

## Workflow

1. Settle who reads it, what they should conclude, and where each number comes from. Record the sources in a claims file beside the deck. Ask for a fact you cannot check, or leave it out.
2. Write the page titles first, in order, for a reader with no context, and give each page a weight: light, standard, heavy or reference. Read [composition](references/composition.md) for the storyline and the thread through it, and [pacing](references/pacing.md) for the weights.
3. For each page, name the question it answers and pick the figure from [forms](references/forms.md). Do this before drawing.
4. Write `slides.py` in a new deck folder with the bundled kit. Read [the kit](references/kit.md) for setup and calls, and start from the [example deck](assets/example/slides.py).
5. Build until there are no problems, then open every page as an image. Fix what you see, delete what the page does not need, and look again.
6. Before handing over, run the [delivery pass](references/delivery.md): numbers, what must not be disclosed, and a word search.
7. Give the user the PDF and say what changed. Posting or sending it needs their word.

## Every page

- A section tag, a title that states the claim and carries its number, one line of label and value conditions, one figure with labels on its marks, at most one gray foot line for the condition that changes the reading, and a page number. A status dot sits top right only when the status changes the reading.
- No bullets, takeaway box, grid of text cards, navigation chips or second statement of the claim.
- The weight sets the load: at most 270 non-space characters on a light page, 450 on a standard one, 660 on a heavy one. These are ceilings, not targets. Never put two heavy pages in a row, or more than three pages in a row without a light one.
- Models, metrics, methods and components carry their exact standard names, never a letter, a number name or an alias.
- Squares only where the reader follows or counts single items. An average, share, cost or range is a bar, a dot or a range.
- Dark background and slate neutrals with two meanings: sage for the subject or confirmed, coral for a problem. The same subject keeps its color on all pages.
- Every number traces to a source and is derived in code where it can be.

## Build

Run from this package's directory. The first command downloads the fonts once.

```bash
uv run --no-project scripts/fetch_fonts.py
uv run --no-project scripts/build.py <deck-folder>
```

Exit 0 means the checks passed, not that the deck is good: `contact_01.png` and `page_previews/` are there to be looked at. Chromium setup and the meaning of each failure are in [the kit](references/kit.md).

The research behind these rules, and which of them are only house choices, is in [sources](references/sources.md).
