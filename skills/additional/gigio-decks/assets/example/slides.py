"""Example deck: a support-ticket router on 40 tickets, 3 runs. Every ticket, system and price is invented.

Page weights in order: standard, standard, heavy, light, standard, standard, light, standard.

Copy this file into a new deck folder, replace the data block and the pages, then run scripts/build.py on the folder.
"""
import slidekit as K
from slidekit import BG, CORAL, CW, INK, L, LINE, PANEL, RR, SAGE, SLATE, SLATE2, SUB, S, page, ref

TITLE = 'Support-ticket router, example deck'
PDF = 'router-example.pdf'
LANG = 'en'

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
RETRIES = [0, 0, 0]                                      # answers the check sent back, per run
SHOWN_RUN = 3                                            # the run whose counts the system page shows
TOKENS_PER_TICKET = 1600
USD_PER_M_TOKENS = {'rules': 0.0, 'small': 0.25, 'large': 1.80}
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


def num(v):
    return f'{v:.1f}'.removesuffix('.0')


K.CONF['sections'] = {k: f'{v}, invented data' for k, v in dict(
    cover='Overview', summary='Summary', system='What was tested', count='Counting', result='Result',
    stable='Stability', cost='Cost', limits='Limits').items()}
K.CONF['status'] = {'estimate': ('estimate', SUB)}


def ticket(s, x, y, w=56, h=30):
    """The followed ticket: the same shape and label on every page that shows it."""
    r, mid = 4.5, y + h / 2
    s.path(f'M{x} {y} L{x + w} {y} L{x + w} {mid - r} A{r} {r} 0 0 0 {x + w} {mid + r} L{x + w} {y + h} '
           f'L{x} {y + h} L{x} {mid + r} A{r} {r} 0 0 0 {x} {mid - r} Z', PANEL, INK, 1.6)
    s.tc(x, y, w, h, f'#{FOLLOWED}', 15.4, 700)


# ---- pages -----------------------------------------------------------------------------------------
@page
def cover():
    s = S('cover', f'A small-model router sends {num(mean["small"])} of {TICKETS} tickets to the right team',
          cond=[('Test set', f'{TICKETS} written tickets, 4 teams'), ('Runs', f'{RUNS} per system')])
    x, w = 300, 560
    s.t(L, 168, f'Tickets sent to the right team, mean of {RUNS} runs, of {TICKETS} ↑', 15.5, 400, SUB)
    for i, k in enumerate(('rules', 'small', 'large')):
        y = 208 + i * 92
        s.t(L, y + 31, NAMES[k], 18, 700 if k == 'small' else 500, INK)
        s.rect(x, y, w * mean[k] / TICKETS, 48, SAGE if k == 'small' else SLATE2, None, 1, 4)
        s.t(x + w * mean[k] / TICKETS + 14, y + 33, num(mean[k]), 24, 700)
    hits = sum(FOLLOWED not in w_ for w_ in WRONG['small'])
    ticket(s, 1000, 262, 96, 46)
    s.t(1048, 340, 'billing and password', 17, 500, INK, 'middle')
    s.t(1048, 368, f'right in {hits} of {RUNS} runs', 17, 500, INK, 'middle')
    s.t(1048, 396, f'followed on page {ref("case")}', 15.4, 400, SUB, 'middle')
    s.line(L, 494, RR, 494, LINE)
    two_right, two_all = by_kind('small', True)
    for i, (value, label, colour) in enumerate((
            (f'${cost["small"]:.2f}', 'per 1,000 tickets, estimate', INK),
            (f'{len(by_hits[RUNS])}/{TICKETS}', f'right in all {RUNS} runs', SAGE),
            (f'{two_right}/{two_all}', f'right on {len(TWO_TOPIC)} two-topic tickets × {RUNS} runs', CORAL))):
        cx = L + i * CW / 3
        s.t(cx, 586, value, 56, 700, colour)
        s.t(cx, 624, label, 17, 400, SUB)
    return s


