# Kit

## Contents

- [Setup](#setup)
- [Build](#build)
- [The deck file](#the-deck-file)
- [Drawing calls](#drawing-calls)
- [Failures](#failures)

## Setup

The scripts carry PEP 723 dependencies for `uv run --no-project`. Without `uv`, install the versions named at the top of `scripts/build.py` into a Python 3.10+ virtual environment and run the scripts with it.

Fonts are downloaded once, with pinned versions and SHA-256, to `~/.cache/gigio-decks/fonts`. Set `DECK_FONTS` to use another folder.

```bash
uv run --no-project scripts/fetch_fonts.py
```

Rendering needs the Chromium build that matches Playwright. Install it once; on a Linux host without the system libraries add `--with-deps`, which asks for administrator rights.

```bash
uv run --no-project --with playwright==1.66.1 playwright install chromium
```

## Build

```bash
uv run --no-project scripts/build.py <deck-folder>
```

It first prints one line per page with its weight, character count and a bar, and the argument with each page title under its reason, then writes into the deck folder: the PDF, `report.html`, `figures/NN.svg`, `page_previews/NN.png`, `contact_NN.png` with up to eight pages on a sheet, `audit/text.txt` and `audit/outline.txt`. Outputs of an earlier build are removed at the start, so images never outlive the deck that drew them; if `slides.py` itself fails, the earlier PDF stays and the build says so. Exit 0 is a clean build, 1 a deck problem or layout issue, 2 missing fonts, Chromium or `slides.py`. It also reports the share of each page left as open background; a page far above the others may have a figure that is too small.

## The deck file

`slides.py` defines `TITLE`, `PDF` (the file name), `POINT` (the [argument](argument.md#point)), optionally `LANG`, fills `K.CONF`, and registers one function per page. Page order is definition order. `ref('a')` prints a page number, `ref('a', 'b')` the range from a to b, and three or more names a list; for two separate pages call it twice.

```python
import slidekit as K
from slidekit import L, RR, SAGE, SUB, S, page, ref

TITLE, PDF, LANG = 'Example', 'example.pdf', 'en'
POINT = dict(asked='The question the reader has', answer='The answer, in one sentence',
             opening=['result'], because=[('Why it holds', ['evidence'])], so='What changes now', closing=[])
K.CONF['sections'] = {'result': 'Result'}
K.CONF['status'] = {'estimate': ('estimate', SUB)}   # SUB draws a hollow dot

@page
def result():
    s = S('result', POINT['answer'], cond=[('Sample', '40 tickets')],
          status='estimate', foot='The condition that changes the reading.')
    s.weight = 'light'   # default 'standard'; see pacing.md
    s.hbar(L, 200, 600, 48, 0.85, SAGE)
    return s
```

Coordinates are a 1280 × 720 canvas. `L` and `RR` are the content edges, `CW` the width between them. The title baseline is at 82 and the conditions at 114, so figures start near 150 and end above 660. Text is at least 15.4 units and defaults to 16; an empty string draws nothing.

## Drawing calls

A page without a figure is one call, which sets its own weight and layout:

```python
@page
def gist():
    return S.message('result', 'Key takeaways', [
        ('Short statement', ['Its reason or number', f'Where it is shown (page {ref("result")})']),
        ('Second statement', ['Its condition']),
    ])
```

All are methods of the page object `s`. Names below are the real parameter names; the ones after the required positions are optional.

| Group | Calls |
| --- | --- |
| Shapes | `rect(x, y, w, h, fill, stroke, sw, rx, dash)`, `line(x1, y1, x2, y2, stroke, sw, dash)`, `path(d, fill, stroke, sw, dash)`, `circ(cx, cy, r, fill, stroke, sw, dash)`, `poly(pts, fill, stroke, sw)`, `panel(x, y, w, h, fill, stroke, rx, sw)` |
| Text | `t(x, y, txt, size, w, fill, a, mono)` one line, `w` is the font weight and `a` is `start`, `middle` or `end`; `rich(x, y, segs, size, a, box)` mixed styles; `tc(x, y, w_, h, txt, size, w, fill)` centered in a box, the only call that breaks a line at `\n`; `para(x, y, width, txt, size, w, fill)` wrapped at spaces; `two(x, y, a, b, size, fill)` label over a gray qualifier |
| Connectors | `arrow(x1, y1, x2, y2, color, sw, size, dash)`, `route(pts, color, sw, size, r, dash)` with rounded corners, `brace(x1, x2, y, color)` |
| Data | `hbar(x, y, w, h, frac, color)` with `frac` from 0 to 1, `stack(x, y, w, h, parts, total)` with parts `[(value, color)]`, `axis(x, w, lo, hi, y0, y1, ticks, unit)`, `dots(x, w, lo, hi, runs, y, col, r)`, `sq(x, y, k, fill, size, gap, cols)` with `fill=None` for dashed, `table(y, cols, rows, rh)` with cols `[(x, heading, align)]` |
| Extras | `key(x, y, items)` with items `[(color, label)]`, `hatch(x, y, w, h, color)`, `icon(name, x, y, z, color)` where `z` is the size and the name is one of `check cross lock doc chip disk chat eye find loop net user warn fork flag clock key target` |

`mix(c, a)` gives a solid tint over the background. Use it instead of opacity so that the PDF has no transparency groups. `tw(s, size, w)` measures a string. Draw data in `SAGE`, `CORAL` or `SLATE2`; `SLATE` is too faint on its own against the background, so keep it for structure or a part inside a `stack`. `mono=True` has no Hangul. For a mark the kit lacks, write a small function in `slides.py` with these calls, as `ticket` does in the example.

## Failures

| Output | Meaning |
| --- | --- |
| `PROBLEM … dense` or `prose` | Too many characters or long lines for the page's [weight](pacing.md); change the figure, split the page or move detail to the appendix |
| `PROBLEM … point` | `POINT` is missing or incomplete, the first title is not its answer, or a page has no place in it; see [argument](argument.md#point) |
| `PROBLEM … rhythm` | Heavy or message pages in a row or too many, no message page in a deck of 8 or more, page 1 not a text-only message page, or a reference page before the body ends; see [sequence](pacing.md#sequence) |
| `NOTE … rhythm` | A long run of figure pages, or of pages without a light or message page. Does not fail the build; look and decide |
| `PROBLEM … bullets` | A message page with no or more than 4 points, more than 3 details under one, no details at all, or a list too long for the page |
| `PROBLEM … weight` | `s.weight` is not one of the five values |
| `PROBLEM … wide`, `cond-wide`, `offslide`, `lines` | Text does not fit its box, line or canvas |
| `PROBLEM … small` | Text under the minimum size |
| `PROBLEM … glyph` | A character the font lacks; replace it or draw it |
| `PROBLEM … titles` | More than half of the Korean body titles after the first are sentences; name the pages that carry no verdict, see [titles](wording.md#titles) |
| `PROBLEM … ending` | Korean text that ends as a sentence, or a bullet with a final period; see [wording](wording.md) |
| `PROBLEM … ratio` | A slashed pair such as `7/21`; write a percentage and state n once, see [numbers](composition.md#numbers) |
| `PROBLEM … fraction` | A partial counted square; use a bar or dots |
| `PROBLEM … range` | An `hbar` share outside 0 to 1, or `stack` parts above their total; check the data |
| `LAYOUT … overlaps`, `covered` | Labels collide, or a shape is drawn over a label |
| `LAYOUT … strokes` | A line or connector crosses a label; reroute it or mask it with a filled rectangle |
| `LAYOUT … box`, `outside`, `offpage` | Rendered text leaves its box or the page, or a shape runs off the page |
| `LOAD ERROR`, `RASTER` | A font or file did not load, or part of a page became an image |
| `MISSING in PDF` | A label is not searchable text in the PDF |
