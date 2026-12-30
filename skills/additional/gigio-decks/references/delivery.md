# Delivery pass

Run these after the pages look right and the [cold read](cold-read.md) has passed.

## Numbers

Every number on a page traces to a source. Keep a claims file beside the deck, outside the PDF, with one row per number or group: what the page says, where it comes from, and how it was derived. The example deck has a [claims file](../assets/example/claims.md). In `slides.py`, hold the data once and derive sums, means, shares and ratios from it instead of typing them.

"Not published", "unknown" and "none" are claims too. Check the primary source, such as a model card or official documentation, before writing one. "We did not check" is a different statement from "it does not exist".

## What to disclose

A transparent result and the author's private working context are different things. Make a separate pass that asks of each sentence: if this is removed, would the reader misread a number?

| Keep, because it changes the reading | Drop, because it is working context |
| --- | --- |
| Number of runs | Tool, quota or account limits |
| How the result was graded | Budget approvals |
| That the target was also used during development | Mistakes found and fixed on the way |
| A run that was cut short | Internal issue or ticket identifiers |
| Items not yet graded | Design ideas that were not tried |
| | Defaults, dates and plans the author made up |
| | Who did what |

Something you cannot know, such as whether a partner's name may appear or whether a date was agreed, needs a question to the user. Without an answer, leave it out. Consider where the file can travel: a PDF in a chat gets forwarded, and it should carry only what fits the widest audience the user expects.

## Finish

1. Build with zero problems and zero layout issues.
2. Look at every page as an image, at full size and on the contact sheet, where the [rhythm](pacing.md#failure-signs) shows. The contact sheet shows a page at about the width of a phone held sideways: the claim, its number and the labels on the marks must read there, and only detail may need a zoom. The checks cannot see a wrong claim, a title that lost its subject, a figure that answers another question, a figure without a point, or an awkward empty half.
3. Read all titles and bullets once more against [wording](wording.md), then fix, build and look again.
4. Search the text read back from the PDF for private terms. Keep the term list outside the deck folder.

```bash
rg -n -i -f <private-terms-file> <deck-folder>/audit/text.txt
```

No match means only that the listed terms are absent. The sentence-by-sentence pass above is what finds context the list did not anticipate. The file starts with the PDF's file name and title, and bookmarks repeat the page titles, so the search covers them too.

5. Tell the user what changed since the last version, what a cold reader took as the point, and what stayed unverified. Posting or sending the deck needs their word.
