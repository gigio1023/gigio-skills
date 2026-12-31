# Forms

Choose the form from the question the page answers, before drawing anything. If the answer is a reason, a decision or a limit rather than something to see, use a [message page](pacing.md#message-pages) instead of a figure.

| The reader asks | Form | Kit call |
| --- | --- | --- |
| What is the gist of this deck, at a glance? | [Text-only overview](argument.md#the-opening) on page 1: answer title and 2 to 4 short nested bullets | `S.message` |
| What was done here, in one picture (page 2)? | [Visual overview](argument.md#the-opening): the object, the methods, how it was judged, what came out | `panel`, `arrow`, `hbar` |
| What changed in the design? | As-is and to-be on the same grid, with the unchanged parts in the same place | `panel`, `arrow`, `route` |
| What gets better and what gets worse? | Two columns of measured or expected differences, each marked as one or the other | `hbar`, `two` |
| What happened to single things as they went through steps? | Counted squares, one per item | `sq` |
| What is the mean, and how much do repeats differ? | Dots on a shared axis with a mean mark | `axis`, `dots` |
| Which ranks first, or which costs more? | Bars from zero | `hbar`, `rect` |
| What are the parts of this whole? | One stacked bar | `stack` |
| How wide is the spread or the interval? | Range bar on an axis | `axis`, `line` |
| How did it change over time? | Line or columns | `path`, `rect` |
| How do two conditions differ per item? | Paired bars | `hbar` |
| Who has what, or what was covered? | Matrix | `rect`, `tc` |
| How does it work? | Process flow carrying real values | `panel`, `arrow`, `route` |
| What are these few exact values? | Open table with hairlines | `table` |

## Squares

Squares earn their place only where the reader follows or counts single items: 63 reports become 23 unique ones, or one ticket is right in two runs and wrong in the third. Repeated objects help while the count is small.

An average, share, cost or range drawn as squares is a chart drawn badly. A mean is not a count of anything, and a grid of 100 squares makes the reader count what a bar shows at once. They look tidy, which is why they spread.

A square is never partial. `sq` fails the build on a fractional count.

## Variation

Two or three pages in a row do not use the same form unless the reader is meant to compare them. When the same form is needed for comparison, keep its axis, order and position, so that only the data changes.

Variation follows from different questions. If every page wants the same form, check whether the pages are asking the same question and should be one.