@page
def summary():
    two_right, two_all = by_kind('small', True)
    one_right, one_all = by_kind('small', False)
    s = S('summary', f'Small-model router beats keyword rules by {num(mean["small"] - mean["rules"])} of {TICKETS} tickets '
                     'but misses most two-topic ones')
    s.table(150, [(L, 'Question', 'start'), (440, 'Compared with', 'start'), (700, 'Result', 'start'), (RR, 'Page', 'end')], [
        ['Beats keyword rules?', 'Keyword rules',
         (f'{num(mean["small"])} vs {num(mean["rules"])} of {TICKETS}', dict(fill=SAGE, w=700)), ref('runs')],
        ['Same on a rerun?', f'Its own {RUNS} runs',
         (f'{len(by_hits[RUNS])} of {TICKETS} always right', dict(w=600)), ref('stability')],
        ['Larger model worth it?', 'Large-model router',
         (f'+{num(mean["large"] - mean["small"])} tickets, {num(cost["large"] / cost["small"])}x cost, estimate', dict(w=600)), ref('money')],
        ['Which tickets fail?', 'One-topic tickets',
         (f'two topics {two_right}/{two_all} ({two_right / two_all:.0%}), one {one_right}/{one_all} ({one_right / one_all:.0%})', dict(fill=CORAL, w=700)), ref('limits')],
        ['Other languages?', ('nothing yet', dict(fill=SUB)), ('not measured', dict(fill=SUB)), ref('limits')],
    ], rh=92, size=19)
    return s


@page
def system():
    hits, total = right['small'][SHOWN_RUN - 1], TICKETS
    s = S('system', 'The small-model router is one model call between a clean-up and an answer check',
          cond=[('Counts', f'run {SHOWN_RUN} of {RUNS}'), ('Item', 'one support ticket')],
          foot='Left out of the test: the person who moves a wrong ticket to the right team.')
    s.weight = 'heavy'
    # main path: five stages, the model in the middle and largest
    stages = [(64, 180, 'Intake', ('email and web form', f'{total} written tickets')),
              (296, 180, 'Clean-up', ('drops signature', 'and quoted reply')),
              (528, 224, 'Small-model router', ('one call per ticket', f'{TOKENS_PER_TICKET:,} tokens each')),
              (804, 180, 'Answer check', (f'one of {len(TEAMS)} team names', 'else one retry')),
              (1036, 180, 'Team queues', (', '.join(TEAMS[:2]), ', '.join(TEAMS[2:])))]
    for i, (x, w, name, detail) in enumerate(stages):
        focal = name == NAMES['small']
        top, h = (236, 132) if focal else (252, 100)
        s.rect(x, top, w, h, SAGE if focal else PANEL, None if focal else LINE, 1.4, 10)
        s.tc(x, top, w, h, name.replace(' router', '\nrouter'), 24 if focal else 19, 700, BG if focal else INK)
        for j, line in enumerate(detail):
            s.t(x + w / 2, 400 + j * 24, line, 15.4, 400, SUB, 'middle')
        if i:
            px, pw = stages[i - 1][0], stages[i - 1][1]
            s.arrow(px + pw + 4, 302, x - 4, 302, INK, 2)
            s.t((px + pw + x) / 2, 292, str(total), 17, 700, INK, 'middle')
    # side parts: what feeds the model, what the run writes down, and the retry that never fired
    s.route([(804 + 90, 252), (804 + 90, 196), (640, 196), (640, 232)], SLATE2, 2, dash='6 5')
    s.t(767, 184, f'{RETRIES[SHOWN_RUN - 1]} retried', 17, 600, INK, 'middle')
    for x, w, name, detail in ((520, 240, 'Team descriptions', f'{len(TEAMS)} teams, two lines each'),
                               (794, 200, 'Run log', 'ticket, answer, tokens')):
        s.rect(x, 504, w, 76, 'none', SLATE2, 1.4, 10)
        s.t(x + w / 2, 534, name, 18, 700, INK, 'middle')
        s.t(x + w / 2, 562, detail, 15.4, 400, SUB, 'middle')
    s.arrow(640, 500, 640, 450, INK, 2)
    s.arrow(894, 450, 894, 500, INK, 2)
    s.t(1126, 548, f'{hits} right', 40, 700, SAGE, 'middle')
    s.t(1126, 588, f'{total - hits} wrong team', 24, 700, CORAL, 'middle')
    s.t(RR, 634, f'Scores: page {ref("runs")}', 15.4, 400, SUB, 'end')
    return s


@page
def case():
    hits = sum(FOLLOWED not in w for w in WRONG['small'])
    s = S('count', f'Ticket #{FOLLOWED} counts as right in {hits} of the small-model router’s {RUNS} runs',
          cond=[('One square', 'one ticket')])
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
        s.t(RR, y + 52, f'{right["small"][run]}/{TICKETS}', 40, 700, INK, 'end')
    s.key(x0, 652, [(SAGE, 'right'), (CORAL, 'wrong')])
    return s


