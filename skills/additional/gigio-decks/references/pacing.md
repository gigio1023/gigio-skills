# Pacing

## Contents

- [Weights](#weights)
- [Choosing a weight](#choosing-a-weight)
- [Message pages](#message-pages)
- [Light pages](#light-pages)
- [Heavy pages](#heavy-pages)
- [Sequence](#sequence)
- [Reading depths](#reading-depths)
- [Failure signs](#failure-signs)

Decide the weight of each page before drawing. A deck where every page is a strong figure has no strong page: the reader works equally hard everywhere, and the point stands among the marks instead of in front of them. A light chart is still a chart to decode, so some pages carry no figure at all.

## Weights

| `s.weight` | The page holds | Characters | Long lines |
| --- | --- | ---: | ---: |
| `message` | What the figures mean, as a large title and a few nested bullets; no figure | 300 | exempt; each bullet fits one line |
| `light` | One message and one large figure or number | 270 | 2 |
| `standard` (default) | One comparison with its conditions | 450 | 4 |
| `heavy` | A system structure or a full condition matrix | 660 | 6 |
| `reference` | Glossary and full tables, in the appendix | exempt | exempt |

Characters are the non-space characters of everything on the page. A long line has more than 34; the title and foot line are not counted as lines. These are house values. They are ceilings, not targets: a page that needs 180 characters stays at 180.

## Choosing a weight

Choose by how many things the reader must hold together to get the point, and by how much the deck depends on that point. The amount of material available is not a reason.

Read the titles in order and mark where a reader would stop and ask "so what do I take from this?". Those places want a message page. A page whose evidence is a shape, such as a structure, a spread or a trend, wants a figure. A page whose content is a reason, a decision or a limit is usually clearer in words: do not invent a diagram for it.

## Message pages

`S.message(section, title, points)` draws one: a large title, then one to four points with short details nested under them. The empty space around it is what makes it read as emphasis, so do not fill it.

Convert before you insert. First look for pages whose content is words by nature: an assumption, a criterion, a decision, a limit. Turn those into message pages and move their diagram or table to the appendix or out. Insert a new one only for a conclusion that several figures support together and none of them states. Fresh readers found the converted pages a useful pause and called the inserted ones that repeated or announced other pages removable.

| Place | What it says |
| --- | --- |
| Page 1 (overview) | The gist in plain text: the answer as title, what was worked on, the main reasons or blockers, and which pages show each part |
| Before the results | What was assumed, and what counts as success |
| After a run of figures | What they settle together, and what they do not settle |
| Near the end | What changes now, and what is still unknown |

These are the places to consider, not a set to complete. A short deck may need one. Pages with the same sparse layout feel like section breaks when they come too often.

- It says something that no single figure page says: a sum, a consequence or a decision. A page that lists the titles before it is a summary, and a page that announces the next ones is a signpost: drop both.
- A point is a short statement. A detail under it is its reason, number or condition, in a few words. A bullet that needs two lines is two bullets or a sentence to cut. Both follow [wording](wording.md).
- Two or three points are usual, each with one or two details. Nest because one supports the other, not to fit more in.
- It claims no more than the figures do. Words lose the dashed cells, the different test and the small sample that a figure still shows, so check every line against its page, and point to the page with the measurement rather than the one with the diagram.
- At most one or two numbers per point, each shown on a figure page or recorded in the claims file, in the same direction as there: not 67% wrong for 33% right.
- No icons, boxes or small charts. If a point needs one, it belongs on a figure page.

## Light pages

A light page is not a standard page with text deleted. Content that does not serve its one message moves to the appendix or goes, and the figure grows to fill the page. It still stands alone as a screenshot, with its subject, claim and number.

In the calibration decks, what worked was one bar or two numbers drawn at three to five times the usual size, with numbers at 36 to 116 canvas units, and the second chart and the gray line under each row moved to an appendix page reached with `ref()`. A page that held two charts became one chart in the body and one in the appendix; that was the most common fix. Keeping the old figure and only deleting text did not work.

## Heavy pages

A page earns this weight when the reader has to see many relations together. Give it a large shape that reads at a glance and detail that reads up close, often called a micro/macro design, with one focal element. Follow it with a message or light page.

## Sequence

Let the content set the rhythm, strong then weak, and vary it: two figures and a message, then one figure and a message, then three. A fixed alternation is as flat as none. The build stops only the extremes. It checks the first four in every deck and the others from 8 body pages, meaning the pages that are not `reference`.

- The first page is a `message` page (`S.message`): a text-only overview so the gist reads at a glance, followed by a figure on page 2.
- Never two heavy pages in a row.
- Never two message pages in a row.
- Reference pages come after the last body page.
- At least one message page; message pages are at most a third of the body and heavy pages about a fifth.

Two more things are printed as a `NOTE` and do not fail the build: more than four figure pages in a row, and more than three pages without a light or message page. Go to that place and decide. If the reader needs to hear what the pages add up to, write a message page. If the figures form one sequence, leave them; a message page with nothing new to say is worse than a long run.

Keep the body short. Detail goes to reference pages in an appendix, pointed to with `ref()`.

## Reading depths

A page reads at three depths: the title with one emphasised mark in a few seconds, then the figure, then the gray detail. A gray second line under every label is the usual hidden source of density. Keep it only where it changes the reading.

## Failure signs

- The deck was cut to fit the limits and lost its point. Pacing decides how a page looks; what it is for comes from the [argument](argument.md).
- On the contact sheet, every page looks equally thick, or every page is a chart.
- The point can be found on a page only after decoding its figure.
- Message pages repeat the titles around them, or the deck turns into a list of bullets.
- A light page is a small figure in an empty page.

The build prints each page's weight and character count with a small bar, so the rhythm shows in the terminal. The bar counts words only, so judge the contact sheet too.
