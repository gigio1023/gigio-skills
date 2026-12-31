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
import io
import json
import re
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # keep the package and the deck folder free of __pycache__
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pymupdf  # noqa: E402
from PIL import Image  # noqa: E402
from playwright.sync_api import Error as PlaywrightError, sync_playwright  # noqa: E402

import slidekit as K  # noqa: E402

# Page weight and pacing. House values calibrated on two decks, not research findings.
LIMITS = {             # weight: (non-space characters on the page, long lines); 'reference' is exempt
    'message': (300, None),  # no figure; the kit keeps every bullet on one line
    'light': (270, 2),
    'standard': (450, 4),
    'heavy': (660, 6),
}
SLASHED = re.compile(r'(?<![\w/.:-])(\d{1,5}) ?/ ?(\d{1,5})(?![/A-Za-z\d-]|\.\d)')  # 7/21, not a path, version or 24/7
LONG_LINE = 34         # a text line longer than this counts as long (title and foot excluded)
SENTENCE = re.compile(r'[가-힣](?<![보마])다[.!?]?$|[가-힣]다\. |니다[.!?]?$|(?:[어아해예에세]요|죠)[.!?]?$')  # a Korean sentence ending; 보다 and 마다 are particles
PARTICLE = re.compile(r'[가-힣A-Za-z0-9)](?:은|는|이|가|을|를|에|에서|에게|로|으로|와|과|도)\s')  # a word that marks a clause
NOUNS_IN_M = ('이름', '흐름', '사람', '다음', '처음', '그림', '게임', '시스템', '프로그램', '알고리즘', '마음', '모음', '묶음', '플랫폼', '팀', '폼', '봄', '힘')
TITLES_FROM = 4        # body pages after the first, before the share of sentence titles is checked
PACED_FROM = 8         # the rules below apply from this many body (not reference) pages
MAX_WITHOUT_LIGHT = 3  # pages in a row with neither a light nor a message page; more gives a note
MAX_FIGURES = 4        # pages in a row that carry a figure, light ones included; more gives a note
BODY_PER_MESSAGE = 3   # at most one message page in this many body pages; more is a text report
BODY_PER_HEAVY = 5     # about one heavy page in this many body pages, rounded
MAX_REASONS = 4        # reasons that hold up the answer in POINT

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


def check_words(slides):
    """Hold each page to the limit of its weight. Returns the character count per page."""
    counts = []
    for s in slides:
        count = sum(len(''.join(t.split())) for t in s.txt)
        long = sum(len(t) > LONG_LINE for t in s.lines if t not in (s.title, s.foot))
        counts.append(count)
        for text in s.txt:
            if text == f'{s.num:02d} / {len(slides)}':  # the page number
                continue
            for part, whole in SLASHED.findall(text):
                if int(part) <= int(whole):
                    K.problems.append((s.num, 'ratio', f'{text!r}: write a percentage and state the sample size once; a date as 12-24 or in words'))
                    break
        for text in dict.fromkeys([s.title, s.foot, *s.lines]):
            if SENTENCE.search(text) and not any(q in text for q in '"“”‘’「」'):
                K.problems.append((s.num, 'ending', f'{text!r}: end Korean slide text in a noun or -음, -함, -임'))
        if s.weight == 'message':
            for text in s.lines:
                if text.endswith('.') and text != s.foot:
                    K.problems.append((s.num, 'ending', f'{text!r}: no final period on a bullet'))
        if s.weight == 'reference':
            continue
        if s.weight not in LIMITS:
            K.problems.append((s.num, 'weight', f'{s.weight!r} is not message, light, standard, heavy or reference'))
            continue
        max_chars, max_long = LIMITS[s.weight]
        if count > max_chars:
            K.problems.append((s.num, 'dense', f'{count} characters, limit {max_chars} on a {s.weight} page'))
        if max_long is not None and long > max_long:
            K.problems.append((s.num, 'prose', f'{long} lines over {LONG_LINE} characters, limit {max_long} on a {s.weight} page'))
    return counts


