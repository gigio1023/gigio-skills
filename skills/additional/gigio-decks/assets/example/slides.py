"""Example deck: a support-ticket router on 600 tickets, 5 runs. Every ticket, system and price is invented.

One page per layout of the kit, in the order of the argument in POINT: brief cover, index, overview figure of the test, split
with two charts, line chart with a callout, table, before and after, system diagram, decision.

Copy this file into a new deck folder, replace the data block and the pages, then run scripts/build.py on the folder.
"""
import slidekit as K
from slidekit import ACCENT, ALERT, BG, GRAPHITE, SLATE2, SUB, S, legible, page, ref

TITLE = 'Support-ticket router, example deck'
PDF = 'router-example.pdf'
LANG = 'en'

# ---- the argument: settled before any page, checked by the build ------------------------------------
POINT = dict(
    asked='Can something replace the keyword rules that route support tickets?',
    answer='A small model can replace the keyword rules that route support tickets',
    opening=['cover', 'index', 'overview'],
    because=[('It sends more tickets to the right team in every run, at a low cost', ['accuracy', 'examples']),
             ('It is ahead in every ticket group, and most of its misses are of one kind', ['groups'])],
    so='Switch to the small model now, then send two-topic tickets to people once they can be detected',
    closing=['change', 'system', 'decision'],
)

# ---- data: the only place where a number is typed --------------------------------------------------
# invented systems; a real deck gives the exact model name and version here
RULES, SMALL, LARGE = 'Keyword rules', 'Small-model router', 'Large-model router'
TICKETS, RUNS = 600, 5
RIGHT = {RULES: [325] * RUNS, SMALL: [480, 504, 492, 511, 497], LARGE: [508, 520, 500, 526, 515]}   # right tickets per run
GROUPS = [  # tickets in the group and right answers over all runs, per router
    ('Topics in the ticket', [('One topic', 510, 1589, 2325, 2371), ('Two topics', 90, 36, 159, 198)]),
    ('Language', [('English', 530, 1590, 2263, 2323), ('Other language', 70, 35, 221, 246)]),
    ('Team', [('Billing', 205, 619, 905, 924), ('Login', 170, 459, 695, 731), ('Shipping', 130, 364, 559, 579), ('Account', 95, 183, 325, 335)]),
]
EXAMPLES = [0, 1, 2, 4, 8, 16, 32]                       # labeled examples per team in the prompt
CURVE = {SMALL: [65.8, 70.4, 75.1, 79.6, 82.8, 83.3, 83.5], LARGE: [74.1, 78.0, 81.2, 83.9, 85.6, 86.0, 86.1]}
SPREAD = {SMALL: [(62.9, 68.6), (67.3, 73.2), (72.2, 77.8), (76.7, 82.0), (80.0, 85.2), (80.6, 85.6), (80.9, 85.7)],   # lowest and highest run
          LARGE: [(71.8, 76.3), (75.7, 80.2), (78.8, 83.4), (81.6, 86.1), (83.3, 87.7), (83.8, 88.0), (83.9, 88.2)]}
TOKENS = 1600                                            # input tokens per ticket, at the chosen number of examples; the answer is one word
USD_PER_M_TOKENS = {RULES: 0.0, SMALL: 0.25, LARGE: 1.80}
CHOSEN = 8
TEAMS = ('Billing', 'Login', 'Shipping', 'Account')
PROMPT = {'teams': 340, 'examples': 1040, 'ticket': 220}  # tokens of each part of the prompt
KEYWORDS = 312                                           # entries in the keyword list

