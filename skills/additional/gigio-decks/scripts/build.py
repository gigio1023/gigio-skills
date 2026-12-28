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
    audit/text.txt          text read back from the PDF, for a word search

Exit 0 only when every check passes, 1 on a deck problem or layout issue, 2 on missing setup.
"""
import argparse
import base64
import importlib.util
import io
import json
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

# Word limits per page. They come from decks their readers accepted, not from a study.
MAX_CHARS = 520        # non-space characters, title and foot line included
LONG_LINE = 34         # a text line longer than this counts as long (title and foot excluded)
MAX_LONG_LINES = 5

SHEET_PAGES, SHEET_CELL, SHEET_GAP = 8, (800, 450), 12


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


def check_density(slides):
    """A page that needs more words than this needs a different figure or a split."""
    chars, long_lines = [], []
    for s in slides:
        count = sum(len(''.join(t.split())) for t in s.txt)
        long = sum(len(t) > LONG_LINE for t in s.txt if t not in (s.title, s.foot))
        chars.append(count)
        long_lines.append(long)
        if s.dense:
            continue
        if count > MAX_CHARS:
            K.problems.append((s.num, 'dense', f'{count} characters, limit {MAX_CHARS}'))
        if long > MAX_LONG_LINES:
            K.problems.append((s.num, 'prose', f'{long} lines over {LONG_LINE} characters, limit {MAX_LONG_LINES}'))
    return statistics.median(chars), statistics.median(long_lines)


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
        found = {k: s[k] for k in ('overlaps', 'outside', 'box', 'small', 'strokes', 'covered') if s.get(k)}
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
    """Every label must still be searchable text in the PDF."""
    pages = [page.get_text() for page in doc]
    packed = lambda t: ''.join(t.split())
    missing = [(s['n'], t) for s, text in zip(measured['slides'], pages) for t in s['text'] if packed(t) not in packed(text)]
    for number, text in missing:
        print('MISSING in PDF, page', number, repr(text))
    (root / 'audit').mkdir(exist_ok=True)
    (root / 'audit/text.txt').write_text('\n\f\n'.join(' '.join(t.split()) for t in pages))
    return len(missing)


def pixmap_image(page, width):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(width / page.rect.width, width / page.rect.width))
    return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')


def save_images(doc, root):
    previews = root / 'page_previews'
    previews.mkdir(exist_ok=True)
    for old in [*previews.glob('*.png'), *root.glob('contact_*.png')]:
        old.unlink()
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
    absent = [name for name in [*K.FACES.values(), *K.MONO.values()] if not (K.FONTS / name).is_file()]
    if absent:
        print(f'fonts missing in {K.FONTS}: {", ".join(absent)}\nRun: uv run --no-project {HERE / "fetch_fonts.py"}', file=sys.stderr)
        return 2

    deck = load_deck(root)
    slides = run_pages()
    chars, long_lines = check_density(slides)

    (root / 'figures').mkdir(exist_ok=True)
    for old in (root / 'figures').glob('*.svg'):
        old.unlink()
    for s in slides:
        (root / f'figures/{s.num:02d}.svg').write_text(s.svg())
    (root / 'report.html').write_text(html_document(deck, slides))

    measured, data, errors = render(root / 'report.html')
    for problem in K.problems:
        print('PROBLEM', *problem)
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
    print(f'per page median: {chars:.0f} characters, {long_lines:.0f} long lines; smallest text {min(s["minpx"] for s in measured["slides"])} px')
    loosest = sorted(((v, i) for i, v in enumerate(space, 1)), reverse=True)[:3]
    print(f'open space median {statistics.median(space):.2f}; most open', ', '.join(f'p{i} {v:.2f}' for v, i in loosest))
    print(pdf_path)
    for sheet in sheets:
        print(sheet)
    failed = bool(K.problems or issues or missing or errors or len(doc) != len(slides))
    if failed:
        print('NOT READY: fix the lines above and build again')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
