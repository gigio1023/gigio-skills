# Forms

## Choice by question

Choose the form from the question the figure answers, before drawing anything. If the answer is a reason, a decision or a limit rather than something to see, use a [message page](pacing.md#message-pages).

| The reader asks | Form | Kit call |
| --- | --- | --- |
| Which is largest, and by how much? | Bars from zero | `bars` |
| How do many items rank? | Lollipop: dots on stems from zero, for more than about eight rows | `lollipop` |
| What is the mean, and how much do repeats differ? | One pale dot per run and a tick at the mean | `dot_plot` with a list as the value |
| How far did each item move between two states? | Dumbbell: two dots joined by a line | `dot_plot` with two marks in a row |
| How do two or three series differ in each group? | Columns side by side, with whiskers where there are repeats | `grouped_bars` |
| How does it change over time, size or a setting? | Lines with the name at the end, a band for the range | `line_chart` |
| Does the same pattern hold in every case? | Panels of one size on one scale | `small_multiples` |
| What are the parts of this whole? | One stacked bar | `stack` |
| What are the exact values? | Table with horizontal rules only | `S.booktabs`, `booktabs_table` |
| What changed in how it works? | Pairs of before and after under two to four themes | `S.compare` |
| What changed in the design? | As-is and to-be on one grid, with the unchanged parts in the same place | `zone`, `node`, `route` |
| How does it work? | Lanes by owner, with one real case passing through | `zone`, `node`, `route` |
| How was the whole study done? | Overview figure: lettered panels from the input to the outcome, with one real case passing through | `panel`, `token_strip`, `bracket`, `pill`, `route` |
| What is a sequence made of, and in which order? | Strip of named segments, with brackets over the stretches that matter | `token_strip`, `bracket` |
| What happened to single things? | Counted squares, one per item | `sq` |
| How large is this one number? | The number itself, with its baseline | `metric` of `S.split`, `kpi_strip` |
| What does this deck answer, and where? | Index rows with page references | `S.index` |

Position on a common scale is read more accurately than length, and length more accurately than angle or area. When two forms would do, take the one higher in that order. There is no pie chart in the kit: use one stacked bar.

`stack` and `token_strip` look alike and answer different questions. A `stack` compares the shares of a total and prints their values. A `token_strip` shows what each part is and what comes after what, so its names stand inside the segments. The parts of an overview figure are described under [overview figure](composition.md#overview-figure).

## Axes and labels

- **Zero.** Bars and columns start at zero, always. When the values lie far from zero and the difference matters, use dots or lines, whose scale may start elsewhere, and say so in the foot line.
- **Direct labels.** The value stands at the end of its bar, the name at the end of its line. `grouped_bars` names its series in a row above the columns; `key` draws such a legend for a chart of your own.
- **Axis or values.** When every value is printed, leave out the axis with `ticks=()`. When the shape matters, keep the axis and print only the values the text refers to.
- **Gridlines.** Faint, and only across the value axis. The kit draws no frame around a plot.
- **One scale.** Two charts that the reader compares use the same scale, and the caption of the second says so. Never put two measures on one plot with two axes: draw two panels.
- **Order.** Sort rows by value unless they have an order of their own, and keep the same order on every page.
- **Chart heading.** With two charts on a page, each gets a `caption`: a bold name, then how to read its marks in gray. That reading key stands at the chart, not in the scope line.
- **Reference.** A target, a baseline or a chosen setting is a named dashed line: `ref` in `dot_plot` and `bars`, `marks` in `line_chart`.
- **Missing, zero and estimated.** `None` draws a dashed stub with the words "not measured". A measured zero has its value and no bar. An estimate among measured values gets a pale fill, `mix(ACCENT, .4)`, and the word "estimate" in its label or in the caption.
- **Uncertainty.** Repeats, a band or whiskers. The scope line says which one and over how many runs.

## Squares

Squares are for single items that the reader follows or counts: 63 reports become 23 unique ones, or one ticket is right in two runs and wrong in the third. An average, a share or a cost goes on a bar, which shows at once what squares make the reader count. `sq` draws whole squares only and fails the build on a fraction.

## Variation

Two or three pages in a row do not use the same form unless the reader is meant to compare them. When the same form is needed for comparison, keep its axis, order and position, so that only the data changes.

Variation follows from different questions. If every page wants the same form, check whether the pages are asking the same question and should be one.
