# Pacing

## Contents

- [Weights](#weights)
- [Choosing a weight](#choosing-a-weight)
- [Light pages](#light-pages)
- [Heavy pages](#heavy-pages)
- [Sequence](#sequence)
- [Reading depths](#reading-depths)
- [Failure signs](#failure-signs)

Decide the weight of each page at the storyline step, before drawing. When every page is equally full, the reader gets no pause and no sign of which page matters. When every page is equally sparse, a structure the reader needs to see whole is cut apart.

## Weights

| `s.weight` | The page holds | Characters | Long lines |
| --- | --- | ---: | ---: |
| `light` | One message and one large figure or number | 270 | 2 |
| `standard` (default) | One comparison with its conditions | 450 | 4 |
| `heavy` | A system structure or a full condition matrix | 660 | 6 |
| `reference` | Glossary and full tables, in the appendix | exempt | exempt |

Characters are the non-space characters of everything on the page. A long line has more than 34; the title and foot line are not counted as lines. These are house values calibrated on two decks. They are ceilings, not targets: a page that needs 180 characters stays at 180.

## Choosing a weight

Choose by how many things the reader must hold together to get the point, and by how much the deck depends on that point. The amount of material available is not a reason.

## Light pages

A light page is not a standard page with text deleted. Content that does not serve its one message moves to the appendix or goes, and the figure grows to fill the page. It still stands alone as a screenshot, with its subject, claim and number.

In the calibration decks, what worked was one bar or two numbers drawn at three to five times the usual size, with numbers at 36 to 116 canvas units, and the second chart and the gray line under each row moved to an appendix page reached with `ref()`. A page that held two charts became one chart in the body and one in the appendix; that was the most common fix. Keeping the old figure and only deleting text did not work.

## Heavy pages

A page earns this weight when the reader has to see many relations together. Give it a large shape that reads at a glance and detail that reads up close, often called a micro/macro design, with one focal element. The [overview](argument.md#the-opening) on the first page is often one. Follow it with a light page, or a standard one when the opening needs it.

## Sequence

These are house defaults over the body, meaning the pages that are not `reference`. The build checks the first two in every deck and the others from 8 body pages.

- Never two heavy pages in a row.
- Reference pages come after the last body page.
- Never more than three pages in a row without a light one.
- Heavy pages are at most about a fifth of the body: one in five, rounded. A heavy overview on the first page does not count, and its limit is 800 characters.

Keep the body short. Detail goes to reference pages in an appendix, pointed to with `ref()`.

## Reading depths

A page reads at three depths: the title with one emphasised mark in a few seconds, then the figure, then the gray detail. A gray second line under every label is the usual hidden source of density. Keep it only where it changes the reading.

## Failure signs

- The deck was cut to fit the limits and lost its point. Pacing decides how a page looks; what it is for comes from the [argument](argument.md).
- On the contact sheet, every page looks equally thick.
- A light page is a small figure in an empty page.

The build prints each page's weight and character count with a small bar, so the rhythm shows in the terminal. The bar counts words only, so judge the contact sheet too.
