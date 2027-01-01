#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==13.0.0", "playwright==1.66.1", "pymupdf==1.28.2"]
# ///
"""Build a deck folder: run slides.py, check it, render a vector PDF and preview images.

    uv run --no-project scripts/build.py <deck dir>

Reads <deck dir>/slides.py. Writes into the same folder:

    <slides.PDF>            the deck
    report.html             the pages as inline SVG with embedded fonts
    figures/NN.svg          one file per page
    page_previews/NN.png    one image per page
    contact_NN.png          up to eight pages on one sheet
    audit/text.txt          file name, title and text read back from the PDF, for a word search
    audit/outline.txt       the argument in POINT with every page title under its reason

Page images from an earlier build are removed first. Exit 0 only when every check passes, 1 on a deck problem or layout issue, 2 on missing setup.
"""
import argparse
import base64
import importlib.util
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the package and the deck folder free of __pycache__
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pymupdf  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402
from playwright.sync_api import Error as PlaywrightError, sync_playwright  # noqa: E402

import slidekit as K  # noqa: E402

# ---- limits. House values calibrated on decks their readers accepted or rejected, not research findings --------------
LIMITS = {             # weight: (characters on the page as counted by load(), long lines outside the text a layout placed)
    'cover': (520, 2),
    'index': (440, 2),
    'message': (420, 0),
    'light': (240, 2),
    'standard': (480, 4),
    'split': (520, 4),
    'heavy': (600, 6),
    'reference': (None, None),
}
LATIN = 2 / 3          # a Latin letter counts this much of a Korean syllable or digit, because the same content takes more letters
LONG_LINE = 28         # a label longer than this counts as a long line
MAX_PLAIN = 3          # lines on one page that may end as a short plain sentence in -다
SLASHED = re.compile(r'(?<![\w/.:-])(\d{1,5}) ?/ ?(\d{1,5})(?![/A-Za-z\d-]|\.\d)')  # 7/21, not a path, version or 24/7
CHATTY = re.compile(r'(?:니다|[어아해예에세네데]요|죠)[.!?]?$')                          # spoken or polite Korean endings
PLAIN = re.compile(r'[가-힣](?<![보마])다[.!?]?$')                                     # a plain sentence; 보다 and 마다 are particles
PARAGRAPH = re.compile(r'[가-힣]다\.\s+\S')                                           # one sentence after another
PARTICLE = re.compile(r'[가-힣A-Za-z0-9)](?:은|는|이|가|을|를|에|에서|에게|로|으로|와|과|도)\s')  # a word that marks a clause
NOUNS_IN_M = ('이름', '흐름', '사람', '다음', '처음', '그림', '게임', '책임', '결함', '시스템', '프로그램', '알고리즘', '마음', '모음', '묶음', '플랫폼', '팀', '폼', '봄', '힘', '험', '점')
SPEAKS = ('cover', 'split', 'message')   # pages that say in words what their evidence means
STARTS = (*SPEAKS, 'index')              # pages after which a run of figures is counted anew; an index has words, but none on the evidence
MAX_SILENT = 4         # figure pages in a row without such words; more gives a note
TITLES_FROM = 4        # body pages after the first, before the share of sentence titles is checked
PACED_FROM = 8         # body pages from which the mix of weights is checked
BODY_PER_MESSAGE = 3   # at most one message page in this many body pages
BODY_PER_HEAVY = 5     # about one heavy page in this many body pages, rounded
MAX_REASONS = 4        # reasons that hold up the answer in POINT
FULL, FULL_FROM = .88, 4   # share of its characters from which a page is full; body pages from which full pages are counted

CELL = 32              # px: a cell with any ink counts as used, so the space between text lines is not "empty"
TOO_EMPTY, EMPTY = .82, .75      # share of empty cells: fails, or gives a note
CROWDED = .22                    # less than this fails; here the pale ground of a zone or a panel counts as empty too
GROUND = 24                      # largest difference from the canvas, out of 255, of such a ground: the tints of zone and panel stay below it
TOO_BARE, BARE = .42, .30        # share of the page taken by its largest empty rectangle: fails, or gives a note
BOXES = {'heavy': (16, 12)}      # rectangles that hold text: fails above the first, note above the second
BOXES_ELSE = (12, 8)
HUES = (3, 2)                    # hue families on a page: fails above the first, note above the second

