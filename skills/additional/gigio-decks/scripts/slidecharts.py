"""Charts and tables of the slide kit: editorial defaults, direct labels, no box around a plot.

Gridlines are faint and run only along the value axis. Bars start at zero. A name sits on its line or row instead of in a
legend. A chart takes the outer box (x, y, w, h), labels included, and returns its plot area and scales for callouts.
"""
import math
from collections.abc import Callable
from typing import NamedTuple

from slidebase import (
    ACCENT, BG, CONF, GRAPHITE, INK, LINE, MIN, RULE, SLATE2, SUB, Box, Canvas, ink_on, legible, mix, n, problems, tw, wrap,
)

TICK = 13.5               # axis tick labels


class Plot(NamedTuple):
    """The plot area and its scales. px(value) and py(value) give slide coordinates, for callouts and extra marks."""
    box: Box
    px: Callable
    py: Callable


def show(fmt, v):
    return fmt(v) if callable(fmt) else fmt.format(v)


def nice(lo, hi, count=5):
    """Round tick values from lo to hi, about `count` of them."""
    raw = (hi - lo) / count
    mag = 10 ** math.floor(math.log10(raw))
    step = next(k * mag for k in (1, 2, 2.5, 5, 10) if k * mag >= raw * .999)
    return [round(i * step, 10) for i in range(math.ceil(lo / step - 1e-9), math.floor(hi / step + 1e-9) + 1)]


def spread(wanted, sizes, lo, hi, gap=3):
    """Centres as near to `wanted` as possible whose extents do not overlap, kept between lo and hi."""
    order, pos = sorted(range(len(wanted)), key=wanted.__getitem__), list(wanted)
    for _ in range(200):
        moved = False
        for a, b in zip(order, order[1:]):
            need = (sizes[a] + sizes[b]) / 2 + gap - (pos[b] - pos[a])
            if need > .05:
                pos[a] -= need / 2
                pos[b] += need / 2
                moved = True
        pos = [min(max(p, lo + z / 2), hi - z / 2) for p, z in zip(pos, sizes)]
        if not moved:
            break
    return pos


