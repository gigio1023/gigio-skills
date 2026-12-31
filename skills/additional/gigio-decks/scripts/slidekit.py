"""Vector slide kit: every mark is an SVG primitive in 1280x720 slide space.

Text widths are measured with the embedded fonts, so a label that does not fit its box
fails the build instead of clipping on screen. Tabular figures stay off: Pretendard stores
them at private-use code points, which breaks search and copy of numbers in the PDF.
"""
import functools
import html
import math
import os
import re
from pathlib import Path

from PIL import ImageFont

W, H = 1280, 720
L, RR = 64, 1216          # left / right content edges
CW = RR - L
MIN = 15.4                # 11.55 pt at 0.75 pt per px

BG, PANEL, LINE = '#0D1016', '#141922', '#232B38'
INK, SUB = '#E8EDF4', '#8B96A8'
SLATE, SLATE2 = '#3B4558', '#55627A'   # neutral structure
CORAL, SAGE = '#D9785A', '#4FA387'     # problem / subject or confirmed

FONTS = Path(os.environ.get('DECK_FONTS') or Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache') / 'gigio-decks' / 'fonts')
FACES = {400: 'Pretendard-Regular.ttf', 500: 'Pretendard-Medium.ttf', 600: 'Pretendard-SemiBold.ttf', 700: 'Pretendard-Bold.ttf'}
MONO = {400: 'DejaVuSansMono.ttf', 700: 'DejaVuSansMono-Bold.ttf'}
CONF = {'sections': {}, 'status': {}}      # filled by the deck: section labels and status tags
PAGES, NOW = [], [0]
problems = []
notes = []        # printed by the build for the author to judge; they do not fail it


def mix(c, a, base=BG):
    """Solid blend of c over base: keeps the PDF free of transparency groups."""
    f = lambda h: [int(h[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(a * x + (1 - a) * y):02X}' for x, y in zip(f(c), f(base)))


@functools.lru_cache(None)
def _face(w, mono):
    table = MONO if mono else FACES
    w = min(table, key=lambda k: abs(k - w))
    return ImageFont.truetype(str(FONTS / table[w]), 1000)


@functools.lru_cache(None)
def _glyph(ch, w, mono):
    # 64 px is enough to tell a real glyph from .notdef and keeps the build fast.
    table = MONO if mono else FACES
    m = ImageFont.truetype(str(FONTS / table[min(table, key=lambda k: abs(k - w))]), 64).getmask(ch)
    return m.size, bytes(m)


def _missing(ch, w, mono):
    return ch != ' ' and _glyph(ch, w, mono) == _glyph('\uffff', w, mono)


def tw(s, size, w=400, mono=False, ls=0.0):
    return _face(w, mono).getlength(s) * size / 1000 + ls * size * len(s)


def wrap(s, size, width, w=400, mono=False, ls=0.0):
    lines = []
    for para in s.split('\n'):
        cur = ''
        for word in para.split(' '):
            trial = word if not cur else cur + ' ' + word
            if tw(trial, size, w, mono, ls) <= width or not cur:
                cur = trial
            else:
                lines.append(cur); cur = word
        lines.append(cur)
    return lines


def esc(s):
    return html.escape(s, quote=True)


def n(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.')


def page(fn):
    """Register a slide function. Order of definition is page order."""
    PAGES.append(fn)
    return fn


def ref(*names):
    """Page numbers of slide functions, so a reference survives reordering. Two names give a range, more give a list."""
    k = [f'{[p.__name__ for p in PAGES].index(x) + 1:02d}' for x in names]
    return '~'.join(k) if len(k) == 2 else ', '.join(k)


class S:
    """One slide: section tag, assertion title, one line of conditions, one figure, one foot line."""

    def __init__(s, sec, title, cond=(), status=None, foot='', size=27, bare=False):
        s.num, s.sec, s.title, s.cond, s.status, s.foot = NOW[0], sec, title, cond, status, foot
        s.o, s.txt, s.lines = [], [], []  # lines: like txt, with the segments of one rich() line joined
        s.weight = 'standard'  # or 'light', 'heavy', 'reference' (appendix); message() sets 'message'; build.py limits words by it
        if not bare:
            s._chrome(size)

    # ---- primitives -------------------------------------------------------
    def add(s, x):
        s.o.append(x)

    def rect(s, x, y, w, h, fill='none', stroke=None, sw=1.0, rx=0, dash=None):
        st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        r = f' rx="{n(rx)}"' if rx else ''
        s.add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{r} fill="{fill}"{st}{da}/>')

    def line(s, x1, y1, x2, y2, stroke=LINE, sw=1.0, dash=None, cap='butt'):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" stroke-width="{n(sw)}" stroke-linecap="{cap}"{da}/>')

    def path(s, d, fill='none', stroke=None, sw=1.0, dash=None, cap='round'):
        st = f' stroke="{stroke}" stroke-width="{n(sw)}" stroke-linejoin="round" stroke-linecap="{cap}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<path d="{d}" fill="{fill}"{st}{da}/>')

    def circ(s, cx, cy, r, fill='none', stroke=None, sw=1.0, dash=None):
        st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{fill}"{st}{da}/>')

    def poly(s, pts, fill='none', stroke=None, sw=1.0):
        s.path('M' + ' L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ' Z', fill, stroke, sw)

    # ---- text -------------------------------------------------------------
    def t(s, x, y, txt, size=16, w=400, fill=INK, a='start', mono=False, box=None, ls=0.0, maxw=None):
        """One line, baseline at y. box=(x,y,w,h) declares the container for the layout check."""
        if not txt:
            return 0.0
        s.txt.append(txt)
        s.lines.append(txt)
        width = tw(txt, size, w, mono, ls)
        lim = maxw or (box[2] if box else None)
        if size < MIN:
            problems.append((s.num, 'small', size, txt))
        if lim and width > lim + 0.5:
            problems.append((s.num, 'wide', round(width - lim, 1), txt))
        for ch in txt:
            if _missing(ch, w, mono):
                problems.append((s.num, 'glyph', repr(ch), txt))
        x0 = {'start': x, 'middle': x - width / 2, 'end': x - width}[a]
        if x0 < 8 or x0 + width > W - 8:
            problems.append((s.num, 'offslide', round(x0), round(x0 + width), txt))
        b = f' data-b="{",".join(n(v) for v in box)}"' if box else ''
        fam = 'DejaVu Sans Mono' if mono else 'Pretendard'
        l = f' letter-spacing="{n(ls * size)}"' if ls else ''
        s.add(f'<text x="{n(x)}" y="{n(y)}" font-family="{fam}" font-size="{n(size)}" font-weight="{w}" fill="{fill}" text-anchor="{a}"{l}{b}>{esc(txt)}</text>')
        return width

    def rich(s, x, y, segs, size=16, a='start', box=None):
        """segs: (text, dict(w=, fill=, mono=, size=)); laid out left to right on one baseline."""
        parts, widths = [], []
        for seg in segs:
            txt, st = (seg, {}) if isinstance(seg, str) else seg
            z = st.get('size', size)
            widths.append(tw(txt, z, st.get('w', 400), st.get('mono', False)))
            parts.append((txt, st, z))
        total, first = sum(widths), len(s.lines)
        if box and total > box[2] + 0.5:
            problems.append((s.num, 'wide', round(total - box[2], 1), ''.join(p[0] for p in parts)))
        cx = {'start': x, 'middle': x - total / 2, 'end': x - total}[a]
        for (txt, st, z), wd in zip(parts, widths):
            if txt.strip():
                # Chromium trims edge spaces of a text node; shift by the leading space width.
                lead = tw(' ', z, st.get('w', 400), st.get('mono', False)) * (len(txt) - len(txt.lstrip(' ')))
                s.t(cx + lead, y + st.get('dy', 0), txt.strip(' '), z, st.get('w', 400), st.get('fill', INK), 'start', st.get('mono', False), box)
            cx += wd
        s.lines[first:] = [''.join(p[0] for p in parts)]
        return total

    def tc(s, x, y, w_, h, txt, size=16, w=400, fill=INK, mono=False, pad=6, a='middle', dy=0):
        """Centred in a box; multi-line via \\n. Fails the build when it does not fit."""
        lines = txt.split('\n')
        lh = size * 1.28
        top = y + h / 2 - lh * (len(lines) - 1) / 2 + size * 0.355 + dy
        px = x + w_ / 2 if a == 'middle' else x + pad
        for i, ln in enumerate(lines):
            s.t(px, top + i * lh, ln, size, w, fill, a, mono, box=(x + pad, y, w_ - 2 * pad, h))

    def para(s, x, y, width, txt, size=16, w=400, fill=SUB, lh=1.42, a='start', maxlines=None):
        """Wrapped text; first baseline at y. Returns the baseline after the last line."""
        lines = wrap(txt, size, width, w)
        if maxlines and len(lines) > maxlines:
            problems.append((s.num, 'lines', len(lines), txt))
        for i, ln in enumerate(lines):
            s.t(x, y + i * size * lh, ln, size, w, fill, a, box=None, maxw=width)
        return y + len(lines) * size * lh

    # ---- composite marks --------------------------------------------------
    def head(s, x, y, ang, color, size=9):
        a = math.radians(ang)
        pts = [(x, y)]
        for d in (150, -150):
            r = a + math.radians(d)
            pts.append((x + size * 1.15 * math.cos(r), y + size * 1.15 * math.sin(r)))
        s.poly(pts, color)

    def arrow(s, x1, y1, x2, y2, color=INK, sw=2.0, size=9, dash=None):
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        bx, by = x2 - size * .8 * math.cos(math.radians(ang)), y2 - size * .8 * math.sin(math.radians(ang))
        s.line(x1, y1, bx, by, color, sw, dash)
        s.head(x2, y2, ang, color, size)

    def route(s, pts, color=INK, sw=2.0, size=9, r=8, dash=None):
        """Orthogonal connector with rounded corners and an arrow head."""
        x0, y0 = pts[-2]
        x1, y1 = pts[-1]
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        end = (x1 - size * .8 * math.cos(math.radians(ang)), y1 - size * .8 * math.sin(math.radians(ang)))
        p = pts[:-1] + [end]
        d = f'M{n(p[0][0])} {n(p[0][1])}'
        for i in range(1, len(p) - 1):
            (ax, ay), (bx, by), (cx, cy) = p[i - 1], p[i], p[i + 1]
            la, lc = math.hypot(bx - ax, by - ay) or 1, math.hypot(cx - bx, cy - by) or 1
            k = min(r, la / 2, lc / 2)
            d += f' L{n(bx - (bx - ax) / la * k)} {n(by - (by - ay) / la * k)} Q{n(bx)} {n(by)} {n(bx + (cx - bx) / lc * k)} {n(by + (cy - by) / lc * k)}'
        d += f' L{n(p[-1][0])} {n(p[-1][1])}'
        s.path(d, 'none', color, sw, dash, 'butt')
        s.head(x1, y1, ang, color, size)

    def hatch(s, x, y, w, h, color, gap=6, sw=1.1):
        """45-degree strokes clipped analytically to the rect (no pattern fills, no rasters)."""
        d = []
        k = -h + gap / 2
        while k < w:
            x1, y1, x2, y2 = x + k, y + h, x + k + h, y
            if x1 < x:
                y1 -= x - x1; x1 = x
            if x2 > x + w:
                y2 += x2 - (x + w); x2 = x + w
            if x2 - x1 > .4:
                d.append(f'M{n(x1)} {n(y1)} L{n(x2)} {n(y2)}')
            k += gap
        s.path(' '.join(d), 'none', color, sw, None, 'butt')

    def brace(s, x1, x2, y, color, up=True, sw=1.4, h=6):
        d = -h if up else h
        s.path(f'M{n(x1)} {n(y)} L{n(x1)} {n(y + d)} L{n(x2)} {n(y + d)} L{n(x2)} {n(y)}', 'none', color, sw)

    def panel(s, x, y, w, h, fill=PANEL, stroke=LINE, rx=10, sw=1.2):
        s.rect(x, y, w, h, fill, stroke, sw, rx)

    def hbar(s, x, y, w, h, frac, color, rx=2):
        """Bar on a track that ends at 1; zero is drawn as a tick so that a measured 0 never looks missing."""
        if not 0 <= frac <= 1:
            problems.append((s.num, 'range', frac, 'hbar takes a share from 0 to 1'))
        s.rect(x, y, w, h, LINE, None, 1, rx)
        if frac > 0:
            s.rect(x, y, max(w * frac, 2), h, color, None, 1, min(rx, w * frac / 2))
        else:
            s.rect(x, y, 3, h, color)

    def key(s, x, y, items, size=15.5, gap=26):
        """Inline legend: small swatch plus label."""
        for col, lab in items:
            s.rect(x, y - 11, 12, 12, col, None, 1, 2)
            s.t(x + 19, y, lab, size, 400, SUB)
            x += 19 + tw(lab, size) + gap
        return x

    # ---- icons (24-unit box) ---------------------------------------------
    def icon(s, name, x, y, z=24, color=INK, sw=1.8, fill='none'):
        u = z / 24
        P = lambda d, fl='none', st=color, w=sw: s.path(_tx(d, x, y, u), fl, st, w)
        if name == 'check':
            P('M5 12.5 L10 17.5 L19.5 6.5')
        elif name == 'cross':
            P('M6 6 L18 18 M18 6 L6 18')
        elif name == 'lock':
            P('M7 11 L7 8 C7 5 9 3 12 3 C15 3 17 5 17 8 L17 11'); s.rect(x + 5 * u, y + 11 * u, 14 * u, 10 * u, fill if fill != 'none' else 'none', color, sw, 2 * u)
        elif name == 'doc':
            P('M5 2.5 L14.5 2.5 L19 7 L19 21.5 L5 21.5 Z M14.5 2.5 L14.5 7 L19 7 M8 11 L16 11 M8 14.5 L16 14.5 M8 18 L13 18', fill)
        elif name == 'chip':
            s.rect(x + 6 * u, y + 6 * u, 12 * u, 12 * u, fill, color, sw, 1.6 * u)
            P('M9 3 L9 6 M12 3 L12 6 M15 3 L15 6 M9 18 L9 21 M12 18 L12 21 M15 18 L15 21 M3 9 L6 9 M3 12 L6 12 M3 15 L6 15 M18 9 L21 9 M18 12 L21 12 M18 15 L21 15')
        elif name == 'disk':
            P('M4 6 C4 3.8 20 3.8 20 6 C20 8.2 4 8.2 4 6 Z M4 6 L4 18 C4 20.2 20 20.2 20 18 L20 6 M4 12 C4 14.2 20 14.2 20 12', fill)
        elif name == 'chat':
            P('M3.5 5 L20.5 5 L20.5 16.5 L11 16.5 L6.5 20.5 L6.5 16.5 L3.5 16.5 Z', fill)
        elif name == 'eye':
            P('M2.5 12 C6 6 18 6 21.5 12 C18 18 6 18 2.5 12 Z', fill); s.circ(x + 12 * u, y + 12 * u, 3 * u, 'none', color, sw)
        elif name == 'find':
            s.circ(x + 10.5 * u, y + 10.5 * u, 6.5 * u, fill, color, sw); P('M15.4 15.4 L21 21')
        elif name == 'loop':
            P('M19.5 12 A7.5 7.5 0 1 1 16.5 6'); s.head(x + 17.6 * u, y + 6.9 * u, 38, color, 6 * u)
        elif name == 'net':
            P('M5 6 L12 5 M5 6 L12 12 M5 6 L12 19 M5 12 L12 5 M5 12 L12 12 M5 12 L12 19 M5 18 L12 5 M5 18 L12 12 M5 18 L12 19 M12 5 L19 9 M12 12 L19 9 M12 19 L19 9 M12 5 L19 15 M12 12 L19 15 M12 19 L19 15', 'none', mix(color, .55), sw * .6)
            for cx, cy in ((5, 6), (5, 12), (5, 18), (12, 5), (12, 12), (12, 19), (19, 9), (19, 15)):
                s.circ(x + cx * u, y + cy * u, 2 * u, color)
        elif name == 'user':
            s.circ(x + 12 * u, y + 8 * u, 4 * u, fill, color, sw); P('M4.5 20.5 C5 15 19 15 19.5 20.5', fill)
        elif name == 'warn':
            P('M12 3 L22 20.5 L2 20.5 Z', fill); P('M12 9.5 L12 14.5'); s.circ(x + 12 * u, y + 17.4 * u, 1.1 * u, color)
        elif name == 'fork':
            P('M12 21 L12 14 C12 10 6 11 6 6 L6 4 M12 14 C12 10 18 11 18 6 L18 4')
        elif name == 'flag':
            P('M6 21.5 L6 3.5 L18.5 7.5 L6 12', fill)
        elif name == 'clock':
            s.circ(x + 12 * u, y + 12 * u, 8.5 * u, fill, color, sw); P('M12 7 L12 12 L15.5 14')
        elif name == 'key':
            s.circ(x + 7.5 * u, y + 12 * u, 4.2 * u, 'none', color, sw); P('M11.7 12 L21 12 M17.5 12 L17.5 15.5 M20.5 12 L20.5 14.5')
        elif name == 'target':
            s.circ(x + 12 * u, y + 12 * u, 8.5 * u, 'none', color, sw); s.circ(x + 12 * u, y + 12 * u, 4.5 * u, 'none', color, sw); s.circ(x + 12 * u, y + 12 * u, 1.4 * u, color)
        else:
            raise KeyError(name)

    # ---- data marks -------------------------------------------------------
    def sq(s, x, y, k, fill=SAGE, size=14, gap=4, cols=99, rx=2.5):
        """Draw k counted things as squares. fill=None is the dashed "absent or not measured" state.

        Use only where the reader follows single things. Averages, shares and costs are bars or dots.
        """
        if k != int(k):
            problems.append((s.num, 'fraction', k, 'a counted square cannot be partial; use hbar or dots'))
        for i in range(int(k)):
            cx, cy = x + i % cols * (size + gap), y + i // cols * (size + gap)
            if fill is None:
                s.rect(cx + .6, cy + .6, size - 1.2, size - 1.2, 'none', SLATE2, 1, rx, '2.5 2.5')
            else:
                s.rect(cx, cy, size, size, fill, None, 1, rx)
        return x + min(int(k), cols) * (size + gap)

    def axis(s, x, w, lo, hi, y0, y1, ticks, unit=''):
        """Vertical grid lines with labels under y1. Share lo and hi with dots()."""
        for v in ticks:
            px = x + w * (v - lo) / (hi - lo)
            s.add(f'<line x1="{n(px)}" y1="{n(y0)}" x2="{n(px)}" y2="{n(y1)}" stroke="{LINE}" data-grid="1"/>')
            s.t(px, y1 + 24, f'{v}{unit}', MIN, 400, SUB, 'middle')

    def dots(s, x, w, lo, hi, runs, y, col, r=8):
        """One dot per repeat, a range line and a bold mark at the mean. Equal repeats stack upward."""
        px = lambda v: x + w * (v - lo) / (hi - lo)
        mean, seen = sum(runs) / len(runs), {}
        s.line(px(min(runs)), y, px(max(runs)), y, mix(col, .6), 3)
        for v in runs:
            seen[v] = seen.get(v, 0) + 1
            s.circ(px(v), y - (seen[v] - 1) * (2 * r + 1), r, col, BG, 1.4)
        s.line(px(mean), y - 17, px(mean), y + 17, INK, 3.2)
        return mean

    def stack(s, x, y, w, h, parts, total=None, least=34):
        """Parts of a whole as one bar. parts: (value, color). Labels each part at least `least` px wide that its number fits."""
        whole = sum(v for v, _ in parts)
        total = total or whole
        if whole > total * 1.001:
            problems.append((s.num, 'range', whole, f'stack parts add up to more than the total {total}'))
        for v, col in parts:
            if v:
                pw = w * v / total
                s.rect(x, y, max(pw - 3, 1), h, col, None, 1, 3)
                if pw >= max(least, tw(f'{v:g}', 17, 700) + 7):
                    s.tc(x, y, pw - 3, h, f'{v:g}', 17, 700, BG if col in (SAGE, CORAL) else INK, pad=2)
                x += pw

    def table(s, y, cols, rows, rh=53, head=True, size=16):
        """Open table with hairlines. cols: (x, heading, align). A cell is text, a number, (text, style dict) or a function (x, y)."""
        if head:
            for x, h, a in cols:
                if h:
                    s.t(x, y, h, 15.5, 400, SUB, a)
            y += 44
        for i, row in enumerate(rows):
            yy = y + i * rh
            for (x, _, a), c in zip(cols, row):
                if callable(c):
                    c(x, yy)
                elif c is not None:
                    txt, st = c if isinstance(c, (tuple, list)) else (c, {})
                    s.t(x, yy, str(txt), st.get('size', size), st.get('w', 400), st.get('fill', INK), a, st.get('mono', False))
            if i < len(rows) - 1:
                s.line(L, yy + rh * .38, RR, yy + rh * .38, LINE, 1)
        return y + len(rows) * rh

    def two(s, x, y, a, b, size=17, fill=INK, w=600, al='start'):
        """Label over a gray qualifier."""
        s.t(x, y, a, size, w, fill, al); s.t(x, y + 23, b, 15.4, 400, SUB, al)

    # ---- message page -----------------------------------------------------
    @classmethod
    def message(cls, sec, title, points, foot='', status=None):
        """A page with no figure: a large title and short nested bullets. points: [(line, [detail, ...]), ...].

        Lines do not wrap. One that is too wide fails the build, because it is a sentence to shorten.
        """
        s = cls(sec, title, status=status, foot=foot, bare=True)
        s.weight = 'message'
        s._tag()
        if s.status:
            lab, col = CONF['status'][s.status]
            s.t(RR, 42, lab, 15.5, 600, col if col != SUB else INK, 'end')
            s.circ(RR - tw(lab, 15.5, 600) - 13, 36.8, 4.6, *(('none', SUB, 1.6) if col == SUB else (col,)))
        heads = wrap(title, 38, CW - 60, 700)
        if len(heads) > 2:
            problems.append((s.num, 'lines', len(heads), title))
        elif len(heads) == 2 and '\n' not in title:      # even out the two lines, so no single word is left over
            width = CW - 60
            while width > CW / 3 and len(wrap(title, 38, width - 20, 700)) == 2:
                width -= 20
            heads = wrap(title, 38, width, 700)
        details = [d for _, under in points for d in under]
        if not 1 <= len(points) <= 4 or any(len(under) > 3 for _, under in points):
            problems.append((s.num, 'bullets', len(points), 'a message page takes 1 to 4 points with at most 3 details each'))
        if not details:
            problems.append((s.num, 'bullets', 0, 'no details under any point; nest the reason or the condition'))
        between = 34
        tall = len(heads) * 50 + 40 + len(points) * 38 + len(details) * 34 + (len(points) - 1) * between
        y = max(120, 75 + (590 - tall) / 2) + 34    # centred between the tag and the foot line
        for line in heads:
            s.t(L, y, line, 38, 700, INK, ls=-.012, maxw=CW)
            y += 50
        y += 40
        for line, under in points:
            s.circ(L + 7, y - 9, 5, SAGE)
            s.t(L + 32, y, line, 26, 600, INK, maxw=RR - L - 32)
            y += 38
            for detail in under:
                s.line(L + 34, y - 7, L + 46, y - 7, SUB, 2)
                s.t(L + 60, y, detail, 21, 400, mix(INK, .78), maxw=RR - L - 60)
                y += 34
            y += between
        if y - between - 34 > 655:
            problems.append((s.num, 'bullets', len(points) + len(details), 'the list runs into the foot line; drop a point or a detail'))
        s._foot()
        return s

    # ---- page furniture ---------------------------------------------------
    def _tag(s):
        s.t(L, 42, CONF['sections'][s.sec], 15.5, 500, SUB)

    def _foot(s):
        if s.foot:
            s.t(L, 688, s.foot, 15.4, 400, SUB, maxw=CW - 90)
        s.t(RR, 688, f'{s.num:02d} / {len(PAGES)}', 15.4, 400, SUB, 'end')

    def _chrome(s, size):
        s._tag()
        if s.status:
            lab, col = CONF['status'][s.status]
            s.t(RR, 42, lab, 15.5, 600, col if col != SUB else INK, 'end')
            s.circ(RR - tw(lab, 15.5, 600) - 13, 36.8, 4.6, *(('none', SUB, 1.6) if col == SUB else (col,)))
        s.t(L, 82, s.title, size, 700, INK, ls=-.012, maxw=CW)
        x = L
        for lab, val in s.cond:
            s.t(x, 114, lab, 15.5, 400, SUB)
            x += tw(lab, 15.5) + 9
            s.t(x, 114, val, 15.5, 500, INK)
            x += tw(val, 15.5, 500) + 34
        if x - 34 > RR:
            problems.append((s.num, 'cond-wide', round(x - 34 - RR), s.title))
        s._foot()

    def svg(s):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(s.title)}">'
                f'<rect width="{W}" height="{H}" fill="{BG}"/>' + ''.join(s.o) + '</svg>')


def _tx(d, x, y, u):
    """Scale and translate absolute path data built from M L C Q A Z tokens."""
    out, i, cmd = [], 0, None
    toks = re.findall(r'[MLCQAZ]|-?[\d.]+', d)
    while i < len(toks):
        if toks[i] in 'MLCQAZ':
            cmd = toks[i]; out.append(cmd); i += 1
            if cmd == 'Z':
                continue
        if cmd == 'A':
            rx, ry, rot, lf, sf, ex, ey = toks[i:i + 7]
            out.append(f'{n(float(rx) * u)} {n(float(ry) * u)} {rot} {lf} {sf} {n(x + float(ex) * u)} {n(y + float(ey) * u)}')
            i += 7
        else:
            out.append(f'{n(x + float(toks[i]) * u)} {n(y + float(toks[i + 1]) * u)}')
            i += 2
    return ' '.join(out)