SHEET_PAGES, SHEET_CELL, SHEET_GAP = 8, (800, 450), 12


def clear_outputs(root):
    """Remove what an earlier build rendered, so that a failed build cannot show old pages as current."""
    for pattern in ('page_previews/*.png', 'contact_*.png', 'figures/*.svg', 'report.html', 'audit/text.txt', 'audit/outline.txt'):
        for old in root.glob(pattern):
            old.unlink()


def load_deck(root):
    spec = importlib.util.spec_from_file_location('slides', root / 'slides.py')
    deck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(deck)
    for name in ('TITLE', 'PDF'):
        if not hasattr(deck, name):
            sys.exit(f'slides.py must define {name}')
    if not K.PAGES:
        sys.exit('slides.py registers no page: decorate slide functions with @page')
    return deck


def run_pages():
    slides = []
    for number, make in enumerate(K.PAGES, 1):
        K.NOW[0] = number
        slide = make()
        if not isinstance(slide, K.S):
            sys.exit(f'{make.__name__}() must return its slide')
        slide.name = make.__name__
        slides.append(slide)
    return slides


# ---- words, argument and pacing: checked before rendering ------------------------------------------------------------
def load(text):
    """Characters of a text without spaces, a Latin letter counted as LATIN."""
    return sum(LATIN if ch.isascii() and ch.isalpha() else 1 for ch in text if not ch.isspace())


def check_words(slides):
    """Hold each page to the limit of its weight and to the wording rules. Returns the character count per page."""
    counts = []
    for s in slides:
        count = round(sum(map(load, s.txt)))
        long = [t for t in s.lines if load(t) > LONG_LINE and t not in s.laid and t != s.foot]
        counts.append(count)
        for text in s.txt:
            if text == f'{s.num:02d} / {len(slides):02d}':  # the page number
                continue
            if any(int(part) <= int(whole) for part, whole in SLASHED.findall(text)):
                K.problems.append((s.num, 'ratio', f'{text!r}: write a percentage and state the sample size once; a date as 12-24 or in words'))
        check_endings(s)
        if s.weight not in LIMITS:
            K.problems.append((s.num, 'weight', f'{s.weight!r} is not one of {", ".join(LIMITS)}'))
            continue
        max_chars, max_long = LIMITS[s.weight]
        if max_chars is not None and count > max_chars:
            K.problems.append((s.num, 'dense', f'{count} characters, limit {max_chars} on a {s.weight} page'))
        if max_long is not None and len(long) > max_long:
            K.problems.append((s.num, 'prose', f'{len(long)} labels over {LONG_LINE} characters, limit {max_long} on a {s.weight} page: {long[0]!r}'))
        if s.cond and not isinstance(s.cond, str) and sum(not isinstance(c, str) for c in s.cond) > 1:
            K.notes.append((s.num, 'scope', 'the line under the title is a row of label and value pairs; say it as a phrase'))
    check_room(slides, counts)
    return counts


def check_room(slides, counts):
    """A note when most pages are filled to their limit: the limit is a ceiling for one page, not the size to write for."""
    body = [(s, count) for s, count in zip(slides, counts) if s.weight in LIMITS and s.weight != 'reference']
    paced = [(s, count / LIMITS[s.weight][0]) for s, count in body if s.weight != 'heavy']
    full = [(s, used) for s, used in paced if used > FULL]
    if len(body) >= FULL_FROM and 2 * len(full) > len(paced):
        pages = ', '.join(f'{s.num:02d} {used:.0%}' for s, used in full)
        K.notes.append((full[0][0].num, 'room', f'{len(full)} of {len(paced)} body pages, heavy ones left out, use more than {FULL:.0%} of their characters ({pages}): give the second idea of a full page its own page, or move detail to the appendix, so that pages breathe'))


