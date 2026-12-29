"""Example deck: a support-ticket router on 40 tickets, 3 runs. Every ticket, system and price is invented.

The argument is in POINT; the pages follow it. Page weights in order: heavy, standard, light, standard, standard, light, standard, standard.

Copy this file into a new deck folder, replace the data block and the pages, then run scripts/build.py on the folder.
"""
import slidekit as K
from slidekit import BG, CORAL, CW, INK, L, LINE, PANEL, RR, SAGE, SLATE, SLATE2, SUB, S, mix, page, ref

TITLE = 'Support-ticket router, example deck'
PDF = 'router-example.pdf'
LANG = 'en'

# ---- the argument: settled before any page, checked by the build ------------------------------------
POINT = dict(
    asked='Can something replace the keyword rules that route support tickets?',
    answer='The small-model router can replace the keyword rules, but fails most two-topic tickets',
    opening=['cover', 'system', 'case'],
    because=[('It sends more tickets to the right team, on every run', ['runs', 'stability']),
             ('A larger model adds almost nothing for its price', ['money']),
             ('Its misses are mostly one kind of ticket', ['limits'])],
    so='Switch the router for one-topic tickets, and find a way to spot two-topic ones',
    closing=['change'],
)

# ---- data: the only place where a number is typed --------------------------------------------------
TICKETS = 40
RUNS = 3
TWO_TOPIC = {6, 9, 11, 17, 23, 31, 38}                   # every other ticket has one topic
WRONG = {                                                # ticket ids sent to the wrong team, one set per run
    'rules': [{2, 5, 6, 9, 11, 14, 17, 20, 23, 27, 28, 31, 36, 38}] * RUNS,
    'small': [{2, 6, 11, 23, 28, 31, 36}, {6, 11, 23, 31, 38}, {6, 17, 23, 28, 31, 38}],
    'large': [{6, 23, 28, 31}, {2, 6, 23, 31, 38}, {6, 11, 17, 23, 31}],
}
FOLLOWED = 17                                            # the one ticket followed through the deck
FOLLOWED_TEXT = 'I was charged twice after resetting my password.'
TRUE_TEAM, TEAM_IF_WRONG = 'Billing', 'Login'
TEAMS = ('Billing', 'Login', 'Shipping', 'Account')
TOKENS_PER_TICKET = 1600
USD_PER_M_TOKENS = {'rules': 0.0, 'small': 0.25, 'large': 1.80}
# invented systems; a real deck gives the exact model name and version here
NAMES = {'rules': 'Keyword rules', 'small': 'Small-model router', 'large': 'Large-model router'}

# ---- derived ---------------------------------------------------------------------------------------
right = {k: [TICKETS - len(w) for w in runs] for k, runs in WRONG.items()}
mean = {k: sum(v) / len(v) for k, v in right.items()}
cost = {k: v * TOKENS_PER_TICKET * 1000 / 1e6 for k, v in USD_PER_M_TOKENS.items()}   # USD per 1,000 tickets
by_hits = {h: [t for t in range(1, TICKETS + 1) if sum(t not in w for w in WRONG['small']) == h] for h in range(RUNS + 1)}


def by_kind(system, two_topic):
    """(right answers, answers) over all runs for one kind of ticket."""
    ids = [t for t in range(1, TICKETS + 1) if (t in TWO_TOPIC) == two_topic]
    return sum(t not in w for w in WRONG[system] for t in ids), len(ids) * RUNS


def share(system):
    """Mean share of tickets sent to the right team. A whole percentage, because there are fewer than 100 tickets."""
    return f'{mean[system] / TICKETS:.0%}'


def num(v):
    return f'{v:.1f}'.removesuffix('.0')


K.CONF['sections'] = {k: f'{v}, invented data' for k, v in dict(
    cover='Overview', system='What was tested', count='How a ticket is judged', result='Accuracy',
    stable='Accuracy on a rerun', cost='Cost', limits='Where it fails', change='What changes').items()}
K.CONF['status'] = {'estimate': ('estimate', SUB)}


def ticket(s, x, y, w=56, h=30):
    """The followed ticket: the same shape and label on every page that shows it."""
    r, mid = 4.5, y + h / 2
    s.path(f'M{x} {y} L{x + w} {y} L{x + w} {mid - r} A{r} {r} 0 0 0 {x + w} {mid + r} L{x + w} {y + h} '
           f'L{x} {y + h} L{x} {mid + r} A{r} {r} 0 0 0 {x} {mid - r} Z', PANEL, INK, 1.6)
    s.tc(x, y, w, h, f'#{FOLLOWED}', 15.4, 700)


