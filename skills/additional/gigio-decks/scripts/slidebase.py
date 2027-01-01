"""Theme, text measuring and drawing primitives of the slide kit.

Every mark is an SVG primitive in 1280x720 slide space. Decks import `slidekit`, which re-exports this module.
Text is measured with the embedded fonts, so a label that does not fit fails the build instead of clipping on screen.

Tabular figures stay off: Pretendard stores them at private-use code points, which breaks search and copy of numbers
in the PDF. Placing digits one by one breaks it too ("1,111" reads back as "1,1 1 1"), so number columns are set
right-aligned with equal decimals.
"""
import functools
import html
import math
import os
from pathlib import Path
from typing import NamedTuple

from PIL import ImageFont

W, H = 1280, 720
L, RR = 56, 1224          # left and right content edges
CW = RR - L
GUTTER = 24               # between the 12 columns of the grid
BODY = 14.0               # smallest text that carries content
MIN = 12.5                # smallest furniture: section name, foot line, page number, axis ticks

THEMES = {
    # light paper: the default. Ink and neutrals are slate; ACCENT, ALERT and TEAL stay apart under color vision deficiency
    'editorial': dict(
        BG='#FFFFFF', PANEL='#F4F6F8', LINE='#E2E8F0', RULE='#CBD5E1', INK='#111827', SUB='#475569',
        SLATE='#CBD5E1', SLATE2='#94A3B8', GRAPHITE='#64748B', ACCENT='#0F4C81', ALERT='#C2410C', TEAL='#0A7E66'),
    # opt-in: the dark tokens of gigio-figures
    'dark': dict(
        BG='#141413', PANEL='#1D1D1A', LINE='#2E2D29', RULE='#57554F', INK='#F0EFEA', SUB='#A8A69E',
        SLATE='#57554F', SLATE2='#8E8C84', GRAPHITE='#BDBAB0', ACCENT='#84B5F2', ALERT='#EE946E', TEAL='#87CDAA'),
}
ACTIVE = ['editorial']


class Token(str):
    """A theme color by role. It formats as the active theme's hex, so `from slidekit import ACCENT` follows a later set_theme()."""

    def __new__(cls, role):
        self = super().__new__(cls, THEMES['editorial'][role])
        self.role = role
        return self

    def __str__(self):
        return THEMES[ACTIVE[0]][self.role]

    def __format__(self, spec):
        return format(str(self), spec)


BG, PANEL = Token('BG'), Token('PANEL')                      # canvas; tint for functional containers only
LINE, RULE = Token('LINE'), Token('RULE')                    # faint grid and hairlines; stronger separators
INK, SUB = Token('INK'), Token('SUB')                        # primary and secondary text
SLATE, SLATE2, GRAPHITE = Token('SLATE'), Token('SLATE2'), Token('GRAPHITE')   # neutral data, light to dark; GRAPHITE for thin lines and dots
ACCENT = Token('ACCENT')                                     # the subject of the deck
ALERT = Token('ALERT')                                       # a problem, risk or regression
TEAL = Token('TEAL')                                         # confirmed, or the second subject of a comparison
SAGE, CORAL = TEAL, ALERT                                    # names from earlier decks


def set_theme(name):
    """Choose 'editorial' (light, default) or 'dark' before the first page is drawn."""
    if name not in THEMES:
        raise ValueError(f'unknown theme {name!r}: use {" or ".join(THEMES)}')
    ACTIVE[0] = name


FONTS = Path(os.environ.get('DECK_FONTS') or Path(os.environ.get('XDG_CACHE_HOME') or Path.home() / '.cache') / 'gigio-decks' / 'fonts')
FACES = {400: 'Pretendard-Regular.ttf', 500: 'Pretendard-Medium.ttf', 600: 'Pretendard-SemiBold.ttf', 700: 'Pretendard-Bold.ttf'}
MONO = {400: 'DejaVuSansMono.ttf', 700: 'DejaVuSansMono-Bold.ttf'}
CONF = {'sections': {}, 'status': {}}      # filled by the deck: section names and status tags
PAGES, NOW = [], [0]
problems = []     # (page, kind, detail...): each one fails the build
notes = []        # printed for the author to judge; they do not fail it