def check_endings(s):
    """Spoken endings and paragraphs fail. A few short plain sentences are fine, where a noun ending would be stiff."""
    said = [t for t in dict.fromkeys([' '.join(s.title.split()), s.foot, *s.says]) if not any(q in t for q in '"“”‘’「」')]
    for text in said:
        if CHATTY.search(text):
            K.problems.append((s.num, 'ending', f'{text!r}: spoken ending; use a noun, -음, -함 or a short claim'))
        elif PARAGRAPH.search(text):
            K.problems.append((s.num, 'ending', f'{text!r}: several sentences in one text; one fact per line'))
    plain = [t for t in said if PLAIN.search(t)]
    if len(plain) > MAX_PLAIN:
        K.problems.append((s.num, 'ending', f'{len(plain)} lines end as full sentences, at most {MAX_PLAIN}: {plain[0]!r}'))
    elif PLAIN.search(' '.join(s.title.split())):
        K.notes.append((s.num, 'ending', 'the title ends as a full sentence; keep it only where a noun ending reads worse'))


def sentence_title(title):
    """A Korean title written as a sentence: it has a particle and ends in a predicate made a noun (-함, -음, -됨, -임)."""
    text = re.sub(r'\s*\([^)]*\)$', '', ' '.join(title.split()))
    if not text or not '가' <= text[-1] <= '힣' or (ord(text[-1]) - ord('가')) % 28 != 16:  # final consonant ㅁ
        return False
    return not text.endswith(NOUNS_IN_M) and bool(PARTICLE.search(text))


def check_titles(slides):
    """Action titles on verdict pages, names elsewhere. Korean only, and a note: the content may need many verdicts."""
    body = [s for s in slides if s.weight != 'reference'][1:]
    sentences = [s for s in body if sentence_title(s.title)]
    if len(body) >= TITLES_FROM and 2 * len(sentences) > len(body):
        pages = ', '.join(f'{s.num:02d}' for s in sentences)
        K.notes.append((sentences[0].num, 'titles', f'{len(sentences)} of {len(body)} titles after the first end in -함, -음 or -됨 (pages {pages}): a noun ending is shorter, and a page without a verdict takes a name'))


def check_point(deck, slides):
    """Hold the pages to the argument declared in POINT. Returns the outline to read on its own."""
    problem = lambda number, text: K.problems.append((number, 'point', text))
    flat = lambda text: ' '.join(str(text or '').split())
    point = getattr(deck, 'POINT', None)
    if not isinstance(point, dict):
        problem(1, 'slides.py defines no POINT: settle the question, the answer and the reasons first, see references/argument.md')
        return ''
    asked, answer, so = (flat(point.get(key)) for key in ('asked', 'answer', 'so'))
    for key, value in (('asked', asked), ('answer', answer), ('so', so)):
        if not value:
            problem(1, f'POINT has no {key!r}')
    reasons = list(point.get('because') or [])
    if not 1 <= len(reasons) <= MAX_REASONS:
        problem(1, f'{len(reasons)} reasons in POINT, need 1 to {MAX_REASONS}; group the pages under what they show together')
    groups = [('OPENING', list(point.get('opening') or []))]
    groups += [(f'BECAUSE {reason}', list(names)) for reason, names in reasons]
    groups.append(('CLOSING', list(point.get('closing') or [])))
    for label, names in groups[:-1]:
        if not names:
            problem(1, f'no page in POINT for {label}')

    body = {s.name: s for s in slides if s.weight != 'reference'}
    listed = [name for _, names in groups for name in names]
    for name in dict.fromkeys(listed):
        if name not in body:
            problem(1, f'POINT lists {name!r}, which is not a body page')
        elif listed.count(name) > 1:
            problem(body[name].num, f'{name!r} is listed {listed.count(name)} times in POINT')
    for name, s in body.items():
        if name not in listed:
            problem(s.num, f'{name!r} has no place in POINT: say what it supports, move it to the appendix or drop it')
    placed = [name for name in dict.fromkeys(listed) if name in body]
    for name, expected in zip([name for name in body if name in placed], placed):
        if name != expected:
            problem(body[name].num, f'pages run in another order than POINT: {name!r} stands where {expected!r} belongs')
            break
    first = slides[0]
    if answer and flat(first.title) != answer:
        problem(first.num, 'the first page must carry the answer as its title: pass POINT["answer"]')

    lines = [f'ASKED   {asked}', f'ANSWER  {answer}']
    for label, names in groups:
        lines += [label, *(f'  {body[name].num:02d} {flat(body[name].title)}' for name in names if name in body)]
    lines.append(f'SO      {so}')
    with_number = sum(any(ch.isdigit() for ch in s.title) for s in body.values())
    lines.append(f'{with_number} of {len(body)} body titles carry a digit; check that each says what the value means')
    return '\n'.join(lines)


