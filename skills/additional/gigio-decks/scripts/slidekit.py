"""Slide pages: masthead, foot line and the page layouts. This is the module a deck imports.

    import slidekit as K
    from slidekit import ACCENT, S, page, ref

Layouts: S.cover, S.index, S.split, S.booktabs, S.compare, S.message, and S(...) for a page that is one large figure.
Each one sets `s.stage`, the free box for the figure. Primitives are in slidebase.py, charts and tables in slidecharts.py;
both are re-exported here.
"""
from slidebase import (  # noqa: F401  (re-exported for decks and build.py)
    ACCENT, ACTIVE, ALERT, BG, BODY, CONF, CORAL, CW, FACES, FONTS, GRAPHITE, GUTTER, H, INK, L, LINE, MIN, MONO, NOW,
    PAGES, PANEL, RR, RULE, SAGE, SLATE, SLATE2, SUB, TEAL, THEMES, W, Box, balanced, col, contrast, deepen, esc, ink_on, legible,
    mix, n, notes, pill_width, problems, rgb, set_theme, tw, wrap,
)
from slidecharts import Charts, Plot, nice, spread  # noqa: F401

FLOOR = 656               # figures end here; the foot line starts at 676
TIGHT = -.012             # letter spacing of titles
CAP = 15                  # height of a capital in the 21 px leads of the brief cover and the index


def page(fn):
    """Register a slide function. Order of definition is page order."""
    PAGES.append(fn)
    return fn


def ref(*names):
    """Page numbers of slide functions, so a reference survives reordering. Two names give a range, more give a list."""
    k = [f'{[p.__name__ for p in PAGES].index(x) + 1:02d}' for x in names]
    return '~'.join(k) if len(k) == 2 else ', '.join(k)


def scope_line(cond):
    """The line under a title: a phrase, a list of phrases, or (label, value) pairs from earlier decks."""
    if isinstance(cond, str):
        return cond
    return '  ·  '.join(c if isinstance(c, str) else f'{c[0]} {c[1]}' for c in cond)