def sentence_title(title):
    """A Korean title written as a sentence: it has a particle and ends in a predicate made a noun (-함, -음, -됨, -임)."""
    text = re.sub(r'\s*\([^)]*\)$', '', ' '.join(title.split()))
    if not text or not '가' <= text[-1] <= '힣' or (ord(text[-1]) - ord('가')) % 28 != 16:  # final consonant ㅁ
        return False
    return not text.endswith(NOUNS_IN_M) and bool(PARTICLE.search(text))


def check_titles(slides):
    """Titles mix names and claims: with every title a sentence, no page stands out. Korean only."""
    body = [s for s in slides if s.weight != 'reference'][1:]
    sentences = [s for s in body if sentence_title(s.title)]
    if len(body) >= TITLES_FROM and 2 * len(sentences) > len(body):
        pages = ', '.join(f'{s.num:02d}' for s in sentences)
        K.problems.append((sentences[0].num, 'titles', f'{len(sentences)} of {len(body)} titles after the first are sentences (pages {pages}): give pages without a verdict a short name, see references/wording.md'))


def check_point(deck, slides):
    """Hold the pages to the argument declared in POINT. Returns the outline to read on its own."""
    problem = lambda number, text: K.problems.append((number, 'point', text))
    point = getattr(deck, 'POINT', None)
    if not isinstance(point, dict):
        problem(1, 'slides.py defines no POINT: settle the question, the answer and the reasons first, see references/argument.md')
        return ''
    asked, answer, so = (str(point.get(key) or '').strip() for key in ('asked', 'answer', 'so'))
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
    if answer and first.title != answer:
        problem(first.num, 'the first page must carry the answer as its title: pass POINT["answer"]')

    lines = [f'ASKED   {asked}', f'ANSWER  {answer}']
    for label, names in groups:
        lines += [label, *(f'  {body[name].num:02d} {body[name].title}' for name in names if name in body)]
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
        if before.weight == s.weight == 'heavy':
            K.problems.append((s.num, 'rhythm', f'heavy page right after heavy page {before.num:02d}'))
        if before.weight == s.weight == 'message':
            K.problems.append((s.num, 'rhythm', f'message page right after message page {before.num:02d}'))
    if body and body[0].weight != 'message':
        K.problems.append((body[0].num, 'rhythm', f'the overview (page 1) is a {body[0].weight} page; make page 1 a text-only message page (S.message) so the gist reads at a glance, and put the first figure on page 2'))
    if len(body) < PACED_FROM:
        return
    without_light = figures = 0
    for s in body:
        without_light = 0 if s.weight in ('light', 'message') else without_light + 1
        figures = 0 if s.weight == 'message' else figures + 1
        if figures == MAX_FIGURES + 1:
            K.notes.append((s.num, 'rhythm', f'more than {MAX_FIGURES} figure pages in a row: does the reader know here what they add up to? If not, say it in a message page'))
        if without_light == MAX_WITHOUT_LIGHT + 1:
            K.notes.append((s.num, 'rhythm', f'more than {MAX_WITHOUT_LIGHT} pages in a row without a light or message page'))
    messages = [s for s in body if s.weight == 'message']
    if not messages:
        K.problems.append((body[-1].num, 'rhythm', f'{len(body)} body pages and no message page: every page asks the reader to decode a figure'))
    if len(messages) > len(body) // BODY_PER_MESSAGE:
        K.problems.append((messages[-1].num, 'rhythm', f'{len(messages)} message pages in {len(body)} body pages, at most {len(body) // BODY_PER_MESSAGE}'))
    heavy = [s for s in body if s.weight == 'heavy']
    allowed = round(len(body) / BODY_PER_HEAVY)
    if len(heavy) > allowed:
        K.problems.append((heavy[allowed].num, 'rhythm', f'{len(heavy)} heavy pages in {len(body)} body pages, at most {allowed}'))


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


