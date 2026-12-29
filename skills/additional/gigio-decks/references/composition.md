# Composition

## Contents

- [Page grammar](#page-grammar)
- [Words](#words)
- [Storyline](#storyline)
- [One thread](#one-thread)
- [Exact names](#exact-names)
- [System pages](#system-pages)
- [Color and marks](#color-and-marks)
- [Removing chrome](#removing-chrome)

## Page grammar

A reader may meet any page alone, so each one says what it is about, what it claims and under which conditions. Top to bottom:

| Part | Content |
| --- | --- |
| Section tag | Where the page sits in the deck |
| Title | The claim as an assertion, with its number: "31 of 40 tickets are right in all 3 runs", not "Stability results" |
| Conditions | One line of label and value pairs: target, sample size, what one dot or square is |
| Figure | One, with labels written directly on the marks in place of a legend where space allows |
| Foot line | One gray sentence, only for a condition that changes the reading |
| Page number | For references in the chat thread |
| Status dot | Top right, only when a status such as "estimate" or "not yet graded" changes the reading |

If the title says something, nothing else on the page repeats it. There are no bullets, takeaway boxes, grids of text cards, navigation chips or summary bars.

How much each part carries depends on the page's [weight](pacing.md).

A title must be readable without the previous page. "It beats the baseline" has no subject on a screenshot. Check that a short title has not changed the claim: "better, but not on long inputs" says the subject loses on long inputs, which differs from "better, though it still misses most long inputs".

## Words

A page over the limit for its [weight](pacing.md) usually has prose that a figure could carry, or two claims. Change the figure or split the page before shortening words into codes.

The title is a sentence. Everything else is noun phrases and short labels. Use the field's standard terms and explain each at first use, on the page or in the glossary. In a non-English deck, write everyday words in that language and keep established English field terms.

## Storyline

For a reader with no context, a results deck usually runs in this order. Drop what the content does not need.

1. Cover: the main figure and three or four numbers.
2. Summary table: question, compared with, result, status, page.
3. What was tested.
4. Conditions.
5. How one item is counted.
6. How to read the number.
7. Results.
8. What limits them.
9. What is next.
10. Glossary.

Keep the body short and put detail in an appendix of reference pages, the glossary among them. Point to pages with `ref('function_name')` so that the reference survives reordering.

## One thread

Follow one real case from the cover to the page that shows how it is counted, and on to the limits it illustrates. Keep one recurring object with the same shape and label everywhere it appears, such as the ticket mark in the example deck. The reader learns it once and then reads later pages faster. Choose a case that is typical or instructive and say why it was chosen if it could read as the best one.

## Exact names

Experiments, metrics, grading methods, models, versions and components carry their exact standard English name wherever they appear, including the section tag. Never use "Experiment A/B", a letter, a number name or a shortened alias. A name that is too long is a layout problem: give it two lines with `tc`, or a wider column.

## System pages

Do not compress a system into what is easy to draw. Before drawing an architecture, read the real implementation and list its parts: entry, automated steps, control, workers, memory and records, validation, enforcement, models by role, and output. Leaving one out is a decision that the page states, not an accident. Then draw one heavy overview and a page for each part that matters, with counts from one real run.

When two sources disagree about a count, count at the component that sees everything, such as a proxy. Check that a category does not hide another: items counted as "rejected" may include ones that were in fact merged.

## Color and marks

- Dark background and slate neutrals. Color carries two meanings only: sage for the subject or confirmed, coral for a problem. A third color is a sign that the page compares too much.
- The same subject keeps its color on all pages.
- Dashed means absent or not measured. A measured zero is drawn as a tick, so it never looks like a gap.
- Put a direction arrow, ↑ or ↓, on each metric.
- Give n/N next to a percentage.

## Removing chrome

Most late work is removal. After the content is right, delete boxes, chips, callouts, legends that direct labels replace, and any third color, one at a time. Keep a mark when its removal would change what the reader understands.