# ---- derived ---------------------------------------------------------------------------------------
share = {k: [100 * v / TICKETS for v in runs] for k, runs in RIGHT.items()}
mean = {k: sum(v) / len(v) for k, v in share.items()}
cost = {k: v * TOKENS * 1000 / 1e6 for k, v in USD_PER_M_TOKENS.items()}      # USD per 1,000 tickets
times = cost[LARGE] / cost[SMALL]
part = {name: [100 * v / (count * RUNS) for v in right] + [count] for _, rows in GROUPS for name, count, *right in rows}
one, two = part['One topic'], part['Two topics']
at = lambda name, examples: CURVE[name][EXAMPLES.index(examples)]
gain = round(mean[LARGE]) - round(mean[SMALL])
ahead = round(mean[SMALL]) - round(mean[RULES])
worst = min(share[SMALL]) - max(share[RULES])            # lead over the rules in the lowest run
missing = {k: 100 - round(v) for k, v in mean.items()}    # tickets of 100 that do not reach the right team
least = min(round(part[name][1]) - round(part[name][0]) for _, rows in GROUPS for name, *_ in rows)      # smallest lead over the rules in any group
missed = {name: 100 * (count * RUNS - small) / (TICKETS * RUNS - sum(RIGHT[SMALL])) for _, rows in GROUPS for name, count, _, small, _ in rows}   # share of the small model's misses
pct = '{:.0f}%'.format
assert sum(PROMPT.values()) == TOKENS
for _, rows in GROUPS:                                   # each grouping covers every ticket and every answer
    assert sum(r[1] for r in rows) == TICKETS and [sum(r[i] for r in rows) for i in (2, 3, 4)] == [sum(v) for v in RIGHT.values()]
for k in CURVE:                                          # the curve and its range pass through the runs of the other pages
    assert at(k, CHOSEN) == round(mean[k], 1) and SPREAD[k][EXAMPLES.index(CHOSEN)] == (round(min(share[k]), 1), round(max(share[k]), 1))

K.CONF['sections'] = {k: f'{v}, invented data' for k, v in dict(
    cover='Ticket routing', index='Contents', overview='How the test works', accuracy='Accuracy and cost', examples='Prompt size',
    groups='Where it fails', change='What changes', system='Where it runs', decision='Proposal').items()}
COLOR = {RULES: SLATE2, SMALL: ACCENT, LARGE: GRAPHITE}


# ---- pages -----------------------------------------------------------------------------------------
@page
def cover():
    return S.cover(
        'cover', POINT['answer'],
        research=f'{TICKETS} past support tickets, routed {RUNS} times each by the keyword rules, a small model and a large model',
        purpose=f'Find a replacement for the keyword rules, which miss the right team for {missing[RULES]}% of the tickets',
        findings=[('Ahead of the rules in every run', f'{pct(mean[SMALL])} of the tickets reach the right team, {pct(mean[RULES])} with the rules', f'p. {ref("accuracy")}'),
                  ('Accuracy levels off at eight examples per team', f'Chosen on the same tickets, so {pct(mean[SMALL])} may be optimistic', f'p. {ref("examples")}'),
                  ('Two topics in one ticket stay unsolved', f'{pct(100 * two[3] / TICKETS)} of the tickets, {pct(missed["Two topics"])} of the misses', f'p. {ref("groups")}')],
        foot='Invented example: the models have no names')


@page
def index():
    return S.index(
        'index', 'Test and proposal in four parts',
        [('How the test works', 'One ticket through all three routers, and what counts as right', f'p. {ref("overview")}'),
         ('Accuracy and cost', 'Lead over the keyword rules, price per ticket, size of the prompt', f'p. {ref("accuracy", "examples")}'),
         ('Where it fails', f'{sum(len(rows) for _, rows in GROUPS)} ticket groups by topic, language and team', f'p. {ref("groups")}', ('Limit', ALERT)),
         ('The switch', 'Work of the support team, path of a ticket, next steps', f'p. {ref("change", "decision")}', 'Decision')])