def render(html_path):
    """Lay the pages out in Chromium: run measure.js, then print the vector PDF."""
    errors = []
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(args=['--disable-gpu', '--font-render-hinting=none'])
        except PlaywrightError as error:
            print(f'Chromium did not start: {str(error).splitlines()[0]}\n'
                  'Install it once: uv run --no-project --with playwright==1.66.1 playwright install chromium', file=sys.stderr)
            sys.exit(2)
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
        found = {k: s[k] for k in ('overlaps', 'outside', 'box', 'small', 'strokes', 'covered', 'offpage') if s.get(k)}
        total += sum(map(len, found.values()))
        if found:
            print('LAYOUT page', s['n'], json.dumps(found, ensure_ascii=False)[:900])
    return total


def save_pdf(data, path, title, slides):
    doc = pymupdf.open(stream=data, filetype='pdf')
    doc.set_toc([[1, f'{s.num:02d}  {s.title}', s.num] for s in slides])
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
    pix = page.get_pixmap(matrix=pymupdf.Matrix(width / page.rect.width, width / page.rect.width))
    return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')


def save_images(doc, root):
    previews = root / 'page_previews'
    previews.mkdir(exist_ok=True)
    cells = []
    for number, page in enumerate(doc, 1):
        pixmap_image(page, 2 * K.W).save(previews / f'{number:02d}.png')
        cells.append(pixmap_image(page, SHEET_CELL[0]))
    sheets = []
    width, height = SHEET_CELL
    for first in range(0, len(cells), SHEET_PAGES):
        group = cells[first:first + SHEET_PAGES]
        rows = (len(group) + 1) // 2
        sheet = Image.new('RGB', (2 * width + 3 * SHEET_GAP, rows * (height + SHEET_GAP) + SHEET_GAP), '#8B96A8')
        for i, cell in enumerate(group):
            sheet.paste(cell, (SHEET_GAP + i % 2 * (width + SHEET_GAP), SHEET_GAP + i // 2 * (height + SHEET_GAP)))
        sheets.append(root / f'contact_{first // SHEET_PAGES + 1:02d}.png')
        sheet.save(sheets[-1])
    return sheets


def open_space(doc):
    """Share of each page left as plain background, counted in 16 px cells."""
    background = tuple(int(K.BG[i:i + 2], 16) for i in (1, 3, 5))
    shares = []
    for page in doc:
        image = pixmap_image(page, K.W)
        cells = [(x, y) for x in range(0, K.W, 16) for y in range(0, K.H, 16)]
        px = image.load()
        empty = sum(
            all(max(abs(px[x, y][c] - background[c]) for c in range(3)) < 4
                for x in range(cx, cx + 16, 3) for y in range(cy, cy + 16, 3))
            for cx, cy in cells)
        shares.append(empty / len(cells))
    return shares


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

    for s, count in zip(slides, counts):  # before rendering, so the rhythm shows even when the build fails
        print(f'{s.num:02d} {s.weight:<9} {count:>4} {"#" * round(count / 20)}')
    if outline:
        print(outline)
        (root / 'audit').mkdir(exist_ok=True)
        (root / 'audit/outline.txt').write_text(outline + '\n')
    for note in K.notes:
        print('NOTE', *note)
    for problem in K.problems:
        print('PROBLEM', *problem)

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
    space = open_space(doc)
    rasters = sum(len(page.get_images()) for page in doc)

    print(f'{len(slides)} pages, {len(K.problems)} problems, {issues} layout issues, {missing} texts missing in PDF, '
          f'{len(errors)} load errors, {rasters} raster images')
    print(f'smallest text {min(s["minpx"] for s in measured["slides"])} px')
    loosest = sorted(((v, i) for i, v in enumerate(space, 1)), reverse=True)[:3]
    print(f'open space median {statistics.median(space):.2f}; most open', ', '.join(f'p{i} {v:.2f}' for v, i in loosest))
    print(pdf_path)
    for sheet in sheets:
        print(sheet)
    if rasters:
        print('RASTER: part of a page was printed as an image; remove the opacity, filter or bitmap that caused it')
    failed = bool(K.problems or issues or missing or errors or rasters or len(doc) != len(slides))
    if failed:
        print('NOT READY: fix the lines above and build again')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