# ---- pages -----------------------------------------------------------------------------------------
HOW = {'rules': 'looks up words in a list', 'small': 'asks a small model once', 'large': f'large model, {num(cost["large"] / cost["small"])}x the cost'}


@page
def cover():
    """The overview, like the first figure of a paper: the thing, the methods, how it is judged, what came out."""
    s = S('cover', POINT['answer'], cond=[('Test', f'{TICKETS} written tickets, {len(TEAMS)} teams, {RUNS} runs per router')])
    s.weight = 'heavy'
    routers, judged, all_, two = 322, 612, 812, 1032
    for x, head, where in ((L, 'One ticket', 'case'), (routers, 'Three routers', 'system'), (judged, 'Judged', 'case'),
                           (all_, 'All tickets', 'runs'), (two, 'Two-topic tickets', 'limits')):
        s.two(x, 172, head, f'page {ref(where)}', 19)
    ticket(s, L, 254, 112, 54)
    s.para(L, 344, 190, f'“{FOLLOWED_TEXT}”', 17, 500, INK)
    s.t(L, 446, f'one of {TICKETS}; {len(TWO_TOPIC)} of them have', 15.4, 400, SUB)
    s.t(L, 468, 'two topics, as here', 15.4, 400, SUB)
    s.panel(judged, 236, 136, 330, PANEL, SLATE2, 8, 1.4)
    s.tc(judged, 260, 136, 130, 'Is it the\nteam set\nbeforehand?', 17, 600)
    s.icon('check', judged + 30, 440, 28, SAGE, 2.8)
    s.icon('cross', judged + 78, 440, 28, CORAL, 2.8)
    for i, k in enumerate(('rules', 'small', 'large')):
        y = 236 + i * 115
        focal, mid = k == 'small', y + 50
        s.route([(L + 210, 401), (292, 401), (292, mid), (routers - 6, mid)], SLATE2, 2)
        s.panel(routers, y, 250, 100, mix(SAGE, .22) if focal else PANEL, SAGE if focal else LINE, 8, 1.4)
        s.two(routers + 18, y + 45, NAMES[k], HOW[k], 18)
        s.arrow(routers + 254, mid, judged - 5, mid, SLATE2, 2)
        s.arrow(judged + 140, mid, all_ - 8, mid, SLATE2, 2)
        ok, total = by_kind(k, True)
        for x, value, colour in ((all_, mean[k] / TICKETS, SAGE if focal else SLATE2), (two, ok / total, CORAL)):
            s.t(x, y + 46, f'{value:.0%}', 36, 700, INK if colour == SLATE2 else colour)
            s.hbar(x, y + 66, 184, 14, value, colour)
    s.t(RR, 636, 'Share sent to the right team ↑', 15.4, 400, SUB, 'end')
    return s


@page
def system():
    s = S('system', 'The three routers differ only in who picks the team', cond=[('Item', 'one support ticket')],
          foot='Left out of the test: the person who moves a wrong ticket to the right team.')
    # shared steps left and right, the one step that differs in the middle
    top, h = 342, 100
    shared = [(64, 170, 'Intake', ('email, web form',)), (282, 170, 'Clean-up', ('drops signature', 'and quoted reply')),
              (846, 170, 'Answer check', (f'one of {len(TEAMS)} team', 'names, else a retry')),
              (1064, 152, 'Team queue', (', '.join(TEAMS[:2]), ', '.join(TEAMS[2:])))]
    for x, w, name, detail in shared:
        s.panel(x, top, w, h, PANEL, SLATE2, 10, 1.4)
        s.tc(x, top, w, h, name, 19, 700)
        for j, line in enumerate(detail):
            s.t(x + w / 2, top + h + 28 + j * 23, line, 15.4, 400, SUB, 'middle')
    mid = top + h / 2
    s.arrow(238, mid, 278, mid, INK, 2)
    s.arrow(1020, mid, 1060, mid, INK, 2)
    s.t(650, 170, 'Picks the team', 19, 700, INK, 'middle')
    picks = {'rules': ('first matching word wins', 'no model call'),
             'small': (f'{len(TEAMS)} team descriptions as prompt', f'{TOKENS_PER_TICKET:,} tokens a ticket'),
             'large': ('the same prompt', f'{TOKENS_PER_TICKET:,} tokens a ticket')}
    for i, k in enumerate(('rules', 'small', 'large')):
        y = 194 + i * 140
        focal = k == 'small'
        s.route([(456, mid), (484, mid), (484, y + 58), (506, y + 58)], INK, 2)
        s.route([(792, y + 58), (816, y + 58), (816, mid), (842, mid)], INK, 2)
        s.panel(510, y, 280, 116, SAGE if focal else PANEL, None if focal else SLATE2, 10, 1.4)
        s.t(650, y + 40, NAMES[k], 21, 700, BG if focal else INK, 'middle')
        for j, line in enumerate(picks[k]):
            s.t(650, y + 68 + j * 24, line, 15.4, 500 if focal else 400, BG if focal else SUB, 'middle')
    return s