class S(Charts):
    """One page. S(...) itself is a figure page: section name, title, scope line, hairline, free stage, foot line."""

    def __init__(s, sec, title, cond=(), status=None, foot='', size=26, bare=False, rule=(LINE, 1)):
        super().__init__(NOW[0])
        s.sec, s.title, s.cond, s.status, s.foot = sec, title, cond, status, foot
        s.weight = 'standard'  # or 'light', 'heavy', 'reference' (appendix); layouts set 'cover', 'index', 'split' and 'message'
        s.stage = Box(L, 40, CW, FLOOR - 40)
        if not bare:
            s._masthead(size, rule=rule)
            s._foot()

    # ---- page furniture --------------------------------------------------------------------------------
    def _masthead(s, size=26, first=91, rule=(LINE, 1), scope_size=15):
        """Accent tick, section name, status, title of one or two lines, scope line, hairline. Sets the stage below it.

        rule=None leaves the hairline out: a table or comparison puts its own top rule in that place.
        """
        s.rect(L, 30, 32, 3, ACCENT, role='mark')
        s.t(L, 55, CONF['sections'].get(s.sec, s.sec), 13.5, 600, SUB, note=True)
        s._status()
        y = s._title(size, first) + size * .36
        scope = scope_line(s.cond)
        if scope:
            y += 19
            if tw(scope, scope_size) > CW + .5:
                problems.append((s.num, 'cond-wide', round(tw(scope, scope_size) - CW), 'the scope line is one line; keep what changes the reading'))
            s.t(L, y, scope, scope_size, 400, SUB)
            s.laid.add(scope)
        y += 17
        if rule:
            s.line(L, y, RR, y, *rule)
        y += 26 if rule else 12
        s.stage = Box(L, y, CW, FLOOR - y)

    def _title(s, size, y, tight=TIGHT, lh=1.28):
        """Title lines from baseline y, evened out. Returns the last baseline."""
        lines, spoken = balanced(s.title, size, CW, 700, tight), len(s.says)
        if len(lines) > 2:
            problems.append((s.num, 'lines', f'{len(lines)} title lines, at most 2', s.title))
        for i, ln in enumerate(lines):
            s.t(L, y + i * size * lh, ln, size, 700, INK, ls=tight, maxw=CW)
            s.laid.add(ln)
        s.says[spoken:] = [' '.join(s.title.split())]
        return y + (len(lines) - 1) * size * lh

    def _status(s):
        """Status as a pale pill with a dot, top right; only for a status that changes the reading."""
        if s.status:
            lab, color = CONF['status'][s.status]
            wide, plain = tw(lab, 13.5, 600), color == SUB
            tint = PANEL if plain else mix(color, .07)
            s.rect(RR - wide - 36, 34, wide + 36, 27, tint, None, 1, 13.5, role='mark')
            s.circ(RR - wide - 21, 47.5, 3.8, *(('none', SUB, 1.6) if plain else (color,)))
            s.t(RR - 12, 52.2, lab, 13.5, 600, INK if plain else legible(color, tint), 'end', note=True)

    def _foot(s):
        s.line(L, 676, RR, 676, LINE)
        if s.foot:
            s.t(L, 699, s.foot, 13, 400, SUB, maxw=CW - 84, note=True)
        s.t(RR, 699, f'{s.num:02d} / {len(PAGES):02d}', 13, 600, SUB, 'end', note=True)

    def _wrapped(s, x, y, width, text, size, w, fill, lh, most, what):
        """Wrapped and evened out text whose line count is limited here instead of by the long-line check. Returns the last baseline."""
        lines, spoken = balanced(text, size, width, w), len(s.says)
        if len(lines) > most:
            problems.append((s.num, 'lines', f'{what} takes {len(lines)} lines, at most {most}', text))
        for i, ln in enumerate(lines):
            s.t(x, y + i * lh, ln, size, w, fill, maxw=width)
            s.laid.add(ln)
        s.says[spoken:] = [' '.join(str(text).split())]
        return y + (len(lines) - 1) * lh

    def _figure(s, x, y, value, size, color, unit_size=None, w=700):
        """A large number with its unit in smaller type. value: text or (number, unit). Returns the width."""
        number, unit = value if isinstance(value, (tuple, list)) else (value, '')
        unit_size = unit_size or max(size * .36, 15)
        used = s.t(x, y, number, size, w, color, ls=-.02)
        if unit:
            used += 7 + s.t(x + used + 7, y, unit, unit_size, 600, SUB)
        return used

    # ---- page 1 ----------------------------------------------------------------------------------------
    @classmethod
    def cover(cls, sec, title, subtitle='', kpis=(), points=(), foot='', status=None, *, research=None, purpose=None, findings=None):
        """Page 1 for a reader with three seconds, in one of two forms.

        Brief, without kpis: what was studied, why, and what came out, in words. research and purpose are a text of one or two
        lines or (label, text); without them the subtitle takes their place. findings: two to four of (lead, detail) or
        (lead, detail, tag), the tag a text or (text, color) at the right edge, such as a page reference.

        With kpis: the answer, its scope, three or four numbers, two or three findings. kpis: (label, value, note) or
        (label, value, note, color). value is a text or (number, unit); note gives the baseline or the change.
        points: (finding, detail) or (finding, detail, page reference).
        """
        s = cls(sec, title, status=status, foot=foot, bare=True)
        s.weight = 'cover'
        s.rect(L, 30, 44, 4, ACCENT, role='mark')
        s.t(L, 59, CONF['sections'].get(sec, sec), 14, 600, SUB)
        s._status()
        y = s._title(34, 108, -.018, 1.26)
        if not kpis:
            if findings and points:
                problems.append((s.num, 'cover', 'points are not drawn beside findings: put them into one list'))
            s._brief(y, subtitle, research, purpose, findings or points)
            s._foot()
            return s
        if research or purpose or findings:
            problems.append((s.num, 'cover', 'research, purpose and findings are not drawn beside kpis: keep one form of the cover'))
        y = s._wrapped(L, y + 36, CW, subtitle, 17, 400, SUB, 25, 2, 'the subtitle') + 34
        if not 3 <= len(kpis) <= 4:
            problems.append((s.num, 'cover', f'{len(kpis)} numbers in the strip, need 3 or 4'))
        if not 2 <= len(points) <= 3:
            problems.append((s.num, 'cover', f'{len(points)} findings, need 2 or 3'))
        y = s.kpi_strip(L, y, CW, kpis).y2
        each = CW / len(kpis)
        narrow = all(len(wrap(point[0], 20, each - 28, 700)) <= 2 for point in points)
        detail_x = L + each * (1 if narrow else len(kpis) // 2) + 24      # details start under a number of the strip
        high = min((FLOOR + 8 - y) / max(len(points), 1), 124)
        for i, point in enumerate(points):
            lead, detail, where = (*point, '')[:3]
            cy = y + high * (i + .5)
            if i:
                s.line(L, y + high * i, RR, y + high * i, LINE)
            room = RR - detail_x - (tw(where, 15, 600) + 32 if where else 0)
            for x, text, size, w, fill, width, lh in ((L, lead, 20, 700, INK, detail_x - L - 52, 26), (detail_x, detail, 17, 400, SUB, room, 24)):
                tall = len(wrap(text, size, width, w))
                s._wrapped(x, cy - (tall - 1) * lh / 2 + size * .35, width, text, size, w, fill, lh, 2, 'a finding')
            if where:
                s.t(RR, cy + 6, where, 15, 600, ACCENT, 'end')
        s._foot()
        return s

    def _brief(s, y, subtitle, research, purpose, findings):
        """The body of the brief cover under a title that ends at baseline y: a ruled band with the context, then the findings."""
        if not 2 <= len(findings) <= 4:
            problems.append((s.num, 'cover', f'{len(findings)} findings, need 2 to 4'))
        korean = any('가' <= ch <= '힣' for ch in s.title)
        named = zip(('연구', '목적') if korean else ('Research', 'Purpose'), (research, purpose))
        context = [given if isinstance(given, (tuple, list)) else (label, given) for label, given in named if given]
        if context:
            if subtitle:
                problems.append((s.num, 'cover', 'the subtitle is not drawn beside research or purpose: leave one of them out', subtitle))
            y += 40
            blocks = Box(L, y, CW, 0).cols(len(context), 56)
            high = 58 + 26 * max(len(wrap(text, 18, b.w)) for (_, text), b in zip(context, blocks))
            s.line(L, y, RR, y, INK, 1.25)
            for i, ((label, text), b) in enumerate(zip(context, blocks)):
                if i:
                    s.line(b.x - 28, y + 20, b.x - 28, y + high - 20, RULE)
                s.t(b.x, y + 32, label, 14, 600, ACCENT)
                s._wrapped(b.x, y + 60, b.w, text, 18, 400, INK, 26, 2, 'research or purpose')
            y += high
            s.line(L, y, RR, y, RULE)
        else:
            y = s._wrapped(L, y + 36, CW, subtitle, 17, 400, SUB, 25, 2, 'the subtitle') + 30
            s.line(L, y, RR, y, INK, 1.25)
        s.t(L, y + 34, '핵심 결과' if korean else 'Key findings', 14, 600, ACCENT)
        half, rows = (CW - 56) / 2, []
        for finding in findings:
            lead, detail, tag = (*finding, '')[:3]
            tag, color = tag if isinstance(tag, (tuple, list)) else (tag, ACCENT)
            room = half - (tw(tag, 16, 600) + 32 if tag else 0)
            rows.append((lead, detail, tag, color, room, s._tall(lead, half, detail, room)))
        y += 64
        gap = min((676 - y - sum(row[-1] for row in rows)) / max(len(rows) - .3, 1), 130)      # even space between the texts, a little less under the last
        for i, (lead, detail, tag, color, room, tall) in enumerate(rows):
            if i:
                s.line(L, y - gap / 2, RR, y - gap / 2, LINE)
            first = y + CAP
            s._wrapped(L, first, half, lead, 21, 700, INK, 28, 2, 'the lead of a finding')
            s._wrapped(RR - half, first, room, detail, 17, 400, SUB, 25, 2, 'the detail of a finding')
            s.t(RR, first, tag, 16, 600, legible(color), 'end')
            y += tall + gap
        s.stage = Box(L, y, CW, max(FLOOR - y, 0))

    @staticmethod
    def _tall(lead, lead_width, text, width):
        """Height of a bold lead of 21 px beside its text of 17 px, both from one first baseline: cap of the first line to the last baseline."""
        return CAP + max(28 * (len(wrap(lead, 21, lead_width, 700)) - 1), 25 * (len(wrap(text, 17, width)) - 1))

    def kpi_strip(s, x, y, w, kpis, h=170):
        """Large numbers between two rules, separated by vertical hairlines. kpis as in cover(). Returns its box."""
        each, number = w / len(kpis), lambda v: v if isinstance(v, (tuple, list)) else (v, '')
        width = lambda v, z: tw(number(v)[0], z, 700, ls=-.02) + (7 + tw(number(v)[1], max(z * .36, 15), 600) if number(v)[1] else 0)
        inner = lambda i: each - (24 if i == 0 else 48)
        size = 52
        while size > 34 and any(width(k[1], size) > inner(i) for i, k in enumerate(kpis)):
            size -= 2
        s.line(x, y, x + w, y, INK, 1.75)
        s.line(x, y + h, x + w, y + h, RULE, 1)
        for i, kpi in enumerate(kpis):
            label, value, note, color = (*kpi, INK)[:4]
            kx = x + i * each + (24 if i else 0)
            if i:
                s.line(x + i * each, y + 20, x + i * each, y + h - 20, RULE, 1)
            if width(value, size) > inner(i) + .5:
                problems.append((s.num, 'wide', round(width(value, size) - inner(i)), f'{number(value)}: shorten the number or its unit'))
            s.t(kx, y + 34, label, 15, 600, INK, maxw=inner(i))
            s._figure(kx, y + 97, value, size, color)
            s._wrapped(kx, y + 129, inner(i), note, 16, 400, SUB, 21, 2, 'the note of a number')
        return Box(x, y, w, h)

    # ---- page 2 of a deck with several parts -----------------------------------------------------------
    @classmethod
    def index(cls, sec, title, items, cond=(), lead='', status=None, foot=''):
        """The parts of the deck on one page, for a reader who opens it alone: what each part answers and where it stands.

        items: three to six of (heading, summary, where) or (heading, summary, where, tag). where is a page reference such as
        f'p. {ref("name")}', the tag a text or (text, color) in a pill. lead: one line on how the parts belong together.
        """
        s = cls(sec, title, cond, status, foot, bare=True)
        s.weight = 'index'
        s._masthead(30, 97, (INK, 1.75), 16)
        if not 3 <= len(items) <= 6:
            problems.append((s.num, 'index', f'{len(items)} parts, need 3 to 6: group the pages by the question they answer'))
        y = s.stage.y - 26
        if lead:
            s._wrapped(L, y + 35, CW, lead, 17, 400, SUB, 25, 1, 'the lead')
            y += 58
            s.line(L, y, RR, y, LINE)
        rows = [(*item, '')[:4] for item in items]
        rows = [(*row[:3], row[3] if isinstance(row[3], (tuple, list)) else (row[3], ACCENT)) for row in rows]
        pages = max((tw(where, 16, 600) for _, _, where, _ in rows), default=0)
        tags = max((pill_width(tag) for *_, (tag, _) in rows if tag), default=0)
        (hx, hw), (sx, _) = col(1, 3), col(4, 1)
        edge = RR - pages - 28                                       # right edge of the pills
        width = edge - (tags + 28 if tags else 0) - sx
        high = min((FLOOR + 8 - y) / max(len(rows), 1), 132)
        for i, (heading, summary, where, (tag, color)) in enumerate(rows):
            if i:
                s.line(L, y, RR, y, LINE)
            first = y + (high - s._tall(heading, hw, summary, width)) / 2 + CAP
            s.t(L, first, f'{i + 1:02d}', 21, 700, GRAPHITE)
            s._wrapped(hx, first, hw, heading, 21, 700, INK, 28, 2, 'the name of a part')
            s._wrapped(sx, first, width, summary, 17, 400, SUB, 25, 2, 'the summary of a part')
            if tag:
                s.pill(edge, first, tag, color, a='end')
            s.t(RR, first, where, 16, 600, ACCENT, 'end')
            y += high
        s.stage = Box(L, y, CW, max(FLOOR - y, 0))
        s._foot()
        return s

    # ---- figure with its reading -----------------------------------------------------------------------
    @classmethod
    def split(cls, sec, title, takeaways, cond=(), ratio=.62, side='right', metric=None, status=None, foot=''):
        """Evidence beside what it means: a figure stage (s.stage) and a narrow column of two or three takeaways.

        takeaways: (bold lead, one to three short lines). metric: (value, label) or (value, label, color), one number that
        stands above them; value is a text or (number, unit). side: where the takeaways stand.
        """
        s = cls(sec, title, cond, status, foot)
        s.weight = 'split'
        s._split(takeaways, ratio, side, metric)
        return s

    def _split(s, takeaways, ratio=.62, side='right', metric=None, high=None):
        """Takeaways beside the stage in equal bands over the height of the figure: `high` when it is less than the stage."""
        s.stage = s.stage._replace(h=min(high or s.stage.h, s.stage.h))
        if not 2 <= len(takeaways) <= 3:
            problems.append((s.num, 'takeaways', f'{len(takeaways)} takeaways beside the figure, need 2 or 3'))
        if side == 'right':
            fig, notes_ = s.stage.cols([ratio, 1 - ratio], 64)
        else:
            notes_, fig = s.stage.cols([1 - ratio, ratio], 64)
        middle = max(notes_.x, fig.x) - 32
        s.line(middle, s.stage.y, middle, s.stage.y2, RULE)
        width = notes_.w
        tall = lambda point: 25 * len(wrap(point[0], 18, width, 700)) + 24 * len(wrap(point[1], 16, width)) + 4
        blocks = ([72 + 21 * len(wrap(metric[1], 15, width))] if metric else []) + [tall(p) for p in takeaways]
        band = (notes_.h + 34) / len(blocks)        # the pitch of Box.rows(n, 34), so a takeaway stands level with its chart
        even = max(blocks) + 34 <= band
        gap = max((notes_.h - sum(blocks)) / max(len(blocks) - 1, 1), 34)
        y = notes_.y
        for i, height in enumerate(blocks):
            if i:
                s.line(notes_.x, y - 17, notes_.x2, y - 17, LINE)
            if metric and i == 0:
                value, label, color = (*metric, ACCENT)[:3]
                s._figure(notes_.x, y + 42, value, 54, color)
                s._wrapped(notes_.x, y + 74, width, label, 15, 400, SUB, 21, 2, 'the label of the number')
            else:
                head, text = takeaways[i - bool(metric)]
                end = s._wrapped(notes_.x, y + 14.5, width, head, 18, 700, INK, 25, 2, 'the lead of a takeaway')
                s._wrapped(notes_.x, end + 28, width, text, 16, 400, SUB, 24, 4, 'a takeaway')
            over = y + height - notes_.y2
            y += band if even else height + gap
        if over > 4:
            problems.append((s.num, 'tall', round(over), 'the takeaways run past the figure; cut a line or a point'))
        s.stage = fig

    # ---- table -----------------------------------------------------------------------------------------
    @classmethod
    def booktabs(cls, sec, title, cols, rows, cond=(), status=None, foot='', takeaways=None, ratio=.64, rh=None, **options):
        """A page whose figure is a table; see booktabs_table for cols, rows, focal, focal_col and note.

        takeaways puts the table beside two or three takeaways, as in split(). s.stage is what stays free under the table.
        """
        s = cls(sec, title, cond, status, foot, rule=(LINE, 1) if takeaways else None)
        deep = max(len(str(c[0] if isinstance(c, (tuple, list)) else c).split('\n')) for c in cols)
        groups = sum(isinstance(row, str) for row in rows)
        fixed, count = 16 + deep * 18 + groups * 34, max(len(rows) - groups, 1)      # heads and group headings; rows of data
        rh = rh or min(max((s.stage.h - 14 - fixed - (48 if options.get('note') else 0)) / count, 34), 56)      # 14 keeps the last rule clear of the foot line
        if takeaways:
            s.weight = 'split'
            s._split(takeaways, ratio, high=fixed + rh * count)
        box = s.booktabs_table(s.stage.x, s.stage.y, s.stage.w, cols, rows, rh=rh, **options)
        if box.y2 > FLOOR + 1:
            problems.append((s.num, 'tall', round(box.y2 - FLOOR), 'the table runs into the foot line: fewer rows, or a reference page'))
        free = box.y2 + (56 if options.get('note') else 28)
        s.stage = Box(s.stage.x, free, s.stage.w, max(FLOOR - free, 0))
        return s

    # ---- two states side by side -----------------------------------------------------------------------
    @classmethod
    def compare(cls, sec, title, left_head, right_head, groups, cond=(), status=None, foot='', colors=(SLATE2, ACCENT)):
        """Before and after, or two options, in two to four themes. Pairs share a row, so a change is read straight across.

        groups: (theme, gloss, [(left, right), ...]); the gloss is one short line under the theme, '' for none.
        """
        s = cls(sec, title, cond, status, foot, rule=None)
        if not 2 <= len(groups) <= 4:
            problems.append((s.num, 'groups', f'{len(groups)} themes, need 2 to 4: group the rows by what they change'))
        box = s.stage
        (tx, tw_), (ax, aw), (bx, bw) = col(0, 3), col(3, 4), col(7, 5)
        for x, width, text, color, ink in ((ax, aw, left_head, colors[0], SUB), (bx, bw, right_head, colors[1], legible(colors[1]))):
            s.rect(x, box.y, width, 3.5, color, role='mark')
            s.t(x, box.y + 29, text, 15.5, 700, ink, maxw=width)
        top, size, lh = box.y + 46, 16, 22
        tall = lambda pair: max(len(wrap(pair[0], size, aw - 8)), len(wrap(pair[1], size, bw - 8, 600))) * lh
        need = [max(sum(tall(p) for p in pairs), 26 + (20 * len(wrap(gloss, 14.5, tw_)) if gloss else 0)) for _, gloss, pairs in groups]
        rows = sum(len(pairs) for *_, pairs in groups)
        space = min((box.y2 - top - sum(need)) / max(rows, 1), 56)
        if space < 9:
            problems.append((s.num, 'tall', round((9 - space) * rows), 'too many pairs for one page: merge rows or drop a theme'))
        y = top
        for (theme, gloss, pairs), least in zip(groups, need):
            s.line(L, y, RR, y, RULE, 1.2)
            start = y
            s._wrapped(tx, y + space / 2 + 16.5, tw_, theme, 17, 700, INK, 23, 2, 'a theme')
            if gloss:
                under = len(wrap(theme, 17, tw_, 700)) * 23
                s._wrapped(tx, y + space / 2 + 16 + under, tw_, gloss, 14.5, 400, SUB, 20, 2, 'the line under a theme')
            for i, pair in enumerate(pairs):
                if i:
                    s.line(ax, y, RR, y, LINE)
                s._wrapped(ax, y + space / 2 + 16.5, aw - 8, pair[0], size, 400, SUB, lh, 2, 'a cell')
                s._wrapped(bx, y + space / 2 + 16.5, bw - 8, pair[1], size, 600, INK, lh, 2, 'a cell')
                y += tall(pair) + space
            y = max(y, start + least + space)
        s.stage = Box(L, y + 24, CW, max(box.y2 - y - 24, 0))
        return s

    # ---- words only ------------------------------------------------------------------------------------
    @classmethod
    def message(cls, sec, title, points, foot='', status=None, cond=()):
        """A page of words, for a synthesis, a decision or limits: ruled bands with the statement left and its support right.

        points: (statement, [detail, ...]) or (statement, [detail, ...], tag). The tag, a text or (text, color), stands in
        place of the number, such as "Decided" or "Open".
        """
        s = cls(sec, title, cond, status, foot, bare=True)
        s.weight = 'message'
        s._masthead(30, 97, (INK, 1.75), 16)
        details = [d for point in points for d in point[1]]
        if not 1 <= len(points) <= 4 or any(len(point[1]) > 3 for point in points):
            problems.append((s.num, 'bullets', len(points), 'a message page takes 1 to 4 points with at most 3 details each'))
        if not details:
            problems.append((s.num, 'bullets', 0, 'no details under any point; give the reason, the number or the condition'))
        tagged = any(len(point) > 2 and point[2] for point in points)
        bullets = any(len(point[1]) > 1 for point in points)        # on every band or on none
        box = Box(L, s.stage.y - 26, CW, FLOOR - s.stage.y + 26)
        (_, kw), (px, pw), (dx, dw) = (col(0, 2), col(2, 4), col(6, 6)) if tagged else (col(0, 1), col(1, 5), col(6, 6))
        lead, text = (22, 29), (17, 25)
        tall = lambda point: max(len(wrap(point[0], lead[0], pw - 12, 700)) * lead[1], sum(len(wrap(d, text[0], dw)) * text[1] for d in point[1]) + 9 * (len(point[1]) - 1))
        spare = min((box.h - sum(map(tall, points))) / max(len(points), 1), 150)
        if spare < 18:
            problems.append((s.num, 'bullets', len(points) + len(details), 'the bands run into the foot line; drop a point or a detail'))
        y = box.y
        for i, point in enumerate(points):
            statement, under, tag = (*point, '')[:3]
            if i:
                s.line(L, y, RR, y, RULE)
            first = y + spare / 2 + lead[0] * .8
            tag, color = tag if isinstance(tag, (tuple, list)) else (tag or f'{i + 1}', ACCENT)
            s.t(L, first, tag, 16.5 if tagged else 22, 700, legible(color), maxw=kw)
            s._wrapped(px, first, pw - 12, statement, lead[0], 700, INK, lead[1], 3, 'a statement')
            dy = first - 2
            for detail in under:
                if bullets:
                    s.rect(dx - 17, dy - 7.5, 5, 5, SLATE2, role='mark')
                dy = s._wrapped(dx, dy, dw, detail, text[0], 400, SUB, text[1], 2, 'a detail') + text[1] + 9
            y += tall(point) + spare
        s.stage = Box(L, y, CW, max(FLOOR - y, 0))
        s._foot()
        return s

    def svg(s):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(s.title)}">'
                f'<rect width="{W}" height="{H}" fill="{BG}"/>' + ''.join(s.o) + '</svg>')