# ---- color ---------------------------------------------------------------------------------------------
def rgb(c):
    """(r, g, b) from 0 to 255 of a hex color or theme token."""
    c = str(c)
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def mix(c, a, base=BG):
    """Solid blend of c over base: keeps the PDF free of transparency groups."""
    return '#' + ''.join(f'{round(a * x + (1 - a) * y):02X}' for x, y in zip(rgb(c), rgb(base)))


def contrast(a, b):
    """WCAG contrast ratio of two colors."""
    def luminance(c):
        v = [x / 255 for x in rgb(c)]
        v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def ink_on(fill):
    """The theme's text color that reads best on a fill."""
    return max((BG, INK), key=lambda c: contrast(c, fill))


def legible(c, on=BG, least=4.5):
    """c when it reads as text on the surface, otherwise the secondary ink. For labels that share the color of their mark."""
    return c if contrast(c, on) >= least else SUB


def deepen(c, on, least=4.5):
    """c, mixed with the ink only as far as it takes to read on the surface. For colored words on a tint of their own color,
    which legible() would turn gray."""
    return next((k for k in (mix(c, 1 - i / 10, INK) for i in range(10)) if contrast(k, on) >= least), INK)


# ---- text measuring ------------------------------------------------------------------------------------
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
    """Width of one line in slide units."""
    return _face(w, mono).getlength(s) * size / 1000 + ls * size * len(s)


def pill_width(text, size=13.5):
    """Width of pill(), for a caller that keeps room for it."""
    return tw(text, size, 600) + 1.5 * size


def wrap(s, size, width, w=400, mono=False, ls=0.0):
    """Lines of s broken at spaces; a line break in s is kept."""
    lines = []
    for para in str(s).split('\n'):
        cur = ''
        for word in para.split(' '):
            trial = word if not cur else cur + ' ' + word
            if tw(trial, size, w, mono, ls) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


JOINS = frozenset('and or but so with without for from to into of on in at by as than that which if when where because while against'.split())   # good first words of a line
BINDS = JOINS | frozenset('a an the its no 그 이 저 한 두 세 네 각 첫 더 안 못'.split())                     # bad last words: they belong to the next one


def balanced(s, size, width, w=400, ls=0.0):
    """As many lines as wrap() needs, evened out so that no single word is left over, and broken by sense where the lines
    stay close to even: best at the end of a sentence, then after a comma or before a joining word."""
    s = str(s)
    lines = wrap(s, size, width, w, False, ls)
    if len(lines) < 2 or '\n' in s:
        return lines
    words, even = s.split(' '), tw(s, size, w, False, ls) / len(lines)

    @functools.lru_cache(None)
    def best(start, left):
        """(cost, lines) of the words from `start` on in `left` lines."""
        found = (math.inf, ())
        for end in range(start + 1, len(words) - left + 2) if left > 1 else (len(words),):
            line = ' '.join(words[start:end])
            wide = tw(line, size, w, False, ls)
            if wide > width and end > start + 1:
                break
            rest, after = best(end, left - 1) if left > 1 else (0, ())
            cost = ((wide - even) / width) ** 2 + rest
            if left > 1:
                sense = 0 if line[-1] in '.?!' else .02 if line[-1] in ',:;' or words[end].lower() in JOINS else .06
                cost += sense + .05 * (words[end - 1].lower() in BINDS)
            found = min(found, (cost, (line, *after)), key=lambda v: v[0])
        return found

    return list(best(0, len(lines))[1]) or lines


def esc(s):
    return html.escape(s, quote=True)


