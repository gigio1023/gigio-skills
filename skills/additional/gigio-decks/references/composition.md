# Composition

## Contents

- [Page frame](#page-frame)
- [Layouts](#layouts)
- [Overview figure](#overview-figure)
- [Grid and white space](#grid-and-white-space)
- [Boxes, rules and color](#boxes-rules-and-color)
- [One thread](#one-thread)
- [Exact names](#exact-names)
- [System pages](#system-pages)
- [Numbers](#numbers)
- [Removal](#removal)

## Page frame

The canvas is 1280 × 720. Every page after the cover has the same frame, so the reader finds the same thing in the same place.

| Part | Place and size | Content |
| --- | --- | --- |
| Section name | Top left under a short accent line, 13.5 px | Where the page sits in the deck |
| Title | 26 px bold, 30 px on an index or a message page, one or two lines | The claim, or the name of what is shown |
| Scope line | 15 px, one line | What was measured, on how many, under which condition |
| Stage | From about y 162 to 656 | The figure, the table or the words |
| Status | Pale pill, top right | Only a status that changes the reading, such as "estimate" or "not graded yet" |
| Foot line | 13 px under the bottom hairline | Source, definition of a term, a note on the axis |
| Page number | Bottom right, as in `04 / 12` | For references in the chat thread |

A reader may meet any page alone. The title and the scope line together say what was tested on what. "It beats the baseline" has no subject on a screenshot.

The foot line is read last, and often not at all. A condition that changes the reading belongs in the scope line or in a takeaway. If the page cannot be understood without its foot line, the page is wrong.

## Layouts

**Cover.** See [the opening](argument.md#the-opening). The brief cover is type and thin rules: the title, a band with research and purpose side by side, and the findings with their pages at the right edge. The space between the findings stays empty. On a cover with `kpis`, color one or two of the numbers: the answer in `ACCENT`, the main problem in `ALERT`. If all four are colored, none stands out.

**Index.** One row for each part: its number, a name of two to five words, one line on what it answers, its pages. Write the lines in one grammatical form. A tag such as "Limit" or "Decision" marks one or two rows; on every row it marks none.

**Split.** The usual page for evidence, because the reader has no presenter. The figure takes about 62% of the width. Beside it stand an optional large number and two or three takeaways, each a bold lead with one to three short lines. Two small charts that share their row labels may stand above each other; give them the same `label_w`, so that both start at the same x. Two takeaways stand level with the two parts of `s.stage.rows(2, 34)`, so write them in the order of the charts.

**One figure.** `S(...)` leaves the whole stage to an overview figure, a system diagram, a line chart or small multiples. Put the meaning into the figure with a `callout` on the mark that carries the claim, or with a named line at the chosen setting.

**Table.** `S.booktabs` is for exact values that are read across rows and columns. Group the rows under headings, sort them by the value that matters, and mark one row or one column as focal. Add `takeaways` when the table alone does not say where to look. A table of up to five rows leaves half of the page empty: do not stretch its rows, but draw it with `booktabs_table` in one part of a split and a chart of its main row in the other.

**Comparison.** `S.compare` sets two states side by side. Group the pairs into two to four themes by what they change, and name what each theme is about in its gloss. Eight changes in a row are a list, not a page. Write both sides of a pair in the same grammatical form, so that the difference is the only thing that differs.

**Message.** See [message pages](pacing.md#message-pages).

## Overview figure

Page 3 carries the study as the first figure of a paper does: someone who sees only this page can retell what was done. Before drawing, write down what goes in, what is compared, what stays the same, how one case is judged and what came out. Each of these becomes a panel or a fixed place in the figure. Three or four panels are usual, lettered in reading order from the input at the left to the outcome at the right.

| Part of the study | Draw it with |
| --- | --- |
| A stage, a condition or a system under comparison | `panel`, with a letter as its `badge`; only the subject in `accent` |
| An input, a sequence, a split of the data, the stages of a pipeline | `token_strip` |
| What a stretch of the strip is or does | `bracket` above or below it |
| A component | `node`, at most one of them `solid` |
| What passes from one part to the next | `route` or `arrow`, labeled with what passes |
| A status, a verdict or a change from the baseline | `pill` |

- **One case.** Its real text or values stand in the figure, and the reader can follow it from the first panel to the last.
- **Same thing, same place.** Conditions that are compared stand under each other and share their edges, and the outcome of each stands level with it. The difference then shows without a legend.
- **Scale.** Where the parts of a strip have a size, such as tokens or tickets, their widths follow it, and the foot line says so.
- **Color.** The panel and the path of the subject carry `ACCENT`, a problem `ALERT`, everything else stays slate.
- **Words.** Names and short labels. How a method works in detail gets its own page. A figure that passes its 600 characters is two figures, and a panel inside a panel is one too many.

## Grid and white space

Content sits on 12 columns with 24 px gutters between x 56 and 1224. `col(start, span)` gives a column, and `s.stage.cols([2, 1])` or `s.stage.rows(3)` divides the free space. Parts that belong together share an edge: the title, the chart labels and the table start at x 56.

White space separates groups, so it must be uneven: small inside a group, large between groups. Equal gaps everywhere make a page read as a list of equal things. An empty band at the bottom is not white space but a figure that is too small: enlarge it, spread the content over the stage, or merge two pages.

The build measures the share of 32 px cells in which nothing is drawn. The example pages lie between 29% and 59%. The limits are in [balance](pacing.md#balance).

## Boxes, rules and color

- **Boxes.** A box is a part of a diagram: `node` for a component, `zone` for a lane or a trust boundary, `panel` for a part of an overview figure. A statement never gets a box for emphasis. Each outline adds edges that the eye has to sort out, and ten boxes on a page look equally important.
- **Pills.** A `pill` says in one to three words how to read the thing beside it: a status, a verdict, a change from the baseline. A sentence in a pill is a box around a statement.
- **Rules.** A heavier line opens a table or a block, a hairline separates its rows. Vertical lines only between two columns of different kind, such as a figure and its takeaways.
- **Color.** `ACCENT` is the subject of the deck. `ALERT` is a problem, a risk or a regression. `TEAL` is for something confirmed, or for a second subject, and never appears with both others on one page. Everything else is slate: `SLATE2` for the background data, `GRAPHITE` for thin lines and for a third series.
- **Constancy.** The same subject keeps its color on all pages.
- **Tints.** One pale tint may mark one focal row: the kit draws it. `panel`, `token_strip` and `pill` bring their own tints, with words that stay readable on them. Elsewhere use `ALERT` solid or as an outline, because a tint of a warm color turns brown or gray.
- **Dashes.** A dashed outline means absent, not measured, or a boundary that requests cross.
- **Direction.** Put ↑ or ↓ on a metric whose good direction is not obvious.

Light paper is the default. `K.set_theme('dark')` is an option for a deck that will be projected in a dark room, or when the user asks for it.

## One thread

Follow one real case from the overview figure to the page that shows how it is counted, and on to the limits it illustrates. Keep a recurring object in the same shape and color everywhere. Choose a case that is typical or instructive, and say why it was chosen if it could read as the best one.

Keep the body short and put detail in an appendix of reference pages, the glossary among them. Point to pages with `ref('function_name')`, so that the reference survives reordering.

## Exact names

Experiments, metrics, grading methods, models, versions and components carry their exact standard English name wherever they appear. Never use "Experiment A/B", a letter, a number name or a shortened alias. A group you form yourself, such as four kinds of change, gets a plain phrase that says what its members share. A name coined during the work is not a standard name: call it what it is in the field, and check the usage in papers or documentation if unsure. A name that is too long is a layout problem: give it two lines or a wider column.

## System pages

Do not compress a system into what is easy to draw. Before drawing an architecture, read the real implementation and list its parts: entry, automated steps, control, workers, memory and records, validation, enforcement, models by role, and output. Leaving one out is a decision that the page states. Then draw one heavy overview and a page for each part that matters, with counts from one real run.

Draw lanes by who owns or trusts what, and let connectors run mostly in one direction. Label a connector with what passes through it. One node is `solid`: the part the deck is about.

When two sources disagree about a count, count at the component that sees everything, such as a proxy. Check that a category does not hide another: items counted as "rejected" may include ones that were in fact merged.

## Numbers

A slashed pair such as `7/21` makes the reader do the division, hides what the 21 is and cannot be compared with `33/40` at a glance. The build fails on one. Write a share as a percentage and its sample size once, apart from it.

- **Share.** The percentage is the large mark. The sample size goes once in the scope line, the row label or the column head. When every row has a different size, n is a column.
- **Unit.** Say what n counts, and count independent items. Seven tickets run three times are "7 tickets, 3 runs each", not n = 21. A `%` belongs in the value text, as in `'83%'`; a word such as USD or ms is a separate unit in smaller type.
- **Precision.** Whole percentages below n = 100, at most one decimal above. Round once, from the counts, never from a percentage that was already rounded.
- **Uncertainty.** Repeats are drawn as dots, a range as a band or whiskers, and the scope line says which. A single run is called one.
- **Fewer than about 20 items.** One item moves the percentage by 5 points or more. Draw the items, or write the count in words, such as "3 of the 8 servers".
- **0% and 100%.** They read as "never" and "always". If the point rests on one, give the sample size beside it and how far the true rate could still be: with 0 events in n independent trials, the 95% upper bound is about 3/n, so 0% at n = 20 still allows about 14%.
- **Difference.** Between two percentages it is in percentage points. Ratios such as "7 times" are for cost, time and size.
- **Baseline.** A large number never stands alone. Its note gives what it is compared with.
- **Counts that are the message stay counts**: "63 reports become 23 defects".

Write a date as 12-24 or in words.

## Removal

Most late work is removal. After the content is right, take away boxes, chips, legends that direct labels replace, and any third color, one at a time. Keep a mark when its removal would change what the reader understands.