def check_pacing(slides):
    """Sequence rules over the body pages. Extremes fail; the length of a run is a note, because the content may call for it."""
    body = [s for s in slides if s.weight != 'reference']
    for s in slides:
        if body and s.weight == 'reference' and s.num < body[-1].num:
            K.problems.append((s.num, 'rhythm', 'reference page before a body page; reference pages go last, in the appendix'))
    for before, s in zip(body, body[1:]):
        if before.weight == s.weight and s.weight in ('heavy', 'message'):
            K.problems.append((s.num, 'rhythm', f'{s.weight} page right after {s.weight} page {before.num:02d}'))
        if s.weight == 'cover':
            K.problems.append((s.num, 'rhythm', 'a cover opens the deck; use split or message here'))
    if body and body[0].weight not in ('cover', 'message'):
        K.problems.append((body[0].num, 'rhythm', f'page 1 is a {body[0].weight} page: open with S.cover or S.message; an index and the overview figure come after it'))
    if len(body) < PACED_FROM:
        return
    silent = 0
    for s in body:
        silent = 0 if s.weight in STARTS else silent + 1
        if silent == MAX_SILENT + 1:
            K.notes.append((s.num, 'rhythm', f'more than {MAX_SILENT} pages in a row show evidence without saying what it means; give one of them takeaways (S.split) or add a message page'))
    if all(s.weight not in SPEAKS for s in body[1:]):
        K.problems.append((body[-1].num, 'rhythm', f'{len(body)} body pages and none after the first says what its evidence means; use S.split or S.message'))
    messages = [s for s in body if s.weight == 'message']
    if len(messages) > len(body) // BODY_PER_MESSAGE:
        K.problems.append((messages[-1].num, 'rhythm', f'{len(messages)} message pages in {len(body)} body pages, at most {len(body) // BODY_PER_MESSAGE}'))
    heavy = [s for s in body if s.weight == 'heavy']
    allowed = max(round(len(body) / BODY_PER_HEAVY), 1)
    if len(heavy) > allowed:
        K.problems.append((heavy[allowed].num, 'rhythm', f'{len(heavy)} heavy pages in {len(body)} body pages, at most {allowed}'))


# ---- rendering -------------------------------------------------------------------------------------------------------
def font_face(family, table):
    rules = []
    for weight, name in table.items():
        data = base64.b64encode((K.FONTS / name).read_bytes()).decode()
        rules.append(f"@font-face{{font-family:'{family}';font-weight:{weight};src:url(data:font/ttf;base64,{data})}}")
    return ''.join(rules)


def html_document(deck, slides):
    css = (
        font_face('Pretendard', K.FACES) + font_face('DejaVu Sans Mono', K.MONO)
        + f'@page{{size:{K.W}px {K.H}px;margin:0}}*{{margin:0;padding:0}}html,body{{background:{K.BG}}}'
        + f'section{{width:{K.W}px;height:{K.H}px;overflow:hidden;break-after:page;position:relative}}'
        + 'section:last-child{break-after:auto}svg{display:block}svg text{font-kerning:normal;white-space:pre}'
    )
    body = ''.join(f'<section id="s{s.num:02d}" data-n="{s.num}">{s.svg()}</section>' for s in slides)
    lang = getattr(deck, 'LANG', 'en')
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{K.esc(deck.TITLE)}</title>'
            f'<style>{css}</style></head><body>{body}</body></html>')