@page
def overview():
    s = S('overview', 'One ticket through the test', cond='A router is right when it names the team that the support lead had set before the test',
          foot='Ticket counts and the parts of the prompt are drawn to scale')
    s.weight = 'heavy'
    left, middle, right = s.stage.cols([214, 594, 240], 60)
    upper, lower = middle.rows([130, 340], 24)
    tickets = s.panel(*left, f'{TICKETS} past tickets', badge='A')
    rules = s.panel(*upper, 'Keyword rules', 'today', badge='B')
    models = s.panel(*lower, 'Model routers', 'one call per ticket', 'accent', 'C')
    result = s.panel(*right, 'Sent to the right team', f'all tickets, {RUNS} runs', badge='D')

    # A: what goes in, and the label that decides what is right
    topics = s.token_strip(tickets.x, tickets.y + 8, tickets.w, 34, [(f'One topic: {one[3]}', one[3], 'neutral'), (f'{two[3]}', two[3], 'alert')])
    s.bracket(topics[1].x, topics[1].x2, topics[1].y2 + 4, 'two\ntopics', ALERT)
    top, width = tickets.y + 142, tickets.w - 10
    for k in (2, 1):                                     # the pile under the ticket that the figure follows
        s.rect(tickets.x + 5 * k, top - 5 * k, width, 100, BG, SLATE2, 1.25, 3, role='mark')
    card = s.node(tickets.x, top, width, 100, 'Ticket 217', '“I was charged\ntwice for May.”')
    s.t(tickets.x, card.y2 + 54, 'Right team', 15, 600)
    s.pill(tickets.x2, card.y2 + 54, 'Billing', GRAPHITE, solid=True, a='end')
    s.para(tickets.x, card.y2 + 82, tickets.w, 'one topic, label hidden\nfrom the routers', 14)

    # B: the rules look for a word
    words = s.token_strip(rules.x, rules.y + 26, rules.w, 36, [
        ('invoice', 1, 'neutral'), ('refund', 1, 'neutral'), ('charged', 1, COLOR[RULES]), ('password', 1, 'neutral'), (f'{KEYWORDS - 4} more', 1.3, 'neutral')])
    s.bracket(words[2].x, words[2].x2, words[2].y - 4, 'first match decides', up=True, h=6)

    # C: both models read one prompt
    parts = s.token_strip(models.x, models.y + 36, models.w, 50, [
        (f'{len(TEAMS)} teams', PROMPT['teams'], 'neutral', 'descriptions'),
        (f'{len(TEAMS) * CHOSEN} labeled examples', PROMPT['examples'], 'neutral', f'{CHOSEN} per team'),
        ('Ticket', PROMPT['ticket'], 'accent', '217')])
    s.bracket(parts[0].x, parts[2].x2, parts[0].y - 5, f'same prompt for both, {TOKENS:,} input tokens', up=True)
    whole = s.bracket(parts[0].x, parts[2].x2, parts[0].y2 + 5)
    small = s.node(models.x2 - 236, whole.y2 + 28, 236, 54, 'Small model', 'proposed', tone='solid')
    large = s.node(models.x2 - 236, small.y2 + 22, 236, 54, 'Large model', f'{times:.1f} times the cost')
    for model in (small, large):
        s.route([whole.bottom, (whole.bottom[0], model.left[1]), model.left])
    s.t(models.x, small.left[1] + 5, 'Answer', 15, 600)
    s.t(models.x, small.left[1] + 27, f'one of the {len(TEAMS)} team names', 14, fill=SUB)

    # the ticket goes in from the left, a team name comes out to the right, and D counts the right ones
    for target in (words[0], parts[0]):
        s.arrow(left.x2, target.left[1], middle.x, target.left[1], label='text')
    for name, start, y, note in ((RULES, middle.x2, words[0].left[1], 'today'), (SMALL, small.x2, small.left[1], f'+{ahead} points'),
                                 (LARGE, large.x2, large.left[1], f'+{ahead + gain} points')):
        color = COLOR[name]
        s.arrow(start, y, right.x, y, ACCENT if name == SMALL else GRAPHITE, 2 if name == SMALL else 1.6)
        s.edge_label(middle.x2, y, right.x, y, 'Billing')
        s.t(result.x, y + 7, pct(mean[name]), 26, 700, legible(color), ls=-.02)
        s.pill(result.x2, y + 5, note, color, a='end')
        s.hbar(result.x, y + 18, result.w, 7, mean[name] / 100, color)
    return s