@page
def runs():
    s = S('result', f'Over {RUNS} runs the small-model router averages {num(mean["small"])} of {TICKETS}, keyword rules {num(mean["rules"])}',
          cond=[('Dot', f'one run of {TICKETS} tickets'), ('Tall mark', f'mean of {RUNS} runs'), ('Right tickets', 'higher is better ↑')],
          foot='The axis starts at 20. Both routers get the same prompt and the same tickets.')
    x, w, lo, hi = 360, 720, 20, TICKETS
    s.axis(x, w, lo, hi, 170, 570, range(lo, hi + 1, 5))
    for i, k in enumerate(('rules', 'small', 'large')):
        y = 240 + i * 130
        s.t(L, y + 7, NAMES[k], 19, 600)
        s.dots(x, w, lo, hi, right[k], y, SAGE if k == 'small' else SLATE2, r=9)
        s.t(RR, y + 9, num(mean[k]), 28, 700, SAGE if k == 'small' else INK, 'end')
    return s


@page
def stability():
    s = S('stable', f'{len(by_hits[RUNS])} of {TICKETS} tickets are right in all {RUNS} runs; {len(by_hits[0])} are wrong every time',
          cond=[('System', 'small-model router'), ('Counted', f'for each ticket, runs that were right out of {RUNS}')],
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
    s = S('cost', f'The large-model router costs {num(cost["large"] / cost["small"])}x as much for '
                  f'{num(mean["large"] - mean["small"])} more right tickets in {TICKETS}',
          status='estimate', foot=f'List price × {TOKENS_PER_TICKET:,} tokens a ticket.')
    s.weight = 'light'
    x, w, top = 400, 600, max(cost.values())
    s.t(x, 156, 'USD per 1,000 tickets ↓', 18, 400, SUB)
    for i, k in enumerate(('small', 'large')):
        y = 184 + i * 230
        end = x + w * cost[k] / top
        s.t(L, y + 70, NAMES[k], 26, 700)
        s.t(L, y + 112, f'{num(mean[k])} right ↑', 26, 400, SUB)
        s.rect(x, y, end - x, 170, SAGE if k == 'small' else SLATE2, None, 1, 6)
        s.t(end + 24, y + 110, f'${cost[k]:.2f}', 68, 700)
    return s


@page
def limits():
    two_right, two_all = by_kind('small', True)
    s = S('limits', f'On two-topic tickets the small-model router is right {two_right} times in {two_all}',
          cond=[('Counted', 'one ticket in one run'), ('Set', f'{TICKETS - len(TWO_TOPIC)} one-topic, {len(TWO_TOPIC)} two-topic'),
                ('Share right', 'higher is better ↑')],
          foot='Dashed cells: the test set holds no such ticket, so nothing is known about them.')
    cols, cw, ch = [(330, 'rules'), (630, 'small'), (930, 'large')], 286, 92
    for x, k in cols:
        s.t(x + cw / 2, 164, NAMES[k], 17, 700 if k == 'small' else 500, INK, 'middle')
    for i, (label, two_topic) in enumerate((('One topic', False), ('Two topics', True), ('Not in English', None), ('Screenshot only', None))):
        y = 186 + i * (ch + 16)
        s.t(L, y + ch / 2 + 7, label, 19, 600)
        if two_topic:
            ticket(s, 224, y + ch / 2 - 15)
        if two_topic is None:
            s.rect(cols[0][0], y, RR - cols[0][0], ch, 'none', SLATE2, 1.4, 6, '5 5')
            s.tc(cols[0][0], y, RR - cols[0][0], ch, 'not measured', 17, 400, SUB)
            continue
        for x, k in cols:
            ok, total = by_kind(k, two_topic)
            bad = ok * 2 < total
            s.rect(x, y, cw, ch, PANEL, None, 1, 6)
            s.t(x + 20, y + 49, f'{ok / total:.0%}', 32, 700, CORAL if bad else INK)
            s.t(x + cw - 20, y + 49, f'{ok}/{total}', 17, 400, SUB, 'end')
            s.hbar(x + 20, y + 66, cw - 40, 10, ok / total, CORAL if bad else SAGE if k == 'small' else SLATE2)
    return s