class Charts(Canvas):

    # ---- shared parts ----------------------------------------------------------------------------------
    def caption(s, x, y, name, key='', size=15):
        """Heading of one chart on a page: a bold name, then how to read its marks in gray, on one line."""
        s.rich(x, y, [(name, dict(w=700))] + ([('   ' + key, dict(fill=SUB, size=14.5))] if key else []), size)

    def key(s, x, y, items, size=14.5, gap=24, a='start'):
        """Inline legend: a small swatch and a name for each (color, name). Returns the x after the last one."""
        if a == 'end':
            x -= sum(18 + tw(lab, size) + gap for _, lab in items) - gap
        for color, lab in items:
            s.rect(x, y - 10.5, 11, 11, color, None, 1, 1.5, role='mark')
            s.t(x + 18, y, lab, size, 400, SUB)
            x += 18 + tw(lab, size) + gap
        return x

    def _rows(s, x, y, w, h, labels, lo, hi, ticks, fmt, size, label_w, x_label, left, right, ref):
        """Label column, value axis, reference line and row centres shared by dot_plot and bars.

        left and right are kept free inside the plot for value labels, and the top for the name of the reference line.
        """
        if ref:
            y, h = y + 22, h - 22
        names = [str(v).split('\n') for v in labels]
        lw = label_w or max(tw(ln, size if i == 0 else 14, 600 if i == 0 else 400) for name in names for i, ln in enumerate(name)) + 22
        ticks = nice(lo, hi) if ticks is None else list(ticks)
        foot = (28 if ticks else 4) + (22 if x_label else 0)
        plot = Box(x + lw + left, y, w - lw - left - right, h - foot)
        px = lambda v: plot.x + plot.w * (v - lo) / (hi - lo)
        for v in ticks:
            s.line(px(v), plot.y, px(v), plot.y2, LINE, 1, grid=True)
            s.t(px(v), plot.y2 + 20, show(fmt, v), TICK, 400, SUB, 'middle', note=True)
        if lo == 0:
            s.line(px(0), plot.y, px(0), plot.y2, GRAPHITE, 1.3, grid=True)
        if ref:
            value, text = ref
            s.line(px(value), plot.y - 5, px(value), plot.y2, GRAPHITE, 1.3, '5 4', grid=True)
            s.t(px(value), plot.y - 11, text, 14, 500, SUB, 'middle')
        if x_label:
            s.t(plot.x + plot.w / 2, plot.y2 + 42, x_label, 14, 400, SUB, 'middle')
        pitch = plot.h / len(names)
        centres = [plot.y + pitch * (i + .5) for i in range(len(names))]
        for cy, name in zip(centres, names):
            top, spoken = cy + size * .35 - (len(name) - 1) * 9.5, len(s.says)
            for i, ln in enumerate(name):
                s.t(x, top + i * 19.5, ln, size if i == 0 else 14, 600 if i == 0 else 400, INK if i == 0 else SUB, maxw=lw - 8)
            s.says[spoken:] = [' '.join(name)]
        return plot, px, centres, pitch

    # ---- position on a scale ---------------------------------------------------------------------------
    def dot_plot(s, x, y, w, h, rows, lo, hi, *, ticks=None, fmt='{:g}', x_label='', stem=None, values=True, r=6.5, ref=None, label_w=None, size=16):
        """Cleveland dots: one row per item on a shared scale, which need not start at zero.

        rows: (label, marks); a second line of the label is gray. marks: [(value, color), ...]. Two marks in a row are joined as a
        dumbbell. A value that is a list holds repeats: each repeat is a pale dot, the mean a strong tick with its number.
        stem=0 joins each mark to 0 (a lollipop). ref=(value, text) adds a named reference line.
        """
        mean = lambda v: sum(v) / len(v) if isinstance(v, (list, tuple)) else v
        wide = max(tw(show(fmt, mean(v)), 15.5, 700) for _, marks in rows for v, _ in marks) + r + 10 if values else r
        paired = values and any(len(marks) > 1 for _, marks in rows)
        plot, px, centres, pitch = s._rows(x, y, w, h, [row[0] for row in rows], lo, hi, ticks, fmt, size, label_w, x_label, wide if paired else 0, wide, ref)
        for cy, (label, marks) in zip(centres, rows):
            marks = sorted(marks, key=lambda m: mean(m[0]))
            flat = [u for v, _ in marks for u in (v if isinstance(v, (list, tuple)) else [v])]
            if min(flat) < lo or max(flat) > hi:
                problems.append((s.num, 'range', f'{str(label)!r} has a value outside the scale from {lo:g} to {hi:g}'))
            s.line(plot.x, cy, plot.x2, cy, SLATE2, 1, '1 4', grid=True)
            if stem is not None:
                s.line(px(stem), cy, px(mean(marks[-1][0])), cy, marks[-1][1], 2.4)
            elif len(marks) > 1:
                s.line(px(mean(marks[0][0])), cy, px(mean(marks[-1][0])), cy, SLATE2, 2.4)
            for v, color in marks:
                if isinstance(v, (list, tuple)):
                    for u in v:
                        s.circ(px(u), cy, r - 1, mix(color, .55), BG, 1.2)
                    s.line(px(mean(v)), cy - r - 5, px(mean(v)), cy + r + 5, color, 3.4)
                else:
                    s.circ(px(v), cy, r, color, BG, 1.6)
            if values:
                ends = [(marks[-1], max(flat), 1)] + ([(marks[0], min(flat), -1)] if len(marks) > 1 else [])
                for (v, color), edge, side in ends:
                    s.t(px(edge) + side * (r + 7), cy + 5.5, show(fmt, mean(v)), 15.5, 700, legible(color), 'start' if side > 0 else 'end', halo=True)
                for v, color in marks[1:-1]:
                    s.t(px(mean(v)), cy - r - 7, show(fmt, mean(v)), 14, 600, legible(color), 'middle', halo=True)
        return Plot(plot, px, lambda i: centres[i])

    def lollipop(s, x, y, w, h, rows, hi, **options):
        """Dots on stems from zero, for ranking many items. rows: (label, value, color)."""
        return s.dot_plot(x, y, w, h, [(label, [(value, color)]) for label, value, color in rows], 0, hi, stem=0, **options)

    # ---- length from zero ------------------------------------------------------------------------------
    def bars(s, x, y, w, h, rows, hi=None, *, ticks=None, fmt='{:g}', x_label='', thick=26, ref=None, label_w=None, size=16):
        """Horizontal bars from zero, the value at the end of each. rows: (label, value, color).

        value None is "not measured" (CONF['absent'] holds the words), drawn as a dashed stub. A measured zero has no bar, only
        its value. ticks=() leaves the axis out when every value is printed.
        """
        hi = hi or max(v for _, v, _ in rows if v is not None)
        right = max(tw(show(fmt, v), 15.5, 700) for _, v, _ in rows if v is not None) + 12
        plot, px, centres, pitch = s._rows(x, y, w, h, [row[0] for row in rows], 0, hi, ticks, fmt, size, label_w, x_label, 0, right, ref)
        thick = min(thick, pitch * .72)
        for cy, (label, v, color) in zip(centres, rows):
            if v is None:
                s.rect(plot.x + 1, cy - thick / 2, 24, thick, 'none', SLATE2, 1.2, 2, '4 3', role='mark')
                s.t(plot.x + 35, cy + 5, CONF.get('absent', 'not measured'), 14, 400, SUB, halo=True)
                continue
            if not 0 <= v <= hi * 1.0001:
                problems.append((s.num, 'range', f'{str(label)!r}: {v:g} is outside the scale from 0 to {hi:g}'))
            if v:
                s.rect(plot.x, cy - thick / 2, max(px(v) - plot.x, 2), thick, color, None, 1, 2, role='mark')
            s.t(px(v) + 9, cy + 5.5, show(fmt, v), 15.5, 700, legible(color), halo=True)
        return Plot(plot, px, lambda i: centres[i])

    def grouped_bars(s, x, y, w, h, groups, series, y_range, *, y_ticks=None, fmt='{:g}', y_label='', values=True, thick=40, size=15):
        """Columns side by side per group, from zero, with the series named in one row above.

        groups: (label, [value, ...]) with one value per series; (value, low, high) adds an error bar, None is not measured.
        series: (name, color). y_range: (0, high).
        """
        lo, hi = y_range
        if lo != 0:
            problems.append((s.num, 'range', 'columns start at zero; use dot_plot or line_chart for a scale that does not'))
        ticks = nice(lo, hi, 4) if y_ticks is None else list(y_ticks)
        left = max((tw(show(fmt, v), TICK) for v in ticks), default=0) + 12
        lines = max(len(str(label).split('\n')) for label, _ in groups)
        plot = Box(x + left, y + 38, w - left, h - 38 - 10 - lines * 20)
        py = lambda v: plot.y2 - plot.h * (v - lo) / (hi - lo)
        if y_label:
            s.t(x, y + 14, y_label, 14, 400, SUB)
        if len(series) > 1:
            s.key(x + w if y_label else x, y + 14, [(color, name) for name, color in series], a='end' if y_label else 'start')
        for v in ticks:
            s.line(plot.x, py(v), plot.x2, py(v), LINE, 1, grid=True)
            s.t(plot.x - 10, py(v) + 4.5, show(fmt, v), TICK, 400, SUB, 'end', note=True)
        slot = plot.w / len(groups)
        each = min(thick, (slot * .78 - 2 * (len(series) - 1)) / len(series))
        for g, (label, cells) in enumerate(groups):
            bx = plot.x + slot * (g + .5) - (each * len(series) + 2 * (len(series) - 1)) / 2
            for cell, (_, color) in zip(cells, series):
                v, low, high = cell if isinstance(cell, (tuple, list)) else (cell, None, None)
                if v is None:
                    word = CONF.get('absent', 'not measured')
                    s.rect(bx + 1, plot.y2 - 22, each - 2, 21, 'none', SLATE2, 1.2, 2, '4 3', role='mark')
                    s.t(bx + each / 2, plot.y2 - 30, word if tw(word, 14) <= each + 6 else 'n/a', 14, 400, SUB, 'middle', halo=True)
                else:
                    if not lo <= v <= hi * 1.0001:
                        problems.append((s.num, 'range', f'{str(label)!r}: {v:g} is outside the scale from {lo:g} to {hi:g}'))
                    if v or not values:
                        s.rect(bx, py(v), each, max(plot.y2 - py(v), 1.5), color, None, 1, 2, role='mark')
                    top = py(v)
                    if low is not None:
                        cx, top = bx + each / 2, py(high)
                        for a, b, tone in ((top, py(v), INK), (py(low), py(v), ink_on(color))):
                            if abs(a - b) > .5:
                                s.path(f'M{n(cx - 5)} {n(a)} L{n(cx + 5)} {n(a)} M{n(cx)} {n(a)} L{n(cx)} {n(b)}', 'none', tone, 1.3, cap='butt')
                    if values:
                        s.t(bx + each / 2, top - 8, show(fmt, v), 14.5 if each >= 30 else 14, 700, legible(color), 'middle')
                bx += each + 2
            spoken = len(s.says)
            for i, ln in enumerate(str(label).split('\n')):
                s.t(plot.x + slot * (g + .5), plot.y2 + 22 + i * 19, ln, size if i == 0 else 14, 600 if i == 0 else 400, INK if i == 0 else SUB, 'middle', maxw=slot - 6)
            s.says[spoken:] = [' '.join(str(label).split())]
        s.line(plot.x, plot.y2, plot.x2, plot.y2, GRAPHITE, 1.3)
        return Plot(plot, lambda g: plot.x + slot * (g + .5), py)

    def hbar(s, x, y, w, h, frac, color, rx=2):
        """One share on a pale track that ends at 1. Zero is a tick, so that a measured 0 never looks missing."""
        if not 0 <= frac <= 1:
            problems.append((s.num, 'range', frac, 'hbar takes a share from 0 to 1'))
        s.rect(x, y, w, h, LINE, None, 1, rx, role='mark')
        if frac > 0:
            s.rect(x, y, max(w * frac, 2), h, color, None, 1, min(rx, w * frac / 2), role='mark')
        else:
            s.rect(x, y, 3, h, color, role='mark')

    def stack(s, x, y, w, h, parts, total=None, least=34, fmt='{:g}', size=17):
        """Parts of a whole as one bar. parts: (value, color) or (value, color, name). Returns the box of each part.

        A name stands above its part and the number inside it. A part too narrow for its number gets both below the bar,
        on a thin leader, so nothing is squeezed or dropped.
        """
        parts = [(*p, '')[:3] for p in parts]
        whole = sum(v for v, *_ in parts)
        total = total or whole
        if whole > total * 1.001:
            problems.append((s.num, 'range', whole, f'stack parts add up to more than the total {total}'))
        boxes, narrow, cx, edge = [], [], x, x
        for v, color, name in parts:
            pw, text = w * v / total, show(fmt, v)
            boxes.append(Box(cx, y, max(pw - 2, 0), h))
            if v:
                s.rect(cx, y, max(pw - 2, 1), h, color, None, 1, 2, role='mark')
                fits = pw >= max(least, tw(text, size, 700) + 12) and h >= size * 1.3
                if fits:
                    s.tc(cx, y, pw - 2, h, text, size, 700, ink_on(color), pad=2)
                start = min(cx, x + w - tw(name, 15, 600))
                if name and (fits or pw >= tw(name, 15, 600)) and start >= edge:
                    s.t(start, y - 11, name, 15, 600, legible(color))
                    edge = start + tw(name, 15, 600) + 12
                    name = ''
                if not fits or name:
                    narrow.append((cx + pw / 2 - 1, f'{name} {text}'.strip() if not fits else name, color))
            cx += pw
        if narrow:
            widths = [tw(text, 14.5, 600) for _, text, _ in narrow]
            for (at, text, color), px in zip(narrow, spread([v[0] for v in narrow], widths, x, x + w, 14)):
                s.path(f'M{n(at)} {n(y + h + 3)} L{n(at)} {n(y + h + 9)} L{n(px)} {n(y + h + 15)}', 'none', GRAPHITE, 1)
                s.t(px, y + h + 31, text, 14.5, 600, legible(color), 'middle')
        return boxes

    # ---- change over a continuous axis -----------------------------------------------------------------
    def line_chart(s, x, y, w, h, series, x_ticks, y_range, *, y_ticks=None, fmt='{:g}', x_fmt='{:g}', x_label='', y_label='', xlog=False, ylog=False, marks=(), size=15):
        """Trend or scaling curves, each name at the end of its line, moved apart with a leader when two would collide.

        series: dicts with name and pts [(x, y), ...], and as needed color, label (replaces the name; a second line is gray),
        band [(low, high), ...] per point, dash, and dots=False for a reference line.
        x_ticks: values or (value, label). y_range: (low, high). marks: (x, text) for an event or a chosen setting.
        """
        lo, hi = y_range
        tx, ty = (math.log if xlog else float), (math.log if ylog else float)
        ticks = (nice(lo, hi) if not ylog else [lo, hi]) if y_ticks is None else list(y_ticks)
        x_ticks = [v if isinstance(v, (tuple, list)) else (v, show(x_fmt, v)) for v in x_ticks]
        labels = [str(v.get('label', v['name'])).split('\n') for v in series]
        left = max(tw(show(fmt, v), TICK) for v in ticks) + 12
        right = max(tw(ln, size if i == 0 else 14, 700 if i == 0 else 400) for lab in labels for i, ln in enumerate(lab)) + 26
        top = (24 if y_label else 0) + (28 if marks else 8)
        plot = Box(x + left, y + top, w - left - right, h - top - 28 - (22 if x_label else 0))
        every = [tx(v) for v, _ in x_ticks] + [tx(p[0]) for v in series for p in v['pts']]
        x0, x1 = min(every), max(every)
        px = lambda v: plot.x + 10 + (plot.w - 20) * (tx(v) - x0) / (x1 - x0)
        py = lambda v: plot.y2 - plot.h * (ty(v) - ty(lo)) / (ty(hi) - ty(lo))
        if y_label:
            s.t(x, y + 12, y_label, 14, 400, SUB)
        for v in ticks:
            if v != lo:
                s.line(plot.x, py(v), plot.x2, py(v), LINE, 1, grid=True)
            s.t(plot.x - 10, py(v) + 4.5, show(fmt, v), TICK, 400, SUB, 'end', note=True)
        s.line(plot.x, plot.y2, plot.x2, plot.y2, GRAPHITE, 1.3, grid=True)
        for v, lab in x_ticks:
            s.line(px(v), plot.y2, px(v), plot.y2 + 5, GRAPHITE, 1.1)
            s.t(px(v), plot.y2 + 21, lab, TICK, 400, SUB, 'middle', note=True)
        if x_label:
            s.t(plot.x + plot.w / 2, plot.y2 + 43, x_label, 14, 400, SUB, 'middle')
        ink = lambda v: v.get('color', ACCENT if v is series[0] else GRAPHITE)
        edges = []
        for v in reversed(series):      # the first series is the subject and goes on top
            if min(p[1] for p in v['pts']) < lo or max(p[1] for p in v['pts']) > hi:
                problems.append((s.num, 'range', f'{v["name"]!r} leaves the scale from {lo:g} to {hi:g}'))
            if v.get('band'):
                low, high = ([(px(p[0]), py(b[i])) for p, b in zip(v['pts'], v['band'])] for i in (0, 1))
                s.poly(high + low[::-1], mix(ink(v), .13))
                edges += [(low, mix(ink(v), .5)), (high, mix(ink(v), .5))]
        for line, color in edges:       # drawn after every fill, so that two ranges that overlap keep their limits
            s.path('M' + ' L'.join(f'{n(a)} {n(b)}' for a, b in line), 'none', color, 1)
        for v, text in marks:
            end = px(v) > plot.x + plot.w * .6
            s.line(px(v), plot.y - 24, px(v), plot.y2, GRAPHITE, 1.2, '5 4', grid=True)
            s.t(px(v) + (-9 if end else 9), plot.y - 13, text, 14, 600, SUB, 'end' if end else 'start')
        for v in reversed(series):
            color = ink(v)
            s.path('M' + ' L'.join(f'{n(px(a))} {n(py(b))}' for a, b in v['pts']), 'none', color, 2.8 if v is series[0] else 2, v.get('dash'), role='data')
            if v.get('dots', True):
                for a, b in v['pts']:
                    s.circ(px(a), py(b), 4.6 if v is series[0] else 4, color, BG, 1.6)
        ends = [py(v['pts'][-1][1]) for v in series]
        heights = [size * 1.15 + 18 * (len(lab) - 1) for lab in labels]
        for v, lab, at, cy, tall in zip(series, labels, ends, spread(ends, heights, plot.y - 14, plot.y2 + 10, 9), heights):
            color, last = ink(v), px(v['pts'][-1][0])
            if abs(cy - at) > 4:
                s.path(f'M{n(last + 7)} {n(at)} L{n(plot.x2 + 2)} {n(at)} L{n(plot.x2 + 11)} {n(cy)}', 'none', SLATE2, 1)
            spoken = len(s.says)
            for i, ln in enumerate(lab):
                s.t(plot.x2 + 15, cy - tall / 2 + size * .95 + i * 18, ln, size if i == 0 else 14, (700 if v is series[0] else 600) if i == 0 else 400, legible(color) if i == 0 else SUB)
            s.says[spoken:] = [' '.join(lab)]
        return Plot(plot, px, py)

    # ---- repeated panels -------------------------------------------------------------------------------
    def small_multiples(s, x, y, w, h, cols, rows, titles, gap=32):
        """Panels of one size, each under a dark hairline and its title. Returns the free box of each panel, row by row.

        titles: one per panel; a second line is gray. Use the same scale in every panel, so that only the data changes.
        """
        boxes = [cell for line in Box(x, y, w, h).rows(rows, gap) for cell in line.cols(cols, gap)]
        out = []
        for cell, title in zip(boxes, titles):
            head, *under = str(title).split('\n')
            s.line(cell.x, cell.y, cell.x2, cell.y, INK, 1.5)
            s.t(cell.x, cell.y + 23, head, 15.5, 700, INK, maxw=cell.w)
            for i, ln in enumerate(under):
                s.t(cell.x, cell.y + 43 + i * 18, ln, 14, 400, SUB, maxw=cell.w)
            used = 38 + 19 * len(under)
            out.append(Box(cell.x, cell.y + used, cell.w, cell.h - used))
        return out

    # ---- tables ----------------------------------------------------------------------------------------
    def booktabs_table(s, x, y, w, cols, rows, *, rh=40, size=15, focal=(), focal_col=None, lines=True, note=''):
        """Table with heavy top and bottom rules, one thin rule under the heads and no vertical lines. Returns its box.

        cols: a head, (head, align) with align 'start', 'end' or 'middle', or (head, align, width) for a column that
        functions draw. A second line of the head is gray. Columns of numbers go to the right edge on their own, and widths
        come from the content.
        rows: a list of cells, or a plain string for a group heading. A cell is text, a number, (text, style) with the keys
        of t(), or a function (s, x, cy, width) that draws a mark centred on cy, such as a small bar.
        focal: row numbers, counted without group headings, shown on a pale tint in bold. focal_col: the same for one column.
        """
        focal = {focal} if isinstance(focal, int) else set(focal)
        body = [row for row in rows if not isinstance(row, str)]
        plain = lambda c: '' if callable(c) else str(c[0] if isinstance(c, (tuple, list)) else c)
        number = lambda t: bool(t) and not t.strip('0123456789.,%+-−±~×x$ ') or t in ('', '–', '—')
        heads, aligns, kept = [], [], []
        for i, head in enumerate(cols):
            head, align, least = (*(head if isinstance(head, (tuple, list)) else (head,)), None, 0)[:3]
            cells = [row[i] for row in body]
            kept.append(least or 0)
            heads.append(str(head).split('\n'))
            aligns.append(align or ('end' if i and all(number(plain(c)) for c in cells) and any(plain(c) for c in cells) else 'start'))
        bold = lambda r, i: 700 if r in focal or i == focal_col else 400
        natural = [max([kept[i]] + [tw(ln, 14, 600) for ln in heads[i]] + [tw(plain(row[i]), size, bold(r, i)) for r, row in enumerate(body)]) for i in range(len(cols))]
        pad = 10 if focal or focal_col is not None else 0
        gap = (w - 2 * pad - sum(natural)) / max(len(cols) - 1, 1)
        if gap < 14:
            problems.append((s.num, 'wide', round(14 - gap, 1), 'the table needs more width: drop a column, shorten the heads or split it'))
        spare, gap = max(gap - 84, 0) * (len(cols) - 1), min(gap, 84)      # a wide table keeps its numbers together at the right
        xs, cx = [], x + pad
        for i, width in enumerate(natural):
            width += spare if i == 0 else 0
            xs.append((cx, width))
            cx += width + gap
        deep = max(map(len, heads))
        top, mid = y, y + 16 + deep * 18
        cy, r, rules, tall = mid, 0, [], mid + sum(34 if isinstance(row, str) else rh for row in rows)
        if focal_col is not None:
            fx, fw = xs[focal_col]
            s.rect(fx - 12, top, fw + 24, tall - top, mix(ACCENT, .07), role='mark')
        for row in rows:
            if isinstance(row, str):        # a group heading: a stronger rule above it, none between it and its rows
                if rules:
                    rules[-1] = (cy, RULE)
                s.t(x + pad, cy + 25, row, 14, 700, ACCENT)
                cy += 34
                continue
            if r in focal:
                s.rect(x, cy, w, rh, mix(ACCENT, .07), role='mark')
            for i, (cell, (bx, width)) in enumerate(zip(row, xs)):
                if callable(cell):
                    cell(s, bx, cy + rh / 2, width)
                    continue
                text, style = cell if isinstance(cell, (tuple, list)) else (cell, {})
                at = {'start': bx, 'end': bx + width, 'middle': bx + width / 2}[aligns[i]]
                s.t(at, cy + rh / 2 + size * .36, text, **{'size': size, 'w': bold(r, i) if i or r in focal else 500, 'fill': INK, 'a': aligns[i], **style})
            cy += rh
            r += 1
            rules.append((cy, LINE))
        if lines:
            for ry, color in rules[:-1]:
                s.line(x, ry, x + w, ry, color, 1, grid=True)
        for i, (head, (bx, width)) in enumerate(zip(heads, xs)):
            at = {'start': bx, 'end': bx + width, 'middle': bx + width / 2}[aligns[i]]
            for j, ln in enumerate(head):
                s.t(at, mid - 11 - (len(head) - 1 - j) * 18, ln, 14, 600 if j == 0 else 400, INK if j == 0 and i == focal_col else SUB, aligns[i])
        s.line(x, top, x + w, top, INK, 1.75)
        s.line(x, mid, x + w, mid, INK, 1)
        s.line(x, cy, x + w, cy, INK, 1.75)
        if note:
            spoken = len(s.says)
            for i, ln in enumerate(wrap(note, 14, w)):
                s.t(x, cy + 24 + i * 20, ln, 14, 400, SUB)
                s.laid.add(ln)
            s.says[spoken:] = [note]
        return Box(x, top, w, cy - top)

    # ---- low-level marks -------------------------------------------------------------------------------
    def sq(s, x, y, k, fill=ACCENT, size=14, gap=4, cols=99, rx=2):
        """Draw k counted things as squares. fill=None is the dashed "absent or not measured" state.

        Use only where the reader follows single things. Averages, shares and costs are bars or dots.
        """
        if k != int(k):
            problems.append((s.num, 'fraction', k, 'a counted square cannot be partial; use bars or dots'))
        for i in range(int(k)):
            cx, cy = x + i % cols * (size + gap), y + i // cols * (size + gap)
            if fill is None:
                s.rect(cx + .6, cy + .6, size - 1.2, size - 1.2, 'none', SLATE2, 1, rx, '2.5 2.5', role='mark')
            else:
                s.rect(cx, cy, size, size, fill, None, 1, rx, role='mark')
        return x + min(int(k), cols) * (size + gap)

    def axis(s, x, w, lo, hi, y0, y1, ticks, unit=''):
        """Vertical grid lines with labels under y1, for a chart of your own."""
        for v in ticks:
            px = x + w * (v - lo) / (hi - lo)
            s.line(px, y0, px, y1, LINE, 1, grid=True)
            s.t(px, y1 + 22, f'{v}{unit}', max(TICK, MIN), 400, SUB, 'middle', note=True)