@page
def case():
    s = S('count', 'A ticket is right when the router picks the team set before the runs',
          cond=[('Router', 'small model'), ('One square', f'one of {TICKETS} tickets')])
    s.weight = 'light'
    ticket(s, L, 146, 112, 52)
    s.t(L + 138, 182, f'“{FOLLOWED_TEXT}”', 27, 500)
    size, gap, x0, per_row = 30, 8, 280, TICKETS // 2
    for run, wrong in enumerate(WRONG['small']):
        y = 240 + run * 128
        ok = FOLLOWED not in wrong
        s.t(L, y + 24, f'Run {run + 1}', 20, 400, SUB)
        s.icon('check' if ok else 'cross', L - 2, y + 44, 30, SAGE if ok else CORAL, 2.8)
        s.t(L + 38, y + 68, TRUE_TEAM if ok else TEAM_IF_WRONG, 26, 700, SAGE if ok else CORAL)
        for i in range(TICKETS):
            s.sq(x0 + i % per_row * (size + gap), y + i // per_row * (size + gap), 1,
                 CORAL if i + 1 in wrong else SAGE, size, gap, rx=5)
        row, col = divmod(FOLLOWED - 1, per_row)
        s.rect(x0 + col * (size + gap) - 5, y + row * (size + gap) - 5, size + 10, size + 10, 'none', INK, 3, 8)
        s.t(RR, y + 52, f'{right["small"][run]} right', 34, 700, INK, 'end')
    s.key(x0, 652, [(SAGE, 'right'), (CORAL, 'wrong')])
    return s


@page
def runs():
    s = S('result', 'Even its worst run, the small-model router beats the keyword rules',
          cond=[('Dot', f'one run, n = {TICKETS} tickets'), ('Tall mark', f'mean of {RUNS} runs'), ('Right team', 'higher is better ↑')],
          foot='The axis starts at 50%. The two model routers get the same prompt; all three get the same tickets.')
    x, w, lo, hi = 360, 700, 50, 100
    s.axis(x, w, lo, hi, 170, 570, range(lo, hi + 1, 10), '%')
    for i, k in enumerate(('rules', 'small', 'large')):
        y = 240 + i * 130
        s.t(L, y + 7, NAMES[k], 19, 600)
        s.dots(x, w, lo, hi, [100 * v / TICKETS for v in right[k]], y, SAGE if k == 'small' else SLATE2, r=9)
        s.t(RR, y + 11, share(k), 32, 700, SAGE if k == 'small' else INK, 'end')
    return s


@page
def stability():
    s = S('stable', 'Most tickets get the same outcome on every run of the small-model router',
          cond=[('Number', 'tickets'), ('Group', f'how many of the {RUNS} runs were right')],
          foot=f'With only {RUNS} runs, a ticket that is always right here may still miss on a later run.')
    parts = [(RUNS, SAGE, f'right in all {RUNS} runs'), (2, SLATE2, '2 runs'), (1, SLATE, '1 run'), (0, CORAL, 'never')]
    y, h = 220, 150
    s.stack(L, y, CW, h, [(len(by_hits[k]), c) for k, c, _ in parts], TICKETS)
    x = L
    for hits, _, label in parts:
        width = CW * len(by_hits[hits]) / TICKETS
        s.t(x + width / 2, y - 16, label, 17, 600, INK, 'middle')
        if hits < RUNS:
            for i, t in enumerate(by_hits[hits]):
                cx, cy = x + width / 2, y + h + 44 + i * 44
                if t == FOLLOWED:
                    ticket(s, cx - 28, cy - 21)
                else:
                    s.t(cx, cy, f'#{t}', 17, 400, SUB, 'middle')
        x += width
    s.t(L + CW * len(by_hits[RUNS]) / TICKETS, y + h + 44, 'Ticket ids of the rest →', 17, 400, SUB, 'end')
    both = len(set(by_hits[0]) & TWO_TOPIC)
    share = 'All' if both == len(by_hits[0]) else f'{both} of the'
    s.t(RR, y + h + 188, f'{share} {len(by_hits[0])} never-right tickets have two topics, page {ref("limits")}', 19, 500, CORAL, 'end')
    return s