@page
def accuracy():
    s = S.split(
        'accuracy', 'Small-model router beats keyword rules in every run',
        takeaways=[(f'{ahead} points ahead on average', f'Of 100 tickets, {missing[SMALL]} still miss the right team, against {missing[RULES]} today.'),
                   (f'Large model: {gain} more points', f'The runs of the two models overlap, and each ticket costs {times:.1f} times as much.')],
        metric=(f'+{worst:.0f}', 'points over keyword rules in the lowest of five runs'),
        cond=f'{TICKETS} tickets, {RUNS} runs per router; the rules give the same answers in every run',
        foot=f'Cost: list price × {TOKENS:,} input tokens per ticket. Accuracy axis starts at 50%')
    top, low = s.stage.rows([1.45, 1], 34)
    s.caption(top.x, top.y + 12, 'Sent to the right team', 'dot = one run, tick = mean')
    s.dot_plot(top.x, top.y + 30, top.w, top.h - 30, [(k, [(share[k], COLOR[k])]) for k in share], 50, 100, fmt='{:.0f}%', label_w=172)
    s.caption(low.x, low.y + 12, 'Cost per 1,000 tickets', 'USD for model calls')
    s.bars(low.x, low.y + 30, low.w, low.h - 30, [(k, cost[k], COLOR[k]) for k in cost], 3, ticks=(), fmt='${:.2f}', label_w=172, thick=24)
    return s


@page
def examples():
    s = S('examples', 'Accuracy levels off at eight examples per team',
          cond=f'{TICKETS} tickets, mean of {RUNS} runs. The number of examples was chosen on these tickets, so {pct(at(SMALL, CHOSEN))} may be optimistic',
          foot='Accuracy axis starts at 50%. The examples come from tickets outside the test')
    x, y, w, h = s.stage
    steps = range(len(EXAMPLES))
    chart = s.line_chart(
        x, y, w, h - 4,
        [dict(name=SMALL, pts=list(zip(steps, CURVE[SMALL])), band=SPREAD[SMALL], label=f'{SMALL}\n{CURVE[SMALL][-1]:.1f}%'),
         dict(name=LARGE, pts=list(zip(steps, CURVE[LARGE])), band=SPREAD[LARGE], label=f'{LARGE}\n{CURVE[LARGE][-1]:.1f}%'),
         dict(name=RULES, pts=[(i, mean[RULES]) for i in steps], color=SLATE2, dash='6 5', dots=False, label=f'{RULES}\n{mean[RULES]:.1f}%, no prompt')],
        x_ticks=[(i, str(v)) for i, v in enumerate(EXAMPLES)], y_range=(50, 90), y_ticks=range(50, 91, 10), fmt='{:.0f}%',
        x_label='Labeled examples per team in the prompt', y_label='Sent to the right team', marks=[(EXAMPLES.index(CHOSEN), f'used here: {CHOSEN} examples, {at(SMALL, CHOSEN):.1f}%')])
    most = EXAMPLES[-1]
    s.t(chart.px(1) + 14, chart.py(64.6), 'shaded: lowest to highest run', 14, 400, SUB)
    s.callout(chart.px(steps[-1]) + 7, chart.py(76.6), chart.px(steps[-1]), chart.py(at(SMALL, most)),
              f'{most} examples: +{at(SMALL, most) - at(SMALL, CHOSEN):.1f} points\nfor {most // CHOSEN} times as many examples', a='end', dot=False)
    return s


@page
def groups():
    rows = []
    for name, lines in GROUPS:
        rows.append(name)
        for label, count, *_ in lines:
            r, m, g, _ = part[label]
            right = [(pct(v), {'fill': ALERT, 'w': 700} if v < 50 else {}) for v in (r, m, g)]
            rows.append([label, f'{count}', *right, f'+{round(m) - round(r)}', pct(missed[label])])
    return S.booktabs(
        'groups', 'Every router misses most two-topic tickets',
        ['Ticket group', 'Tickets', 'Keyword rules', 'Small model', 'Large model', 'Small vs. rules\npoints', 'Share of all misses\nsmall model'], rows, focal=1,
        cond=f'Share sent to the right team over {RUNS} runs; red: wrong more often than right',
        foot='Two topics: the ticket needs two teams, and the right one is the team that must act first')


