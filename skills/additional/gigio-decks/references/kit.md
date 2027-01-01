# Kit

## Contents

- [Setup](#setup)
- [Build](#build)
- [Deck file](#deck-file)
- [Colors and theme](#colors-and-theme)
- [Layouts](#layouts)
- [Charts](#charts)
- [Tables](#tables)
- [Diagrams](#diagrams)
- [Text and shapes](#text-and-shapes)
- [Failures](#failures)
- [Older decks](#older-decks)

## Setup

The scripts carry PEP 723 dependencies for `uv run --no-project`. Without `uv`, install the versions named at the top of `scripts/build.py` into a Python 3.10+ virtual environment and run the scripts with it.

Fonts are downloaded once, with pinned versions and SHA-256, to `~/.cache/gigio-decks/fonts`. Set `DECK_FONTS` to use another folder.

```bash
uv run --no-project scripts/fetch_fonts.py
```

Rendering needs a Chromium. The build tries, in this order, `DECK_CHROME`, `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH`, the browser that Playwright installed, `~/.agent-browser/browsers`, Chromium or Chrome on the `PATH`, and the macOS applications folders. It prints the one it used. If none starts, install Playwright's own once; on a Linux host without the system libraries add `--with-deps`, which asks for administrator rights.

```bash
uv run --no-project --with playwright==1.66.1 playwright install chromium
```

## Build

```bash
uv run --no-project scripts/build.py <deck-folder>
```

It prints the argument with each page title under its reason, then a table with the weight, character count, empty share, largest empty block and number of boxes of each page. Into the deck folder it writes the PDF, `report.html`, `figures/NN.svg`, `page_previews/NN.png`, `contact_NN.png` with up to eight pages on a sheet, `audit/text.txt` and `audit/outline.txt`.

Outputs of an earlier build are removed at the start, so images never outlive the deck that drew them. If `slides.py` itself fails, the earlier PDF stays and the build says so. Exit 0 is a clean build, 1 a deck problem or layout issue, 2 missing fonts, Chromium or `slides.py`.

## Deck file

`slides.py` defines `TITLE`, `PDF` (the file name), `POINT` (the [argument](argument.md#point)) and `LANG`, fills `K.CONF`, and registers one function per page. Page order is definition order.

```python
import slidekit as K
from slidekit import ACCENT, SLATE2, SUB, S, page

TITLE, PDF, LANG = 'Ticket router', 'ticket-router.pdf', 'en'
POINT = dict(...)
K.CONF['sections'] = {'accuracy': 'Accuracy'}        # the section name above each title
K.CONF['status'] = {'estimate': ('Estimate', SUB)}   # SUB draws a hollow dot, any other color a filled one
K.CONF['absent'] = 'not measured'                    # the words that charts use for a None


@page
def accuracy():
    s = S.split('accuracy', 'Small-model router beats keyword rules in every run',
                [('Fewer tickets to forward', 'Of 100 tickets, 17 still miss the right team, against 46 today.'),
                 ('Large model: 3 more points', 'The runs of the two models overlap.')],
                cond='600 tickets, 5 runs per router', status='estimate')
    s.bars(*s.stage, [('Keyword rules', 54, SLATE2), ('Small-model router', 83, ACCENT)], 100, ticks=(), fmt='{:.0f}%')
    return s
```

The [example deck](../assets/example/slides.py) has a complete argument, a data block and one page for each layout.

`ref('a')` prints a page number, `ref('a', 'b')` the range from a to b, and three or more names a list; for two separate pages call it twice.

Hold the data once at the top of the file and derive sums, means, shares and ratios from it. An `assert` beside a derived value keeps a title true when the data changes.

## Colors and theme

| Token | Role | Light | Dark |
| --- | --- | --- | --- |
| `ACCENT` | The subject | `#0F4C81` | `#84B5F2` |
| `ALERT` | A problem, risk or regression | `#C2410C` | `#EE946E` |
| `TEAL` | Confirmed, or a second subject | `#0A7E66` | `#87CDAA` |
| `INK`, `SUB` | Primary and secondary text | `#111827`, `#475569` | `#F0EFEA`, `#A8A69E` |
| `SLATE2`, `GRAPHITE` | Background data; thin lines, dots and a third series | `#94A3B8`, `#64748B` | `#8E8C84`, `#BDBAB0` |
| `SLATE` | A faint part inside a `stack` | `#CBD5E1` | `#57554F` |
| `LINE`, `RULE`, `PANEL`, `BG` | Hairlines, stronger rules, tinted container, canvas | `#E2E8F0`, `#CBD5E1`, `#F4F6F8`, `#FFFFFF` | `#2E2D29`, `#57554F`, `#1D1D1A`, `#141413` |

The three colors stay apart under color vision deficiency. Call `K.set_theme('dark')` before the first page is drawn to switch; tokens imported earlier follow it. Do not write hex values in a deck.

- `mix(color, a)` gives a solid tint over the canvas. Use it instead of opacity, so that the PDF has no transparency groups.
- `legible(color, on=BG)` returns the color when it reads as text on that surface, and `SUB` otherwise. `deepen(color, on)` keeps the hue for words on a tint of their own color and moves it toward `INK` only as far as reading needs. `ink_on(fill)` returns the text color that reads best on a fill. `SLATE2` is for shapes, not for text.

## Layouts

Each layout draws the whole frame and sets `s.stage`, the free box for a figure: `x, y, w, h`, `x2`, `y2`, and `cols()` and `rows()` to divide it. `*s.stage` passes it to a chart.

```python
S(sec, title, cond=(), status=None, foot='', size=26)
S.cover(sec, title, subtitle='', kpis=(), points=(), foot='', status=None, *, research=None, purpose=None, findings=None)
S.index(sec, title, items, cond=(), lead='', status=None, foot='')
S.split(sec, title, takeaways, cond=(), ratio=.62, side='right', metric=None, status=None, foot='')
S.booktabs(sec, title, cols, rows, cond=(), status=None, foot='', takeaways=None, ratio=.64, rh=None, **options)
S.compare(sec, title, left_head, right_head, groups, cond=(), status=None, foot='', colors=(SLATE2, ACCENT))
S.message(sec, title, points, foot='', status=None, cond=())
```

| Argument | Shape |
| --- | --- |
| `sec`, `status` | Keys of `K.CONF['sections']` and `K.CONF['status']` |
| `cond` | The scope line: a phrase, or a list of phrases that are set side by side |
| `research`, `purpose` | Context on the brief cover: a text of one or two lines, or `(label, text)` to replace the label. The labels are Korean when the title is. Without both, `subtitle` takes their place |
| `findings` | 2 to 4 of `(lead, detail)` or `(lead, detail, tag)`. The tag stands at the right edge: a text or `(text, color)`, such as `f'p. {ref("accuracy")}'` or `('83%', ACCENT)` |
| `kpis` | The other form of the cover, without `research`, `purpose` and `findings`: 3 or 4 of `(label, value, note)` or `(label, value, note, color)`; `value` is a text or `(number, unit)` |
| `points` of `S.cover` | The findings under `kpis`: 2 or 3 of `(finding, detail)` or `(finding, detail, page reference)` |
| `items` of `S.index` | 3 to 6 of `(name, summary, where)` or `(name, summary, where, tag)`. `where` is a page reference such as `f'p. {ref("accuracy", "examples")}'`, the tag a text or `(text, color)` in a pill |
| `lead` of `S.index` | One line on how the parts belong together, when their names do not show it |
| `takeaways` | 2 or 3 of `(lead, text)`, in equal bands over the height of the figure; the text takes up to four lines, and a `\n` in it sets the line break |
| `metric` | `(value, label)` or `(value, label, color)`, one large number above the takeaways. It is seen first, so it proves the title: for "in every run", the lead in the lowest run and not the mean |
| `side`, `ratio` | Where the takeaways stand, and the share of the width for the figure |
| `groups` | 2 to 4 of `(theme, gloss, [(left, right), ...])`; `''` for no gloss |
| `points` of `S.message` | 1 to 4 of `(statement, [details])` or `(statement, [details], tag)`, with at most 3 details; the tag is a text or `(text, color)`, such as "Decided" or "Open", and replaces the number |

`s.weight` is set by the layout. On an `S(...)` page set it yourself when it is not `standard`: see [weights](pacing.md#weights).

## Charts

A chart takes its outer box, labels included. The line, dot, bar and column charts return a `Plot` with `box`, `px(value)` and `py(value)`, which give slide coordinates for a `callout` or another mark. On the axis that holds names, pass the position counted from 0: `py(2)` is the third row of `bars` or `dot_plot`, `px(2)` the third group of `grouped_bars`. Options after `*` are keyword arguments.

```python
s.bars(x, y, w, h, rows, hi=None, *, ticks=None, fmt='{:g}', x_label='', thick=26, ref=None, label_w=None, size=16)
s.dot_plot(x, y, w, h, rows, lo, hi, *, ticks=None, fmt='{:g}', x_label='', stem=None, values=True, r=6.5, ref=None, label_w=None, size=16)
s.lollipop(x, y, w, h, rows, hi, **options)
s.grouped_bars(x, y, w, h, groups, series, y_range, *, y_ticks=None, fmt='{:g}', y_label='', values=True, thick=40, size=15)
s.line_chart(x, y, w, h, series, x_ticks, y_range, *, y_ticks=None, fmt='{:g}', x_fmt='{:g}', x_label='', y_label='', xlog=False, ylog=False, marks=(), size=15)
s.small_multiples(x, y, w, h, cols, rows, titles, gap=32)
s.stack(x, y, w, h, parts, total=None, least=34, fmt='{:g}', size=17)
s.hbar(x, y, w, h, frac, color, rx=2)
s.kpi_strip(x, y, w, kpis, h=170)
s.caption(x, y, name, key='', size=15)
s.key(x, y, items, size=14.5, gap=24, a='start')
```

| Call | Data |
| --- | --- |
| `bars`, `lollipop` | `rows`: `(label, value, color)`; a second line of the label is gray; in `bars` a value of `None` is not measured, and 0 has no bar |
| `dot_plot` | `rows`: `(label, [(value, color), ...])`. Two marks are joined as a dumbbell. A list as the value holds repeats: pale dots and a tick at the mean |
| `grouped_bars` | `groups`: `(label, [value per series])`, a value as `(value, low, high)` for whiskers or `None`; `series`: `(name, color)`, named in a row above; `y_range`: `(0, high)` |
| `line_chart` | `series`: dicts with `name` and `pts`, and as needed `color`, `label`, `band` (a `(low, high)` per point, in the color of its series), `dash` and `dots=False`. The first series is the subject. `x_ticks`: values or `(value, label)`. `marks`: `(x, text)` for an event or a chosen setting |
| `small_multiples` | Returns the free box of each panel; draw the same chart with the same scale into each |
| `stack` | `parts`: `(value, color, name)`. A part too narrow for its number is labeled below the bar |
| `hbar` | One share from 0 to 1 on a pale track |
| `caption`, `key` | Heading of one chart with its reading key; legend from `(color, name)` pairs, for a chart of your own |

`ref=(value, text)` adds a named reference line, `ticks=()` leaves the axis out, `label_w` fixes the width of the label column, and `fmt` is a format string or a function.

## Tables

```python
s.booktabs_table(x, y, w, cols, rows, *, rh=40, size=15, focal=(), focal_col=None, lines=True, note='')
```

- `cols`: a head, `(head, align)` or `(head, align, width)`; a second line of the head is gray. Widths come from the content, and columns of numbers go to the right edge on their own. Give the numbers of a column equal decimals.
- `rows`: a list of cells, or a plain string for a group heading.
- A cell is a text, a number, `(text, style)` with the keys of `t`, or a function `(s, x, cy, width)` that draws a mark centered on `cy`. Give a column that functions draw a width.
- `focal`: row numbers counted without group headings. `focal_col`: one column. `note`: a line under the table.

`S.booktabs` passes `focal`, `focal_col`, `size`, `lines` and `note` on.

## Diagrams

```python
s.zone(x, y, w, h, title, tone='neutral', dashed=False, note='', lane=0)
s.node(x, y, w, h, title, sub='', tone='white', size=16, mono=False)
s.route(pts, color=GRAPHITE, sw=1.6, size=8, r=6, dash=None, label='', at=None)
s.arrow(x1, y1, x2, y2, color=GRAPHITE, sw=1.6, size=8, dash=None, label='')
s.callout(x, y, tx, ty, text, size=15, a='start', color=INK, dot=True)
s.panel(x, y, w, h, title, sub='', tone='neutral', badge='', dashed=False)
s.token_strip(x, y, w, h, segments, size=13.5, gap=4, caption='')
s.bracket(x1, x2, y, label='', color=GRAPHITE, up=False, h=8, size=13.5)
s.pill(x, y, text, color=ACCENT, solid=False, size=13.5, a='start')
```

- `zone` draws a lane or a trust boundary and returns the free box inside. `tone` is `neutral`, `accent` or `alert`; `dashed=True` is a boundary that requests cross; `lane=176` puts the title into a column at the left, for lanes stacked on top of each other.
- `node` returns its box, whose `left`, `right`, `top` and `bottom` are the points where connectors start and end. `tone` is `white`, `accent` for the subject, `solid` for the one focal part, `alert`, or `absent` for a part that was removed.
- `route` takes two or more points and bends at right angles. The label stands on a plate beside the longest segment, or beside segment number `at`.
- `callout` draws a note with a thin leader to `(tx, ty)`. The first line is bold. `dot=False` stops the leader short of a point that has its own marker.

The last four draw an [overview figure](composition.md#overview-figure):

- `panel` is one part of the figure: a thin frame under a bar in its color, with a bold title. It returns the free box under the title. `tone` is `neutral`, `accent`, `alert` or `teal`. `badge` is a letter, a number or a short text such as "Step 1". `sub` is one gray line, beside the title on a panel wider than half the page and under it on a narrower one. `dashed=True` is an outline without a tint, for a part that is missing or planned.
- `token_strip` is a sequence in one row: a prompt, a cache, the stages of a pipeline, a split of the data. `segments` holds `(label, weight, tone)` or `(label, weight, tone, second line)`, and the widths follow the weights. `tone` is `neutral`, `accent`, `alert`, `teal`, `solid` for the one focal segment, `dashed` for an empty or removed one, or a theme color as a full fill. A segment too narrow for words takes the label `''` and a bracket. The caption stands above `y`. The call returns the box of each segment, from which a `bracket`, a `route` or a `callout` can start.
- `bracket` names the stretch from `x1` to `x2` below it, or above it with `up=True`. A `\n` in the label gives two lines. It returns a box whose `bottom` or `top` is the next starting point.
- `pill` is a rounded chip for a status, a verdict or a change. As in `t`, `y` is the baseline of its text and `a` the side on which `x` lies.

```python
inner = s.panel(*s.stage, 'Model routers', 'one call per ticket', tone='accent', badge='A')
parts = s.token_strip(inner.x, inner.y + 36, inner.w, 50, [
    ('4 teams', 340, 'neutral', 'descriptions'), ('32 labeled examples', 1040, 'neutral', '8 per team'), ('Ticket', 220, 'accent', '217')])
s.bracket(parts[0].x, parts[-1].x2, parts[0].y - 5, 'same prompt for both models', up=True)
model = s.node(parts[1].x, parts[1].y2 + 70, parts[1].w, 54, 'Small model', tone='solid')
s.route([parts[1].bottom, model.top], label='1,600 input tokens')
s.pill(model.x2 + 20, model.y + 32, '+29 points')
```

Draw zones and panels first, then strips and nodes, then routes.

## Text and shapes

| Call | Use |
| --- | --- |
| `t(x, y, txt, size=16, w=400, fill=INK, a='start', ...)` | One line; `w` is the font weight, `a` is `start`, `middle` or `end`. `note=True` allows sizes from 12.5 for axis notes, `halo=True` puts a plate behind the text |
| `para(x, y, width, txt, size=16, w=400, fill=SUB, ...)` | Wrapped text; `even=True` balances the lines |
| `tc(x, y, w_, h, txt, size=16, w=400, fill=INK, ...)` | Text centered in a box, with `\n` for a line break |
| `rich(x, y, segs, size=16, a='start', box=None)` | Mixed styles on one line |
| `rect`, `line`, `path`, `circ`, `poly` | Primitives. Mark a rectangle that is data with `role='mark'`, so that it does not count as a text box |
| `sq(x, y, k, fill=ACCENT, size=14, gap=4, cols=99, rx=2)` | Counted squares; `fill=None` is dashed |
| `axis(x, w, lo, hi, y0, y1, ticks, unit='')`, `brace(x1, x2, y, color, up=True)` | A vertical grid for a chart of your own; a bracket without a name |

`col(start, span)` gives `(x, width)` on the 12 columns, and `tw(s, size, w)` measures a string. Content text is at least 14 px and a mono font has no Hangul. For a mark the kit lacks, write a small function in `slides.py` with these calls.

The code is in `slidebase.py` (theme, measuring, shapes, diagrams), `slidecharts.py` (charts, tables) and `slidekit.py` (page frame, layouts). A deck imports `slidekit` only.

## Failures

Each line names the page, the check, and the text or value it found. `PROBLEM`, `LAYOUT`, `LOAD ERROR`, `RASTER` and `MISSING` lines all fail the build.

| Check | Repair |
| --- | --- |
| `point` | Settle the [argument](argument.md#point): the first title is its answer, and every body page has one place in it |
| `dense`, `prose` | Change the figure, split the page or move detail to the appendix; see [weights](pacing.md#weights) |
| `rhythm` | Reorder, or put words beside the evidence; see [sequence](pacing.md#sequence) |
| `weight` | Set `s.weight` to a name from [weights](pacing.md#weights) |
| `empty`, `hole` | Enlarge the figure or set its reading beside it; see [balance](pacing.md#balance) |
| `crowded`, `boxes`, `hues` | Take parts away; see [boxes, rules and color](composition.md#boxes-rules-and-color) |
| `cover`, `index`, `takeaways`, `groups`, `bullets` | The layout takes another number of parts, or other parts together: cut, merge, or choose another [layout](#layouts) |
| `wide`, `cond-wide`, `lines`, `tall`, `box`, `offslide`, `outside`, `offpage` | Shorten the text or widen its block. A long exact name gets two lines or a wider column, never an alias |
| `small`, `glyph` | Raise the size, or replace a character that the font lacks |
| `ending`, `ratio` | Rewrite the text; see [wording](wording.md#korean) and [numbers](composition.md#numbers) |
| `range`, `fraction` | Check the data: a value outside its scale, columns that do not start at zero, a partial square |
| `overlaps`, `covered`, `strokes`, `hidden` | Labels that collide, a shape or line over a label, or a label plate over a mark or outline: move the label, or reroute the line |
| `contrast` | Use `INK`, `SUB`, `legible(color)` or `ink_on(fill)` |
| `LOAD ERROR`, `RASTER`, `MISSING in PDF` | A font or file did not load, part of a page became an image, or a label cannot be searched |
| `NOTE` | Does not fail the build. Look at that page and decide. A `room` note is about the whole deck: most pages are nearly full, see [weights](pacing.md#weights) |

## Older decks

A deck written for the dark version of this kit gets the light theme and the checks above, so expect failures: text on gray fills, sentence boxes, a first page full of panels. Redraw those pages with a layout instead of moving coordinates.

`SAGE` and `CORAL` are other names of `TEAL` and `ALERT`, and `S(...)`, `S.message`, `hbar`, `stack`, `key`, `brace` and `axis` keep their arguments. `S.cover` with `kpis` draws what it drew before the brief cover was added.

`panel` now needs a title and draws one part of an overview figure. In place of an old one, use `zone` for a container, `node` for a component, and nothing around a statement. Five calls are gone:

| Gone | Use |
| --- | --- |
| `table` | `S.booktabs` or `booktabs_table` |
| `dots` | `dot_plot` with a list as the value |
| `two` | A label of two lines, or two calls of `t` |
| `hatch` | `node` with `tone='absent'`, or a dashed `rect` |
| `icon` | The name of the component |
