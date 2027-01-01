# Pacing

Decide the weight of each page before drawing. A deck where every page is a strong figure has no strong page: the reader works equally hard everywhere, and the point stands among the marks instead of in front of them.

## Weights

| `s.weight` | Set by | Characters | Long labels |
| --- | --- | ---: | ---: |
| `cover` | `S.cover` | 520 | 2 |
| `index` | `S.index` | 440 | 2 |
| `split` | `S.split`, and `S.booktabs` with takeaways | 520 | 4 |
| `message` | `S.message` | 420 | 0 |
| `standard` | `S(...)`, `S.booktabs`, `S.compare` | 480 | 4 |
| `light` | You, for one large chart or number | 240 | 2 |
| `heavy` | You, for a system diagram or a full condition matrix | 600 | 6 |
| `reference` | You, for a glossary or full tables in the appendix | exempt | exempt |

The count covers all text on the page without spaces. A Latin letter counts as two thirds of a Korean syllable or a digit, because the same content takes more letters in English. A long label has more than 28 characters counted in this way; text that a layout places and limits itself, such as the title, the scope line and the takeaways, is not counted as a label.

These are ceilings, not targets: a page that needs 180 characters stays at 180. A page over its limit usually has prose that a figure could carry, or two claims. Change the figure or split the page before shortening words into codes.

A deck whose pages all sit just under their limits reads as one dense document. When more than half of the body pages, heavy ones left out, use over 88% of their characters, the build gives a `NOTE`: give the second idea of a full page its own page, or move its detail to the appendix. A brief cover reads best at 220 to 380 characters.

## Words beside the evidence

This deck has no presenter, so the sentence a speaker would say beside the chart has to be on the page. That is the work of `S.split`, and it is the usual layout for evidence.

Read the titles in order and mark where a reader would stop and ask "so what do I take from this?". Each of those places needs takeaways on the page, or a message page after it. A page whose content is a reason, a decision or a limit is usually clearer in words alone: do not invent a diagram for it.

## Message pages

`S.message` draws ruled bands: a statement on the left, its reason, number or condition on the right. Two or three statements are usual.

Convert before you insert. First look for pages whose content is words by nature, such as an assumption, a criterion, a decision or a limit. Insert a new message page only for a conclusion that several figures support together and none of them states.

| Place | What it says |
| --- | --- |
| Before the results | What was assumed, and what counts as success |
| After a run of figures | What they settle together, and what they do not settle |
| Near the end | What changes now, what is blocked, what is still open: use tags for these |

- It says something that no single page says. A page that repeats the titles before it is a summary, and a page that announces the next ones is a signpost: drop both. The index stands once, on page 2, and is the signpost for the whole deck.
- It claims no more than the figures do. Words lose the small sample and the different test that a figure still shows, so check every line against its page.
- At most one or two numbers per statement, each shown on a figure page or recorded in the claims file, in the same direction as there: not 67% wrong for 33% right.
- No icons, boxes or small charts. If a statement needs one, it belongs on a figure page.

## Light and heavy pages

A light page is not a standard page with text deleted. One chart or one number is drawn at three to five times the usual size, and what does not serve its message moves to the appendix, reached with `ref()`.

A heavy page earns its weight when the reader has to see many relations together. Give it a large shape that reads at a glance, detail that reads up close and one focal element. Follow it with a split, light or message page. In a research deck the first heavy page is the [overview figure](composition.md#overview-figure).

## Sequence

Let the content set the rhythm, strong then weak, and vary it. The build stops only the extremes.

In every deck:

- Page 1 is `S.cover` or `S.message`, and a cover stands only there.
- Never two heavy pages in a row, and never two message pages in a row.
- Reference pages come after the last body page.

From 8 body pages, meaning the pages that are not `reference`:

- At least one page after the first is a split or a message page.
- Message pages are at most a third of the body, heavy pages about a fifth.
- More than four pages in a row that show evidence without saying what it means give a `NOTE`. Go to that place and decide: takeaways on one of them, a message page, or nothing if the figures form one sequence.
- An index starts that count anew. It says nothing about the evidence, so it does not serve as the split or message page after the first.

## Balance

The build measures white space, boxes and colors on the rendered pages, reference pages left out.

| Measure | `NOTE` | Fails |
| --- | --- | --- |
| Empty share of the page, in cells of 32 px | above 75% | above 82% or below 22% |
| Largest empty rectangle inside the margins | above 30% of the page | above 42% |
| Boxes that hold text | above 8, on a heavy page above 12 | above 12, on a heavy page above 16 |
| Hues | above 2 | above 3 |
| Contrast of text, under 24 px and from 24 px | | below 4.5 to 1, below 3 to 1 |

Bars, zones, panels, strips, pills, table tints and label plates do not count as boxes. A cell with any ink counts as used, so the space between text lines is not empty. The pale ground of a zone or a panel counts as used in the printed share, and as empty when the build decides whether a page is crowded. When a page is too empty, enlarge the figure or set its reading beside it; adding text only to fill the space makes it worse.

## Reading depths

A page reads at three depths: the title with one strong mark in a few seconds, then the figure or the takeaways, then the gray detail. Check each depth on its own. Cover everything but the title and the strongest mark: the claim must still hold. A gray second line under every label is the usual hidden source of density. Keep it only where it changes the reading.
