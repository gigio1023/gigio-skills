# Components

Each block below exists in `assets/template.html`. Copy the markup from there; this page says what each block is for. Class names are short because the report is written by hand.

## Contents

- [Page head](#page-head)
- [Summary box](#summary-box)
- [Sections and bullets](#sections-and-bullets)
- [Tables](#tables)
- [Figures](#figures)
- [Boxes](#boxes)
- [Attachments](#attachments)
- [Page control](#page-control)

## Page head

`div.meta` holds the date and the authoring unit, right-aligned, in the form `2026. 3. 2.(월)　시설운영팀`. `div.title` is the double-ruled title box: `div.pre` is the subtitle between hyphens, listing the two or three things the report covers, and `h1` is the title. Keep the title on one line when possible. `h1.tight` shrinks it and forbids wrapping, for a title a few characters too long.

## Summary box

`div.summary` with the caption `< 요 약 >` and one `ul.sq`. Three to six bullets. Use `b.u` to underline the one phrase per bullet that the reader must not miss, and at most once per bullet. A `div.ar` under a bullet adds a consequence line.

## Sections and bullets

`h2` with `span.no` for the Roman numeral (Ⅰ, Ⅱ, Ⅲ) and `span.tx` for the heading. Section headings are noun phrases.

Type steps down with the bullet level as in ministry reports: 22pt title, 17pt section headings, □ lines at 15pt, ○ at 14pt, - and ⇒ at 13pt, ※ notes at 12pt in gothic, tables at 12pt. These sizes are the template's; keep them when a report runs long and cut text instead.

| Markup | Symbol | Use |
|---|---|---|
| `ul.sq > li` | □ | one point of the argument |
| `ul.ci > li` | ○ | a sub-point, when a point has two or more parts of equal weight; often unnecessary |
| `ul.da > li` | - | detail, example or figure under a point |
| `div.ar` | ⇒ | what follows from the line above: consequence, implication, action |
| `div.note` | ※ | condition, basis or caveat for the table or bullet just above |

A □ bullet may open with a bold bracketed lead-in, `<b>(현황)</b>`, that names what the bullet is about. Nest `ul.da` and `div.ar` inside the `li` they belong to.

## Tables

`table.grid` with a gray header row. Put the caption above it in `div.tcap` in the form `< 방안 비교 >`, and wrap caption and table together in `div.keep` so they stay on one page.

| Class | Use |
|---|---|
| `td.k` | row label: gray fill, bold, centered, 20% wide by default |
| `td.c` | centered short value such as a number or a status word |
| `td.n` | narrow sequence number |
| `tr.hl` | the one row the reader should look at; say so in the caption |

Set a different first-column width with an inline `style="width:28%"`. Use at most five columns. A cell holds a value or a short phrase; reasoning goes in bullets beside the table. Put a `div.note` directly under a table for its basis or period.

## Figures

`div.fig` wraps one figure and keeps it on one page. Inside it, in this order: `div.fcap` with the caption in the form `< 적용 절차 >`, an optional `div.unit` such as `(단위: %)`, the figure itself, and an optional `div.fsrc` that starts with `* 자료:` or `* 주:`.

| Markup | Use |
|---|---|
| `div.flow` | a row of boxes read left to right: steps of a procedure, 현행 and 개선, parts of a structure |
| `div.st` | one box. `div.hd` is its navy header band, `div.bd` its body. `st.w` is one and a half times as wide, `st.hl` tints the box the reader should look at |
| `div.to` | the ▶ arrow between two boxes. Leave it out between boxes that are parallel, not sequential |
| `div.it` | a ruled item inside a body, for a box that holds two or three separate things. `it.hl` fills it navy |
| `span.tag` | a short value inside a body, such as one condition of a request. `tag.hl` fills it navy |
| `span.pt` | the one phrase in the figure the reader must not miss |
| `svg.chart` | a data chart written by `scripts/make_chart.py` |

[Figures](figures.md) says when a figure earns its place, which form to use and how to make a chart.

## Boxes

`div.defbox` holds one statement the report turns on, such as a proposed definition or the target of a change, with a short `div.cap` caption. Use it once or twice per report.

`div.decide` holds the decisions the reader must make, as an ordered list of questions. Options for one question go in a nested `ul.da`.

## Attachments

`section.attach` with `div.attach-tag` (붙임 1, 붙임 2) and a centered `h3`. Tables inside use smaller gothic type and left-aligned row labels. The last attachment lists sources in `ul.src`; each `li` carries its number in `data-n="1."`, then the title, a line break and the URL. Evidence the body leaves out goes here: reference tables, term mappings, identifiers, source lists.

## Page control

`.keep` forbids a page break inside a block. `.pb` starts a block on a new page: use it on the first attachment and on any attachment that would otherwise start near the bottom of a page. Table rows and □ bullets already avoid breaking inside. Remove the `keep` wrapper from a table longer than half a page so it can split between rows; the header row repeats.