def browsers():
    """Chromium candidates in order of preference, as (where it comes from, path). None is Playwright's own build."""
    for name in ('DECK_CHROME', 'PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH'):
        if os.environ.get(name):
            yield name, Path(os.environ[name]).expanduser()
    yield 'Playwright', None
    version = lambda path: [int(v) for v in re.findall(r'\d+', path.name)]
    for folder in sorted((Path.home() / '.agent-browser/browsers').glob('chrome-*'), key=version, reverse=True):
        yield 'agent-browser', folder / 'chrome'
        yield from (('agent-browser', app) for app in folder.glob('**/Google Chrome for Testing.app/Contents/MacOS/*'))
    for name in ('chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable', 'chrome'):
        if shutil.which(name):
            yield 'system', Path(shutil.which(name))
    for name in ('Google Chrome', 'Chromium'):
        for root in (Path('/Applications'), Path.home() / 'Applications'):
            yield 'system', root / f'{name}.app/Contents/MacOS/{name}'


def launch(playwright):
    """Start the first Chromium that works. A path set in the environment that does not start is reported, then skipped."""
    tried = []
    for source, path in browsers():
        if path and not path.is_file():
            if source.isupper():
                tried.append(f'{source}: no file at {path}')
            continue
        try:
            browser = playwright.chromium.launch(executable_path=path and str(path), args=['--disable-gpu', '--font-render-hinting=none'])
        except PlaywrightError as error:
            tried.append(f'{source}{f" {path}" if path else ""}: {str(error).strip().splitlines()[0]}')
            continue
        for line in tried:
            print('NOTE browser', line)
        print(f'Chromium {browser.version} from {source}')
        return browser
    print('No Chromium started.', *tried, 'Install it once: uv run --no-project --with playwright==1.66.1 playwright install chromium',
          'or set DECK_CHROME to a Chrome or Chromium executable.', sep='\n  ', file=sys.stderr)
    sys.exit(2)


def render(html_path):
    """Lay the pages out in Chromium: run measure.js, then print the vector PDF."""
    errors = []
    with sync_playwright() as p:
        browser = launch(p)
        tab = browser.new_page(viewport={'width': K.W, 'height': K.H})
        tab.on('requestfailed', lambda request: errors.append(request.url))
        tab.on('pageerror', lambda error: errors.append(str(error)))
        tab.goto(html_path.as_uri())
        tab.evaluate('async () => { await Promise.all([...document.fonts].map(f => f.load())); await document.fonts.ready }')
        measured = tab.evaluate((HERE / 'measure.js').read_text())
        pdf = tab.pdf(width=f'{K.W}px', height=f'{K.H}px', print_background=True, prefer_css_page_size=True)
        browser.close()
    return measured, pdf, errors


def layout_issues(measured):
    total = 0
    for s in measured['slides']:
        found = {k: s[k] for k in ('overlaps', 'outside', 'box', 'small', 'strokes', 'hidden', 'covered', 'offpage', 'contrast') if s.get(k)}
        total += sum(map(len, found.values()))
        if found:
            print('LAYOUT page', s['n'], json.dumps(found, ensure_ascii=False)[:900])
    return total


def save_pdf(data, path, title, slides):
    doc = pymupdf.open(stream=data, filetype='pdf')
    doc.set_toc([[1, f'{s.num:02d}  {" ".join(s.title.split())}', s.num] for s in slides])
    doc.set_metadata({'title': title})
    doc.save(path, garbage=3, deflate=True)