@page
def change():
    return S.compare(
        'change', f'{KEYWORDS} keywords become {len(TEAMS)} team descriptions with {CHOSEN} examples each', 'Today: keyword rules', 'Proposed: small-model router',
        [('Upkeep', 'work for the support lead', [
            ('Keyword list edited by hand', 'Examples reviewed once a month'),
            ('New product name needs a new rule', 'New example replaces an old one')]),
         ('Choosing the team', 'for every new ticket', [
             ('First matching keyword decides', 'Model reads the whole ticket'),
             ('Choice not recorded', 'Prompt and answer logged')]),
         ('When it goes wrong', 'no team, or a bad change', [
             ('No match: ticket waits in a shared inbox', 'No valid team: ticket goes to a support agent'),
             ('Old list restored from backup', 'One switch back to the keyword rules')])],
        cond='Work of the support team before and after the switch', foot='Unchanged: a team forwards a wrong ticket by hand')


@page
def system():
    s = S('system', 'Path of a ticket after the switch', cond='Ticket 217 again: names and card numbers are removed before its text leaves our network',
          foot=f'Prompt: {len(TEAMS)} team descriptions with {CHOSEN} examples each, as in the test')
    s.weight = 'heavy'
    outside, service, platform = s.stage.rows(3, 26)
    lanes = [s.zone(*outside, 'Model provider', dashed=True, note='outside our network', lane=176),
             s.zone(*service, 'Router service', tone='accent', note='new, logs each prompt and answer', lane=176),
             s.zone(*platform, 'Support platform', note='unchanged', lane=176)]
    place = lambda lane, column, *text, **look: s.node(lanes[lane].x + column * 257, lanes[lane].y + lanes[lane].h / 2 - 34, 180, 68, *text, **look)
    model = place(0, 1, 'Small model', 'one call per ticket', tone='solid')
    clean = place(1, 0, 'Remove personal data', 'names, card numbers', size=15.5)
    prompt = place(1, 1, 'Build prompt', 'teams and examples')
    check = place(1, 2, 'Check answer', f'one of {len(TEAMS)} team names')
    intake = place(2, 0, 'Ticket intake', 'email, web form')
    queue = place(2, 2, 'Team queue', 'here: Billing')
    person = place(2, 3, 'Support agent', 'a person picks the team')
    s.route([intake.top, clean.bottom], label='raw text')
    s.route([clean.right, prompt.left], label='clean text')
    s.route([prompt.top, model.bottom], label=f'{TOKENS:,} input tokens')
    s.route([model.right, (check.top[0], model.right[1]), check.top], ACCENT, 2, label='“Billing”', at=0)
    s.route([check.bottom, queue.top], ACCENT, 2, label='valid team name')
    s.route([check.right, (person.top[0], check.right[1]), person.top], label='any other answer', at=0)
    return s


@page
def decision():
    return S.message(
        'decision', 'Switch now, then build a detector for two-topic tickets',
        [('Replace the keyword rules with the small model', [
            f'Ahead of the rules in every ticket group, by {least} points or more',
            f'Large model not worth it yet: {gain} points more for {times:.1f} times the cost'], 'Ready'),
         ('Send two-topic tickets to a support agent', [
             f'{pct(two[1])} right with the small model, {pct(two[2])} with the large one',
             'Needs a detector for two topics, which is not built yet'], ('Blocked', ALERT)),
         ('Repeat the test on new tickets', [
             f'Examples per team chosen on these {TICKETS} tickets, so {pct(mean[SMALL])} may drop',
             'Human accuracy not measured yet, so no human baseline'], ('Open', SUB))],
        foot='Proposal of the support team. The support lead approves it and sets the date')