def n(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.')


# ---- layout --------------------------------------------------------------------------------------------
class Box(NamedTuple):
    """A rectangle (x, y, w, h). left, right, top and bottom are the midpoints of its sides, where a connector starts or ends."""
    x: float
    y: float
    w: float
    h: float

    @property
    def x2(self):
        return self.x + self.w

    @property
    def y2(self):
        return self.y + self.h

    @property
    def left(self):
        return self.x, self.y + self.h / 2

    @property
    def right(self):
        return self.x + self.w, self.y + self.h / 2

    @property
    def top(self):
        return self.x + self.w / 2, self.y

    @property
    def bottom(self):
        return self.x + self.w / 2, self.y + self.h

    def cols(self, parts, gap=GUTTER):
        """Side-by-side boxes: a count for equal widths or a list of weights."""
        weights = [1] * parts if isinstance(parts, int) else list(parts)
        unit, x, out = (self.w - gap * (len(weights) - 1)) / sum(weights), self.x, []
        for k in weights:
            out.append(Box(x, self.y, unit * k, self.h))
            x += unit * k + gap
        return out

    def rows(self, parts, gap=GUTTER):
        """Stacked boxes: a count for equal heights or a list of weights."""
        flipped = Box(self.y, self.x, self.h, self.w).cols(parts, gap)
        return [Box(b.y, b.x, b.h, b.w) for b in flipped]


def col(start, span):
    """(x, width) of `span` columns from column `start` (0 to 11) of the 12-column grid."""
    unit = (CW - 11 * GUTTER) / 12
    return L + start * (unit + GUTTER), span * unit + (span - 1) * GUTTER


# ---- drawing -------------------------------------------------------------------------------------------
class Canvas:
    """SVG primitives and the text lists that build.py checks.

    txt holds every text element, lines every line as it is seen, says every statement before wrapping,
    and laid the lines that a page layout placed and already limited in length.
    """

    def __init__(s, number):
        s.num = number
        s.o, s.txt, s.lines, s.says, s.laid, s.fills = [], [], [], [], set(), []

    def add(s, x):
        s.o.append(x)

    def rect(s, x, y, w, h, fill='none', stroke=None, sw=1.0, rx=0, dash=None, role=None):
        """role='mark' tells the layout check that the rectangle is data, not a text box."""
        st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        r = f' rx="{n(rx)}"' if rx else ''
        ro = f' data-r="{role}"' if role else ''
        if fill != 'none':
            s.fills.append((x, y, w, h, fill))
        s.add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{r} fill="{fill}"{st}{da}{ro}/>')

    def line(s, x1, y1, x2, y2, stroke=LINE, sw=1.0, dash=None, cap='butt', grid=False):
        """grid=True marks a line that may pass behind a label, such as an axis line."""
        da = f' stroke-dasharray="{dash}"' if dash else ''
        g = ' data-grid="1"' if grid else ''
        s.add(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" stroke-width="{n(sw)}" stroke-linecap="{cap}"{da}{g}/>')

    def path(s, d, fill='none', stroke=None, sw=1.0, dash=None, cap='round', role=None):
        st = f' stroke="{stroke}" stroke-width="{n(sw)}" stroke-linejoin="round" stroke-linecap="{cap}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        ro = f' data-r="{role}"' if role else ''
        s.add(f'<path d="{d}" fill="{fill}"{st}{da}{ro}/>')

    def circ(s, cx, cy, r, fill='none', stroke=None, sw=1.0, dash=None):
        st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ''
        da = f' stroke-dasharray="{dash}"' if dash else ''
        s.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{fill}"{st}{da}/>')

    def poly(s, pts, fill='none', stroke=None, sw=1.0):
        s.path('M' + ' L'.join(f'{n(x)} {n(y)}' for x, y in pts) + ' Z', fill, stroke, sw)

    def on(s, x, y):
        """The fill under a point: the last rectangle drawn there, or the canvas."""
        for bx, by, bw, bh, fill in reversed(s.fills):
            if bx <= x <= bx + bw and by <= y <= by + bh:
                return fill
        return BG

    # ---- text ------------------------------------------------------------------------------------------
    def t(s, x, y, txt, size=16, w=400, fill=INK, a='start', mono=False, box=None, ls=0.0, maxw=None, note=False, halo=False):
        """One line, baseline at y. Returns its width.

        box=(x, y, w, h) declares the container for the layout check. note=True allows furniture sizes, from 12.5.
        halo=True lays a plate in the background color under the text, so a line behind it stops short of the letters.
        """
        txt = str(txt)
        if not txt:
            return 0.0
        s.txt.append(txt)
        s.lines.append(txt)
        s.says.append(txt)
        width = tw(txt, size, w, mono, ls)
        lim = maxw or (box[2] if box else None)
        if size < (MIN if note else BODY):
            problems.append((s.num, 'small', size, f'{txt!r}: content text is at least {BODY:g}' + (f', furniture at least {MIN:g}' if note else '; note=True for axis ticks and sources')))
        if lim and width > lim + 0.5:
            problems.append((s.num, 'wide', round(width - lim, 1), txt))
        for ch in txt:
            if _missing(ch, w, mono):
                problems.append((s.num, 'glyph', repr(ch), txt))
        x0 = {'start': x, 'middle': x - width / 2, 'end': x - width}[a]
        if x0 < 8 or x0 + width > W - 8:
            problems.append((s.num, 'offslide', round(x0), round(x0 + width), txt))
        if halo:
            s.rect(x0 - 3.5, y - .8 * size, width + 7, 1.04 * size, s.on(x0 + width / 2, y - .35 * size), role='plate')
        b = f' data-b="{",".join(n(v) for v in box)}"' if box else ''
        fam = 'DejaVu Sans Mono' if mono else 'Pretendard'
        sp = f' letter-spacing="{n(ls * size)}"' if ls else ''
        s.add(f'<text x="{n(x)}" y="{n(y)}" font-family="{fam}" font-size="{n(size)}" font-weight="{w}" fill="{fill}" text-anchor="{a}"{sp}{b}>{esc(txt)}</text>')
        return width

    def rich(s, x, y, segs, size=16, a='start', box=None):
        """segs: (text, dict(w=, fill=, mono=, size=, note=)); laid out left to right on one baseline."""
        parts, widths = [], []
        for seg in segs:
            txt, st = (seg, {}) if isinstance(seg, str) else seg
            z = st.get('size', size)
            widths.append(tw(txt, z, st.get('w', 400), st.get('mono', False)))
            parts.append((txt, st, z))
        total, first, spoken = sum(widths), len(s.lines), len(s.says)
        if box and total > box[2] + 0.5:
            problems.append((s.num, 'wide', round(total - box[2], 1), ''.join(p[0] for p in parts)))
        cx = {'start': x, 'middle': x - total / 2, 'end': x - total}[a]
        for (txt, st, z), wd in zip(parts, widths):
            if txt.strip():
                # Chromium trims edge spaces of a text node; shift by the leading space width.
                lead = tw(' ', z, st.get('w', 400), st.get('mono', False)) * (len(txt) - len(txt.lstrip(' ')))
                s.t(cx + lead, y + st.get('dy', 0), txt.strip(' '), z, st.get('w', 400), st.get('fill', INK), 'start', st.get('mono', False), box, note=st.get('note', False))
            cx += wd
        s.lines[first:] = s.says[spoken:] = [''.join(p[0] for p in parts)]
        return total

    def tc(s, x, y, w_, h, txt, size=16, w=400, fill=INK, mono=False, pad=6, a='middle', dy=0):
        """Centred in a box; multi-line via \\n. Fails the build when it does not fit."""
        lines, spoken = str(txt).split('\n'), len(s.says)
        lh = size * 1.28
        top = y + h / 2 - lh * (len(lines) - 1) / 2 + size * 0.355 + dy
        px = x + w_ / 2 if a == 'middle' else x + pad
        for i, ln in enumerate(lines):
            s.t(px, top + i * lh, ln, size, w, fill, a, mono, box=(x + pad, y, w_ - 2 * pad, h))
        s.says[spoken:] = [' '.join(lines)]

    def para(s, x, y, width, txt, size=16, w=400, fill=SUB, lh=1.48, a='start', maxlines=None, even=False):
        """Wrapped text; first baseline at y. Returns the baseline after the last line. even=True balances the lines."""
        lines, spoken = (balanced if even else wrap)(txt, size, width, w), len(s.says)
        if maxlines and len(lines) > maxlines:
            problems.append((s.num, 'lines', f'{len(lines)} lines, at most {maxlines}', txt))
        for i, ln in enumerate(lines):
            s.t(x, y + i * size * lh, ln, size, w, fill, a, box=None, maxw=width)
        s.says[spoken:] = [' '.join(str(txt).split())]
        return y + len(lines) * size * lh

    # ---- connectors ------------------------------------------------------------------------------------
    def head(s, x, y, ang, color, size=8):
        a = math.radians(ang)
        pts = [(x, y)]
        for d in (154, -154):
            r = a + math.radians(d)
            pts.append((x + size * 1.2 * math.cos(r), y + size * 1.2 * math.sin(r)))
        s.poly(pts, color)

    def arrow(s, x1, y1, x2, y2, color=GRAPHITE, sw=1.6, size=8, dash=None, label=''):
        """Straight connector with a head. label sits over its middle on a plate in the background color."""
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        bx, by = x2 - size * .8 * math.cos(math.radians(ang)), y2 - size * .8 * math.sin(math.radians(ang))
        s.line(x1, y1, bx, by, color, sw, dash)
        s.head(x2, y2, ang, color, size)
        if label:
            s.edge_label(x1, y1, x2, y2, label)

    def route(s, pts, color=GRAPHITE, sw=1.6, size=8, r=6, dash=None, label='', at=None):
        """Orthogonal connector with an arrow head.

        Two points that are not in line get a horizontal, vertical, horizontal path between them. label sits beside the
        longest segment, or the segment number `at`, on a plate in the background color.
        """
        pts = [tuple(p) for p in pts]
        if len(pts) == 2 and abs(pts[0][0] - pts[1][0]) > .5 and abs(pts[0][1] - pts[1][1]) > .5:
            mid = (pts[0][0] + pts[1][0]) / 2
            pts = [pts[0], (mid, pts[0][1]), (mid, pts[1][1]), pts[1]]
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
        if label:
            legs = list(zip(pts, pts[1:]))
            (ax, ay), (bx, by) = legs[at] if at is not None else max(legs, key=lambda v: math.dist(*v))
            s.edge_label(ax, ay, bx, by, label)

    def edge_label(s, x1, y1, x2, y2, label, size=14, fill=SUB):
        """Label of a connector: above a horizontal segment, right of a vertical one. A line break gives two lines."""
        lines, mx, my = str(label).split('\n'), (x1 + x2) / 2, (y1 + y2) / 2
        flat, spoken = abs(x2 - x1) >= abs(y2 - y1), len(s.says)
        for i, ln in enumerate(lines):
            if flat:
                s.t(mx, my - 9 - (len(lines) - 1 - i) * size * 1.28, ln, size, 500, fill, 'middle', halo=True)
            else:
                s.t(mx + 10, my + size * .36 + (i - (len(lines) - 1) / 2) * size * 1.28, ln, size, 500, fill, halo=True)
        s.says[spoken:] = [' '.join(lines)]

    def brace(s, x1, x2, y, color, up=True, sw=1.4, h=6):
        d = -h if up else h
        s.path(f'M{n(x1)} {n(y)} L{n(x1)} {n(y + d)} L{n(x2)} {n(y + d)} L{n(x2)} {n(y)}', 'none', color, sw)

    # ---- diagram parts ---------------------------------------------------------------------------------
    def zone(s, x, y, w, h, title, tone='neutral', dashed=False, note='', lane=0):
        """Swimlane or trust boundary of a system diagram, behind its nodes. Returns the free box beside or under the title.

        tone: 'neutral', 'accent' or 'alert'. dashed=True draws an outline without a tint: a boundary that requests cross.
        lane is the width of a title column at the left, for stacked lanes; 0 puts the title in a row at the top.
        """
        color = {'neutral': GRAPHITE, 'accent': ACCENT, 'alert': ALERT}[tone]
        fill = 'none' if dashed else PANEL if tone == 'neutral' else mix(color, .09)
        s.rect(x, y, w, h, fill, mix(color, .75) if dashed else None, 1.3, 3, '5 4' if dashed else None, role='zone')
        ink = INK if tone == 'neutral' else color
        if lane:
            under = wrap(note, 14, lane - 28) if note else []
            s.t(x + 18, y + h / 2 + 5 - 9.5 * len(under), title, 15, 700, ink, maxw=lane - 24)
            s.para(x + 18, y + h / 2 + 24.5 - 9.5 * len(under), lane - 28, note, 14, lh=1.36) if note else None
            return Box(x + lane, y + 16, w - lane - 20, h - 32)
        used = s.t(x + 16, y + 25, title, 14, 700, ink, maxw=w - 24)
        if note:
            s.t(x + 16 + used + 10, y + 25, note, 14, 400, SUB, maxw=w - used - 40)
        return Box(x + 16, y + 42, w - 32, h - 58)

    def node(s, x, y, w, h, title, sub='', tone='white', size=16, mono=False):
        """A component: white card with a thin border, a bold name and up to three muted lines. Returns its box for connectors.

        tone: 'white', 'accent' (the subject), 'solid' (the one focal part), 'alert', or 'absent' (dashed: removed or not there).
        """
        fill, stroke, ink, under = {
            'white': (BG, SLATE2, INK, SUB),
            'accent': (BG, ACCENT, ACCENT, SUB),
            'solid': (ACCENT, None, ink_on(ACCENT), ink_on(ACCENT)),
            'alert': (BG, ALERT, ALERT, SUB),
            'absent': ('none', SLATE2, SUB, SUB),
        }[tone]
        s.rect(x, y, w, h, fill, stroke, 1.25 if tone in ('white', 'absent') else 1.6, 3, '5 4' if tone == 'absent' else None, role='node')
        names, unders = str(title).split('\n'), str(sub).split('\n') if sub else []
        lh, lu = size * 1.25, 14 * 1.34
        tall = len(names) * lh + (len(unders) * lu + 3 if unders else 0)
        if tall > h - 8:
            problems.append((s.num, 'box', f'{title!r} needs {tall + 8:.0f} of height, the node has {h:g}'))
        cy, spoken = y + (h - tall) / 2 + size * .96, len(s.says)
        for i, ln in enumerate(names):
            s.t(x + w / 2, cy + i * lh, ln, size, 700, ink, 'middle', mono, box=(x + 6, y, w - 12, h))
        s.says[spoken:] = [' '.join(names)]
        cy, spoken = cy + (len(names) - 1) * lh + lu + 3, len(s.says)
        for i, ln in enumerate(unders):
            s.t(x + w / 2, cy + i * lu, ln, 14, 400, under, 'middle', box=(x + 6, y, w - 12, h))
        if unders:
            s.says[spoken:] = [' '.join(unders)]
        return Box(x, y, w, h)

    # ---- parts of an overview figure -------------------------------------------------------------------
    def panel(s, x, y, w, h, title, sub='', tone='neutral', badge='', dashed=False):
        """One part of an overview figure, like (a), (b) and (c) in a paper: a thin frame under a bar in its color, with a bold title.

        tone: 'neutral', 'accent', 'alert' or 'teal'; only the focal panel needs a color. badge: a letter, a number or "Step 1".
        sub: one gray line, right of the title on a panel wider than half the page and under it on a narrower one, so that
        panels of one width look alike. dashed=True is an outline without a tint. Returns the free box under the title.
        """
        color = {'neutral': GRAPHITE, 'accent': ACCENT, 'alert': ALERT, 'teal': TEAL}[tone]
        edge = mix(color, .75) if dashed else RULE if tone == 'neutral' else mix(color, .5)
        s.rect(x, y, w, h, 'none' if dashed else BG if tone == 'neutral' else mix(color, .06), edge, 1, 0, '5 4' if dashed else None, role='zone')
        s.rect(x - .75, y - .75, w + 1.5, 3.75, color, role='mark')
        tx, base = x + 16, y + 29
        if badge:
            wide = max(tw(badge, 13.5, 700) + 12, 21)
            s.rect(tx, base - 16, wide, 21, color, None, 1, 2, role='mark')
            s.t(tx + wide / 2, base - .7, badge, 13.5, 700, ink_on(color), 'middle', note=True)
            tx += wide + 9
        room, beside = x + w - 16 - tx, sub and w > CW / 2
        s.t(tx, base, title, 15.5, 700, INK, maxw=room - (tw(sub, 14) + 20 if beside else 0))
        if beside:
            s.t(x + w - 16, base, sub, 14, 400, SUB, 'end')
        elif sub:
            s.t(tx, base + 20, sub, 14, 400, SUB, maxw=room)
        top = base + (36 if sub and not beside else 16)
        return Box(x + 16, top, w - 32, y + h - 14 - top)

    def pill(s, x, y, text, color=ACCENT, solid=False, size=13.5, a='start'):
        """Rounded chip for a verdict, a value or a page reference. y is the baseline of its text and x its edge or middle, as in
        t(). solid=True fills it with the color. Returns its box."""
        fill, high = color if solid else mix(color, .11), 1.8 * size
        wide = pill_width(text, size)
        box = Box({'start': x, 'middle': x - wide / 2, 'end': x - wide}[a], y - .355 * size - high / 2, wide, high)
        s.rect(*box, fill, None, 1, high / 2, role='mark')
        s.t(box.x + wide / 2, y, text, size, 600, ink_on(color) if solid else deepen(color, fill), 'middle', note=True)
        return box

    def token_strip(s, x, y, w, h, segments, size=13.5, gap=4, caption=''):
        """A sequence as one row of segments whose widths follow their weights: a prompt, a cache, pipeline stages, a data split.

        segments: (label, weight, tone) or (label, weight, tone, second line). tone: 'neutral', 'accent', 'alert', 'teal',
        'solid' (the one focal segment), 'dashed' (removed or empty), or a theme color as a full fill. A segment too narrow for
        words takes the label '' and a bracket or callout. The caption stands above y. Returns the box of each segment.
        """
        tints = {'neutral': GRAPHITE, 'accent': ACCENT, 'alert': ALERT, 'teal': TEAL}
        boxes, lh = Box(x, y, w, h).cols([segment[1] for segment in segments], gap), size * 1.3
        if caption:
            s.t(x, y - 10, caption, 14, 600, INK, maxw=w)
        for box, segment in zip(boxes, segments):
            label, _, tone, under = (*segment, '')[:4]
            fill = 'none' if tone == 'dashed' else mix(tints[tone], .18 if tone == 'neutral' else .2) if tone in tints else ACCENT if tone == 'solid' else tone
            s.rect(*box, fill, SLATE2 if tone == 'dashed' else None, 1.25, 2, '5 4' if tone == 'dashed' else None, role='mark')
            ink = INK if tone == 'neutral' else SUB if tone == 'dashed' else deepen(tints[tone], fill) if tone in tints else ink_on(fill)
            lines = [(ln, 600, ink) for ln in str(label).split('\n') if ln] + [(ln, 400, SUB if tone in tints else ink) for ln in str(under).split('\n') if ln]
            if len(lines) * lh > h:
                problems.append((s.num, 'box', f'{label!r} needs {len(lines) * lh:.0f} of height, the strip has {h:g}'))
            base, spoken = y + h / 2 + size * .355 - (len(lines) - 1) * lh / 2, len(s.says)
            for i, (ln, weight, color) in enumerate(lines):
                s.t(box.x + box.w / 2, base + i * lh, ln, size, weight, color, 'middle', box=(box.x + 3, y, box.w - 6, h), note=True)
            s.says[spoken:] = [' '.join(ln for ln, *_ in lines)] if lines else []
        return boxes

    def bracket(s, x1, x2, y, label='', color=GRAPHITE, up=False, h=8, size=13.5):
        """Bracket under a span, or above it with up=True, with the name of the span outside it. A line break gives two lines.
        Returns the box of the bracket and its name."""
        s.brace(x1, x2, y, color, up=up, h=h)
        lines, mid, lh, spoken = str(label).split('\n') if label else [], (x1 + x2) / 2, size * 1.3, len(s.says)
        first = y - h - 7 - (len(lines) - 1) * lh if up else y + h + size + 4
        ink = SUB if color == GRAPHITE else deepen(color, s.on(mid, first))
        for i, ln in enumerate(lines):
            s.t(mid, first + i * lh, ln, size, 500, ink, 'middle', note=True, halo=True)
        s.says[spoken:] = [' '.join(lines)] if lines else []
        tall = h + (len(lines) * lh + 8 if lines else 0)
        return Box(x1, y - tall if up else y, x2 - x1, tall)

    def callout(s, x, y, tx, ty, text, size=15, a='start', color=INK, dot=True):
        """A note with a thin leader to the point (tx, ty). The first line is bold; x, y is the baseline of that line.

        dot=False is for a target that already has a marker: the leader stops short of it.
        """
        lines, spoken = str(text).split('\n'), len(s.says)
        lh, wide = size * 1.36, max(tw(ln, size, 600 if i == 0 else 400) for i, ln in enumerate(lines))
        x0 = x if a == 'start' else x - wide if a == 'end' else x - wide / 2
        block = Box(x0 - 7, y - size * .95, wide + 14, lh * (len(lines) - 1) + size * 1.25)
        # leave from the side that faces the target
        if block.x <= tx <= block.x2:
            sx, sy = tx, block.y2 if ty > block.y2 else block.y
        else:
            sx, sy = (block.x if tx < block.x else block.x2), min(max(ty, block.y + size * .55), block.y2 - size * .4)
        short = 0 if dot else min(9 / (math.hypot(tx - sx, ty - sy) or 1), 1)
        s.line(sx, sy, tx - (tx - sx) * short, ty - (ty - sy) * short, GRAPHITE, 1.1)
        if dot:
            s.circ(tx, ty, 2.6, GRAPHITE)
        for i, ln in enumerate(lines):
            s.t(x, y + i * lh, ln, size, 600 if i == 0 else 400, color if i == 0 else SUB, a, halo=True)
        s.says[spoken:] = [' '.join(lines)]
        return block
