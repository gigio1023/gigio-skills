# Composition

## Contents

- [Page grammar](#page-grammar)
- [Words](#words)
- [One thread](#one-thread)
- [Exact names](#exact-names)
- [System pages](#system-pages)
- [Numbers](#numbers)
- [Color and marks](#color-and-marks)
- [Removing chrome](#removing-chrome)

## Page grammar

This is the grammar of a figure page. A [message page](pacing.md#message-pages) has the section tag, a large title, nested bullets, the page number and, if needed, a foot line, and no figure.

A reader may meet any page alone, so each one says what it is about, what it claims and under which conditions. Top to bottom:

| Part | Content |
| --- | --- |
| Section tag | Where the page sits in the deck |
| Title | The page's claim where it has a verdict ("Same outcome in every run for most tickets", not "Stability results" and not only "31 tickets are right in all 3 runs"), otherwise a short name of what is shown ("How a ticket is judged"). See [titles](wording.md#titles) and [from value to meaning](argument.md#from-value-to-meaning) |
| Conditions | One line of label and value pairs: target, sample size, what one dot or square is. Left out when the title and the figure already say it |
| Figure | One, with labels written directly on the marks in place of a legend where space allows |
| Foot line | One gray line, only for a condition that changes the reading |
| Page number | For references in the chat thread |
| Status dot | Top right, only when a status such as "estimate" or "not yet graded" changes the reading |

If the title says something, nothing else on the page repeats it. On a figure page there are no bullets, takeaway boxes, grids of text cards, navigation chips or summary bars.

How much each part carries depends on the page's [weight](pacing.md).

A title, name or claim, must be readable without the previous page. "It beats the baseline" has no subject on a screenshot. Check that a short title has not changed the claim: "better, but not on long inputs" says the subject loses on long inputs, which differs from "better, though it still misses most long inputs".

## Words

A page over the limit for its [weight](pacing.md) usually has prose that a figure could carry, or two claims. Change the figure or split the page before shortening words into codes.

Read [wording](wording.md) before writing any text: 개조식 in Korean, the terse register of older academic slides in English. [Titles](wording.md#titles) mix short names with a few claims; everything else is noun phrases and short labels. Use the field's standard terms and explain each on the page where it is first used, beside the mark. The glossary repeats these for lookup and does not replace them. In a non-English deck, write everyday words in that language and keep established English field terms.

## One thread

The order of pages comes from the [argument](argument.md#order-by-the-readers-question). Keep the body short and put detail in an appendix of reference pages, the glossary among them. Point to pages with `ref('function_name')` so that the reference survives reordering.

Follow one real case from the cover to the page that shows how it is counted, and on to the limits it illustrates. Keep one recurring object with the same shape and label everywhere it appears, such as the ticket mark in the example deck. The reader learns it once and then reads later pages faster. Choose a case that is typical or instructive and say why it was chosen if it could read as the best one.

## Exact names

Experiments, metrics, grading methods, models, versions and components carry their exact standard English name wherever they appear, including the section tag. A group you form yourself, such as four kinds of change, gets a plain phrase that says what its members share, not a coined term. Never use "Experiment A/B", a letter, a number name or a shortened alias. A name coined during the work, for a model or a method you built, is not a standard name: call it what it is in the field, and check the usage in recent papers or documentation if unsure. A name that is too long is a layout problem: give it two lines with `tc`, or a wider column.

## System pages

Do not compress a system into what is easy to draw. Before drawing an architecture, read the real implementation and list its parts: entry, automated steps, control, workers, memory and records, validation, enforcement, models by role, and output. Leaving one out is a decision that the page states, not an accident. Then draw one heavy overview and a page for each part that matters, with counts from one real run.

When two sources disagree about a count, count at the component that sees everything, such as a proxy. Check that a category does not hide another: items counted as "rejected" may include ones that were in fact merged.

## Numbers

A slashed pair such as `7/21` makes the reader do the division, hides what the 21 is and cannot be compared with `33/40` at a glance. Write a share as a percentage and its sample size once, apart from it.

- **Share.** The percentage is the large mark. The sample size goes once in the condition line, the row label or the column head, as in "n = 994 dialogues". A row with a different size carries its own, and when every row differs, n is a column.
- **Unit.** Say what n counts, and count independent items. Seven tickets run three times are "7 tickets × 3 runs", not n = 21.
- **Precision.** Whole percentages below n = 100, at most one decimal above. Round once, from the counts, never from a percentage that was already rounded.
- **Fewer than about 20 items.** One item moves the percentage by 5 points or more. Draw the items, as squares or dots, or write the count in words, such as "3 of the 8 servers". A percentage here never stands without its n beside it.
- **0% and 100%.** They read as "never" and "always". If the point rests on one, give the sample size beside it and how far the true rate could still be: with 0 events in n independent trials, the 95% upper bound is about 3/n, so 0% at n = 20 still allows about 14%.
- **Difference.** Between two percentages it is in percentage points. Ratios such as "7x" are for cost, time and size.
- **Counts that are the message stay counts**: "63 reports become 23 defects".

The build fails on a slashed pair. Write a date as 12-24 or in words.

## Color and marks

- Dark background and slate neutrals. Color carries two meanings only: sage for the subject or confirmed, coral for a problem. A third color is a sign that the page compares too much.
- The same subject keeps its color on all pages.
- Dashed means absent or not measured. A measured zero is drawn as a tick, so it never looks like a gap.
- Put a direction arrow, ↑ or ↓, on a metric whose good direction is not obvious.

## Removing chrome

Most late work is removal. After the content is right, delete boxes, chips, callouts, legends that direct labels replace, and any third color, one at a time. Keep a mark when its removal would change what the reader understands.