@page
def money():
    points = round(100 * mean['large'] / TICKETS) - round(100 * mean['small'] / TICKETS)
    s = S('cost', f'The large-model router costs {num(cost["large"] / cost["small"])}x as much for {points} points more',
          status='estimate', foot=f'List price × {TOKENS_PER_TICKET:,} tokens a ticket.')
    s.weight = 'light'
    x, w, top = 400, 600, max(cost.values())
    s.t(x, 156, 'USD per 1,000 tickets ↓', 18, 400, SUB)
    for i, k in enumerate(('small', 'large')):
        y = 184 + i * 230
        end = x + w * cost[k] / top
        s.t(L, y + 70, NAMES[k], 26, 700)
        s.t(L, y + 112, f'{share(k)} right ↑', 26, 400, SUB)
        s.rect(x, y, end - x, 170, SAGE if k == 'small' else SLATE2, None, 1, 6)
        s.t(end + 24, y + 110, f'${cost[k]:.2f}', 68, 700)
    return s


@page
def limits():
    s = S('limits', 'Every router fails most tickets that are about two topics',
          cond=[('Share', 'sent to the right team ↑'), ('Square', 'one ticket in one run')],
          foot='Dashed cells: the test set holds no such ticket, so nothing is known about them.')
    cols, cw, ch = [(330, 'rules'), (630, 'small'), (930, 'large')], 286, 92
    for x, k in cols:
        s.t(x + cw / 2, 164, NAMES[k], 17, 700 if k == 'small' else 500, INK, 'middle')
    for i, (label, two_topic) in enumerate((('One topic', False), ('Two topics', True), ('Not in English', None), ('Screenshot only', None))):
        y = 186 + i * (ch + 16)
        if two_topic is None:
            s.t(L, y + ch / 2 + 7, label, 19, 600)
            s.rect(cols[0][0], y, RR - cols[0][0], ch, 'none', SLATE2, 1.4, 6, '5 5')
            s.tc(cols[0][0], y, RR - cols[0][0], ch, 'not measured', 17, 400, SUB)
            continue
        count = len(TWO_TOPIC) if two_topic else TICKETS - len(TWO_TOPIC)
        s.two(L, y + 42, label, f'{count} tickets × {RUNS} runs', 19)
        for x, k in cols:
            ok, total = by_kind(k, two_topic)
            bad = ok * 2 < total
            s.rect(x, y, cw, ch, PANEL, None, 1, 6)
            s.t(x + 20, y + 57, f'{ok / total:.0%}', 32, 700, CORAL if bad else INK)
            if not two_topic:
                s.hbar(x + 110, y + 38, cw - 130, 16, ok / total, SAGE if k == 'small' else SLATE2)
                continue
            for col, ticket_id in enumerate(sorted(TWO_TOPIC)):   # few tickets: show each one, a row per run
                for run in range(RUNS):
                    s.sq(x + 122 + col * 20, y + 18 + run * 20, 1, CORAL if ticket_id in WRONG[k][run] else SAGE, 16, 4)
    return s


@page
def change():
    s = S('change', 'Proposal: a person takes two-topic tickets, the small-model router all others',
          cond=[('Width', f'share of the {TICKETS} tickets'), ('Share', 'sent to the right team ↑')],
          foot='Not tested yet: how to tell a two-topic ticket apart before it is routed.')
    one, two = ({k: '{:.0%}'.format((lambda ok, total: ok / total)(*by_kind(k, kind))) for k in ('rules', 'small')} for kind in (False, True))
    x, split = 210, (RR - 210) * (1 - len(TWO_TOPIC) / TICKETS)
    s.t(x, 178, 'One topic', 18, 400, SUB)
    s.t(x + split, 178, 'Two topics', 18, 400, SUB)
    for y, name, left, right_ in ((198, 'Today', (NAMES['rules'], one['rules'], SLATE2, INK), ('Rules', two['rules'], SLATE2, INK)),
                                  (408, 'Proposal', (NAMES['small'], one['small'], SAGE, BG), ('A person', 'not measured', 'none', INK))):
        s.t(L, y + 84, name, 26, 700)
        for bx, w, (who, value, fill, ink) in ((x, split - 6, left), (x + split, RR - x - split, right_)):
            s.rect(bx, y, w, 150, fill, SLATE2 if fill == 'none' else None, 1.4, 8)
            s.t(bx + 22, y + 60, who, 24, 700, ink)
            s.t(bx + 22, y + 112, value, 40 if value.endswith('%') else 20, 700, ink)
    return s
