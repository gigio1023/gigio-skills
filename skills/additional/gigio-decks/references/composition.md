# Composition

## Contents

- [Page grammar](#page-grammar)
- [Words](#words)
- [Storyline](#storyline)
- [One thread](#one-thread)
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

If the title says something, nothing else on the page repeats it. There are no bullets, takeaway boxes, card grids, navigation chips or summary bars.

A title must be readable without the previous page. "It beats the baseline" has no subject on a screenshot. Check that a short title has not changed the claim: "better, but not on long inputs" says the subject loses on long inputs, which differs from "better, though it still misses most long inputs".

## Words

Keep a page near 300 to 500 non-space characters. The build counts everything on the page and fails over 520, or when more than 5 lines other than the title and foot line are longer than 34 characters. These limits come from decks their author accepted, not from a study; treat them as a working default.

A page over the limit usually has prose that a figure could carry, or two claims. Change the figure or split the page before shortening words into codes. A reference page such as a glossary may set `s.dense = True`.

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

Point to pages with `ref('function_name')` so that the reference survives reordering.

## One thread

Follow one real case from the cover to the page that shows how it is counted, and on to the limits it illustrates. Keep one recurring object with the same shape and label everywhere it appears, such as the ticket mark in the example deck. The reader learns it once and then reads later pages faster. Choose a case that is typical or instructive and say why it was chosen if it could read as the best one.

## Color and marks

- Dark background and slate neutrals. Color carries two meanings only: sage for the subject or confirmed, coral for a problem. A third color is a sign that the page compares too much.
- The same subject keeps its color on all pages.
- Dashed means absent or not measured. A measured zero is drawn as a tick, so it never looks like a gap.
- Put a direction arrow, ↑ or ↓, on each metric.
- Give n/N next to a percentage.

## Removing chrome

Most late work is removal. After the content is right, delete boxes, chips, callouts, legends that direct labels replace, and any third color, one at a time. Keep a mark when its removal would change what the reader understands.
