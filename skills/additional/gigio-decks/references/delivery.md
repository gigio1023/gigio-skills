# Page review and delivery pass

The page review belongs to every build. The rest runs after the [cold read](cold-read.md) has passed.

## Page review

The build sees fit, contrast and balance. It does not see these, so look for them on every page at full size:

| On the page | Repair |
| --- | --- |
| The strongest mark is not what the title is about | Give that mark the color and the size, and turn the others to slate |
| The title claims more than the figure shows, or lost its subject | Lower the claim, or name the subject |
| The figure answers another question than the title | Change one of them |
| The cover needs an abbreviation, a method name or a number that only a later page explains | Say it in plain words, or leave it to that page |
| A large number whose label does not say what it measures | Name the measure: "Right team, one topic" instead of "One-topic tickets" |
| Takeaways read the chart aloud | Write the consequence, the exception and the limit |
| A condition that changes the reading stands in the foot line | Move it to the scope line or a takeaway |
| A word that only the project understands, such as "after the merge" | Name the reference point |
| A unit split from its number, or one short word alone on a line | Shorten the text, widen its block or set the line break yourself with `\n` |
| A label closer to another mark than to its own | Move it, or use a `callout` |
| Columns side by side that end at different heights | Even out the amount of text, or change `ratio` |
| One subject in two colors, or two subjects in one color | Fix the color map at the top of `slides.py` |

On the contact sheet a page is about as wide as a phone held sideways. The claim, its number and the labels on the marks must read there; only detail may need a zoom. When every page looks equally thick, or every page is a chart without words beside it, go back to [pacing](pacing.md).

## Numbers

Every number on a page traces to a source. `claims.md` beside the deck, outside the PDF, has one row per number or group: what the page says, where it comes from, and how it was derived. The example deck has a [claims file](../assets/example/claims.md).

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
| A comparison in which the new version is worse | Defaults, dates and plans the author made up |
| That data or an example is invented, on each page that shows it | Who did what |

Something you cannot know, such as whether a partner's name may appear or whether a date was agreed, needs a question to the user. Without an answer, leave it out. Consider where the file can travel: a PDF in a chat gets forwarded, and it should carry only what fits the widest audience the user expects.

## Private terms

Search the text read back from the PDF, and keep the term list outside the deck folder:

```bash
rg -n -i -f <private-terms-file> <deck-folder>/audit/text.txt
```

The file starts with the PDF's file name and title, and bookmarks repeat the page titles, so the search covers them too. No match means only that the listed terms are absent: the sentence-by-sentence pass above finds the context that the list did not anticipate.

Hand over the PDF only. The other outputs are for checking and stay in the deck folder.
