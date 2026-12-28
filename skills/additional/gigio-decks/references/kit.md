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

It first prints one line per page with its weight, character count and a bar, then writes into the deck folder: the PDF, `report.html`, `figures/NN.svg`, `page_previews/NN.png`, `contact_NN.png` with up to eight pages on a sheet, and `audit/text.txt`. Outputs of an earlier build are removed at the start, so images never outlive the deck that drew them; if `slides.py` itself fails, the earlier PDF stays and the build says so. Exit 0 is a clean build, 1 a deck problem or layout issue, 2 missing fonts, Chromium or `slides.py`. It also reports the share of each page left as open background; a page far above the others may have a figure that is too small.

## The deck file

`slides.py` defines `TITLE`, `PDF` (the file name), optionally `LANG`, fills `K.CONF`, and registers one function per page. Page order is definition order.

```python
import slidekit as K
from slidekit import L, RR, SAGE, SUB, S, page, ref

TITLE, PDF, LANG = 'Example', 'example.pdf', 'en'
K.CONF['sections'] = {'result': 'Result'}
K.CONF['status'] = {'estimate': ('estimate', SUB)}   # SUB draws a hollow dot

@page
def result():
    s = S('result', 'The claim, with its number', cond=[('Sample', '40 tickets')],
          status='estimate', foot='The condition that changes the reading.')
    s.weight = 'light'   # default 'standard'; see pacing.md
    s.hbar(L, 200, 600, 48, 0.85, SAGE)
    return s
```

Coordinates are a 1280 × 720 canvas. `L` and `RR` are the content edges, `CW` the width between them. The title baseline is at 82 and the conditions at 114, so figures start near 150 and end above 660. Text is at least 15.4 units and defaults to 16; an empty string draws nothing.

## Drawing calls

All are methods of the page object `s`.

| Group | Calls |
| --- | --- |
| Shapes | `rect(x, y, w, h, fill, stroke, sw, rx, dash)`, `line(x1, y1, x2, y2, stroke, sw, dash)`, `path(d, fill, stroke, sw, dash)`, `circ(cx, cy, r, fill, stroke, sw, dash)`, `poly(points, fill)`, `panel(x, y, w, h)` |
| Text | `t(x, y, text, size, w, fill, a)` one line; `rich(x, y, segments)` mixed styles; `tc(x, y, w, h, text)` centered in a box; `para(x, y, width, text)` wrapped; `two(x, y, label, qualifier)` |
| Connectors | `arrow(x1, y1, x2, y2)`, `route(points)` with rounded corners, `brace(x1, x2, y, color)` |
| Data | `hbar(x, y, w, h, frac, color)`, `stack(x, y, w, h, [(value, color)], total)`, `axis(x, w, lo, hi, y0, y1, ticks)`, `dots(x, w, lo, hi, runs, y, color)`, `sq(x, y, count, fill, size, gap, cols)` with `fill=None` for dashed, `table(y, [(x, heading, align)], rows, rh)` |
| Extras | `key(x, y, [(color, label)])`, `hatch(x, y, w, h, color)`, `icon(name, x, y, size, color)` with `check cross lock doc chip disk chat eye find loop net user warn fork flag clock key target` |

`mix(color, share)` gives a solid tint over the background. Use it instead of opacity so that the PDF has no transparency groups. `tw(text, size, weight)` measures a string. For a mark the kit lacks, write a small function in `slides.py` with these calls, as `ticket` does in the example.

## Failures

| Output | Meaning |
| --- | --- |
| `PROBLEM … dense` or `prose` | Too many characters or long lines for the page's [weight](pacing.md); change the figure, split the page or move detail to the appendix |
| `PROBLEM … rhythm` | Heavy pages too close or too many, or too long without a light page |
| `PROBLEM … weight` | `s.weight` is not one of the four values |
| `PROBLEM … wide`, `cond-wide`, `offslide`, `lines` | Text does not fit its box, line or canvas |
| `PROBLEM … small` | Text under the minimum size |
| `PROBLEM … glyph` | A character the font lacks; replace it or draw it |
| `PROBLEM … fraction` | A partial counted square; use a bar or dots |
| `LAYOUT … overlaps`, `covered` | Labels collide, or a shape is drawn over a label |
| `LAYOUT … strokes` | A line or connector crosses a label; reroute it or mask it with a filled rectangle |
| `LAYOUT … box`, `outside` | Rendered text leaves its box or the page |
| `MISSING in PDF` | A label is not searchable text in the PDF |