def read_back(doc, measured, root):
    """Every label must still be searchable text in the PDF. text.txt starts with the PDF's file name and title."""
    pages = [page.get_text() for page in doc]
    packed = lambda t: ''.join(t.split())
    missing = [(s['n'], t) for s, text in zip(measured['slides'], pages) for t in s['text'] if packed(t) not in packed(text)]
    for number, text in missing:
        print('MISSING in PDF, page', number, repr(text))
    (root / 'audit').mkdir(exist_ok=True)
    head = f'{Path(doc.name).name}\n{doc.metadata["title"]}'
    (root / 'audit/text.txt').write_text('\n\f\n'.join([head, *(' '.join(t.split()) for t in pages)]))
    return len(missing)


def pixmap_image(page, width):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(width / page.rect.width, width / page.rect.width), alpha=False)
    return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)


def save_images(doc, root):
    previews = root / 'page_previews'
    previews.mkdir(exist_ok=True)
    cells = []
    for number, page in enumerate(doc, 1):
        pixmap_image(page, 2 * K.W).save(previews / f'{number:02d}.png', compress_level=3)
        cells.append(pixmap_image(page, SHEET_CELL[0]))
    sheets = []
    width, height = SHEET_CELL
    for first in range(0, len(cells), SHEET_PAGES):
        group = cells[first:first + SHEET_PAGES]
        rows = (len(group) + 1) // 2
        sheet = Image.new('RGB', (2 * width + 3 * SHEET_GAP, rows * (height + SHEET_GAP) + SHEET_GAP), K.rgb(K.mix(K.SLATE2, .7)))
        for i, cell in enumerate(group):
            sheet.paste(cell, (SHEET_GAP + i % 2 * (width + SHEET_GAP), SHEET_GAP + i // 2 * (height + SHEET_GAP)))
        sheets.append(root / f'contact_{first // SHEET_PAGES + 1:02d}.png')
        sheet.save(sheets[-1])
    return sheets


# ---- balance: checked on the rendered pages --------------------------------------------------------------------------
def empty_cells(page, ground=0):
    """Rows of booleans, one per CELL x CELL square of the page: True where nothing but the canvas shows, or a flat tint that
    differs from the canvas by no more than `ground`."""
    image = pixmap_image(page, K.W)
    red, green, blue = ImageChops.difference(image, Image.new('RGB', image.size, K.rgb(K.BG))).split()
    ink = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    cells = [[ink.crop((x, y, x + CELL, min(y + CELL, image.height))).getextrema() for x in range(0, K.W, CELL)] for y in range(0, K.H, CELL)]
    return [[high < 4 or high <= ground and high - low < 4 for low, high in row] for row in cells]


def largest_hole(grid):
    """Share of the page taken by the largest rectangle of empty cells, page margins left out."""
    grid = [row[1:-1] for row in grid[1:-1]]
    best, height = 0, [0] * len(grid[0])
    for row in grid:
        height = [h + 1 if cell else 0 for h, cell in zip(height, row)]
        for i in range(len(height)):
            low = height[i]
            for j in range(i, len(height)):
                low = min(low, height[j])
                if not low:
                    break
                best = max(best, low * (j - i + 1))
    return best / (len(grid) * len(grid[0]))


def check_balance(slides, measured, doc):
    """White space, text boxes and hues per page. Returns (empty share, largest hole, boxes) for the summary."""
    found, share = [], lambda grid: sum(map(sum, grid)) / sum(map(len, grid))
    for s, seen, page in zip(slides, measured['slides'], doc):
        grid = empty_cells(page)
        empty, hole, boxes = share(grid), largest_hole(grid), seen['boxes']
        found.append((empty, hole, boxes))
        if s.weight == 'reference':
            continue
        say = lambda bad, kind, text: (K.problems if bad else K.notes).append((s.num, kind, text))
        if empty > EMPTY:
            say(empty > TOO_EMPTY, 'empty', f'{empty:.0%} of the page is empty: make the figure larger, put its reading beside it (S.split) or merge the page')
        elif empty < CROWDED and (free := share(empty_cells(page, GROUND))) < CROWDED:
            say(True, 'crowded', f'only {free:.0%} of the page is empty: drop or move detail')
        if hole > BARE:
            say(hole > TOO_BARE, 'hole', f'one empty block takes {hole:.0%} of the page: spread the content over the grid')
        most, usual = BOXES.get(s.weight, BOXES_ELSE)
        if boxes > usual:
            say(boxes > most, 'boxes', f'{boxes} boxes hold text: use a table, rules or white space, and keep boxes for the parts of a system')
        if len(seen['hues']) > HUES[1]:
            say(len(seen['hues']) > HUES[0], 'hues', f'{len(seen["hues"])} hues ({", ".join(seen["hues"])}): one for the subject, one for the problem, the rest neutral')
    return found


def report(before=(0, 0)):
    """Print the notes and problems found since `before`. Returns the new counts."""
    for note in K.notes[before[0]:]:
        print('NOTE', *note)
    for problem in K.problems[before[1]:]:
        print('PROBLEM', *problem)
    return len(K.notes), len(K.problems)


def main():
    parser = argparse.ArgumentParser(description='Build, check and render a deck folder that holds slides.py.')
    parser.add_argument('deck', type=Path, help='folder with slides.py; outputs are written into it')
    root = parser.parse_args().deck.resolve()
    if not (root / 'slides.py').is_file():
        print(f'no slides.py in {root}', file=sys.stderr)
        return 2
    clear_outputs(root)
    absent = [name for name in [*K.FACES.values(), *K.MONO.values()] if not (K.FONTS / name).is_file()]
    if absent:
        print(f'fonts missing in {K.FONTS}: {", ".join(absent)}\nRun: uv run --no-project {HERE / "fetch_fonts.py"}', file=sys.stderr)
        return 2

    try:
        deck = load_deck(root)
        slides = run_pages()
    except BaseException:
        print('Stopped in slides.py. Page images were removed; a PDF in this folder is from an earlier build.', file=sys.stderr)
        raise
    (root / deck.PDF).unlink(missing_ok=True)
    counts = check_words(slides)
    outline = check_point(deck, slides)
    check_titles(slides)
    check_pacing(slides)
    if outline:
        print(outline)
        (root / 'audit').mkdir(exist_ok=True)
        (root / 'audit/outline.txt').write_text(outline + '\n')
    shown = report()

    (root / 'figures').mkdir(exist_ok=True)
    for s in slides:
        (root / f'figures/{s.num:02d}.svg').write_text(s.svg())
    (root / 'report.html').write_text(html_document(deck, slides))

    measured, data, errors = render(root / 'report.html')
    errors += [f'font {family} {weight}: {status}' for family, weight, status in measured['fonts'] if status != 'loaded']
    for error in errors:
        print('LOAD ERROR', error[:200])
    issues = layout_issues(measured)

    pdf_path = root / deck.PDF
    save_pdf(data, pdf_path, deck.TITLE, slides)
    doc = pymupdf.open(pdf_path)
    missing = read_back(doc, measured, root)
    sheets = save_images(doc, root)
    balance = check_balance(slides, measured, doc)
    report(shown)
    rasters = sum(len(page.get_images()) for page in doc)

    print('page weight    chars empty  hole boxes')
    for s, count, (empty, hole, boxes) in zip(slides, counts, balance):
        print(f'  {s.num:02d} {s.weight:<9} {count:>5} {empty:>5.0%} {hole:>5.0%} {boxes:>5}')
    print(f'{len(slides)} pages, {len(K.problems)} problems, {issues} layout issues, {missing} texts missing in PDF, '
          f'{len(errors)} load errors, {rasters} raster images, smallest text {min(s["minpx"] for s in measured["slides"])} px')
    print(pdf_path)
    for sheet in sheets:
        print(sheet)
    if rasters:
        print('RASTER: part of a page was printed as an image; remove the opacity, filter or bitmap that caused it')
    failed = bool(K.problems or issues or missing or errors or rasters or len(doc) != len(slides))
    print('NOT READY: fix the lines above and build again' if failed else 'Checks passed. Now open every page image: the checks do not see whether a page is clear')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
