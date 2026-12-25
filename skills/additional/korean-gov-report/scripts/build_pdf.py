#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Print a report HTML file to an A4 PDF with Chrome, add "- n -" page numbers, and render page previews.

Usage: build_pdf.py report.html [--out report.pdf] [--fonts DIR] [--sheet N] [--dpi 70] [--no-page-numbers]

Requires Chrome, Chromium or Edge, the PyMuPDF package and, on Linux, an installed Korean font.
Exits 2 when one of them is missing and 1 when printing fails. Prints the fonts embedded in the PDF.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FONT_COPY_MARK = ".copied-by-build_pdf"

CHROME_CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "microsoft-edge",
)


def find_chrome() -> str | None:
    override = os.environ.get("CHROME")
    if override:
        if Path(override).exists():
            return override
        return shutil.which(override)
    for candidate in CHROME_CANDIDATES:
        if Path(candidate).exists():
            return candidate
        found = shutil.which(candidate)
        if found:
            return found
    return None


def korean_font_missing() -> bool:
    """On Linux, report whether fontconfig knows no font that covers Korean. Other systems ship one."""
    if not sys.platform.startswith("linux"):
        return False
    if shutil.which("fc-list") is None:
        print("warning: fc-list not found; cannot confirm that a Korean font is installed", file=sys.stderr)
        return False
    listed = subprocess.run(["fc-list", ":lang=ko", "family"], capture_output=True, text=True)
    return listed.returncode == 0 and not listed.stdout.strip()


def embedded_fonts(doc) -> list[str]:
    names: list[str] = []
    for page in doc:
        for font in page.get_fonts():
            # Chrome embeds some system fonts, such as Apple SD Gothic Neo, as nameless Type3 glyphs.
            name = "unnamed Type3 font" if font[2] == "Type3" else re.sub(r"^[A-Z]{6}\+", "", font[3])
            if name and name != "Helvetica" and name not in names:
                names.append(name)
    return names


def link_fonts(html: Path, fonts: Path) -> None:
    target = html.parent / "fonts"
    if target.is_symlink():
        target.unlink()
    elif (target / FONT_COPY_MARK).exists():
        shutil.rmtree(target)
    elif target.exists():
        return  # a fonts/ folder the user made; leave it alone
    try:
        target.symlink_to(fonts.resolve(), target_is_directory=True)
    except OSError:  # Windows without symlink privilege
        shutil.copytree(fonts, target)
        (target / FONT_COPY_MARK).touch()


def browser_flags() -> list[str]:
    flags = ["--headless=new", "--disable-gpu", "--no-pdf-header-footer"]
    if sys.platform.startswith("linux"):
        flags.append("--disable-dev-shm-usage")  # containers often have a small /dev/shm
        if os.geteuid() == 0:
            flags.append("--no-sandbox")  # Chrome refuses to run as root with the sandbox on
    return flags


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("html", type=Path)
    parser.add_argument("--out", type=Path, help="output PDF path; defaults to the HTML name with .pdf")
    parser.add_argument("--fonts", type=Path, help="directory with font files, linked as fonts/ beside the HTML")
    parser.add_argument("--sheet", type=int, default=4, help="pages per preview sheet (default 4)")
    parser.add_argument("--dpi", type=int, default=70, help="preview resolution (default 70)")
    parser.add_argument("--no-page-numbers", action="store_true")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):  # Korean output through a pipe on non-Korean Windows
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    html = args.html.resolve()
    if not html.is_file():
        print(f"error: {html} is not a file", file=sys.stderr)
        return 1
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf  # older PyMuPDF releases
        except ImportError:
            print("error: PyMuPDF is not installed (pip install pymupdf)", file=sys.stderr)
            return 2
    chrome = find_chrome()
    if chrome is None:
        print("error: Chrome or Chromium not found; set CHROME to its executable", file=sys.stderr)
        return 2
    if korean_font_missing():
        print("error: no Korean font installed (fc-list :lang=ko is empty); "
              "install one, e.g. sudo apt install fonts-noto-cjk", file=sys.stderr)
        return 2
    if args.fonts:
        if not args.fonts.is_dir():
            print(f"error: font directory {args.fonts} does not exist", file=sys.stderr)
            return 1
        link_fonts(html, args.fonts)

    out = (args.out or html.with_suffix(".pdf")).resolve()
    # Work beside the output, not in the system temp folder: snap Chromium on Ubuntu sees a private /tmp.
    tmp = Path(tempfile.mkdtemp(prefix="build_pdf-tmp-", dir=out.parent))
    try:
        raw = tmp / "raw.pdf"
        try:
            result = subprocess.run(
                [chrome, *browser_flags(), f"--user-data-dir={tmp / 'profile'}", f"--print-to-pdf={raw}", html.as_uri()],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180,
            )
        except subprocess.TimeoutExpired:
            print("error: Chrome did not finish printing within 180 seconds", file=sys.stderr)
            return 1
        if not raw.is_file():
            print("error: Chrome did not produce a PDF", file=sys.stderr)
            if "/snap/" in chrome:
                print("hint: snap Chromium cannot read or write /tmp or hidden folders; keep the report in a "
                      "plain folder under your home directory, or install Google Chrome", file=sys.stderr)
            print(result.stderr[-2000:], file=sys.stderr)
            return 1
        doc = pymupdf.open(raw)
        if not args.no_page_numbers:
            for index, page in enumerate(doc):
                label = f"- {index + 1} -"
                width = pymupdf.get_text_length(label, fontname="helv", fontsize=9)
                page.insert_text(((page.rect.width - width) / 2, page.rect.height - 22.7), label, fontname="helv", fontsize=9)
        doc.save(out)
        doc.close()  # Windows cannot delete a file that is still open
    finally:
        shutil.rmtree(tmp, ignore_errors=True)  # a browser helper may still hold the profile on Windows

    doc = pymupdf.open(out)
    preview_dir = out.parent / f"{out.stem}-preview"
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir()
    per_sheet = max(1, args.sheet)
    sheets = []
    for start in range(0, doc.page_count, per_sheet):
        pages = range(start, min(start + per_sheet, doc.page_count))
        rect = doc[start].rect
        sheet_doc = pymupdf.open()
        sheet = sheet_doc.new_page(width=rect.width * len(pages), height=rect.height)
        for slot, number in enumerate(pages):
            sheet.show_pdf_page(pymupdf.Rect(rect.width * slot, 0, rect.width * (slot + 1), rect.height), doc, number)
        path = preview_dir / f"pages-{start + 1:02d}-{pages[-1] + 1:02d}.png"
        sheet.get_pixmap(dpi=args.dpi).save(path)
        sheets.append(path)

    print(f"pdf: {out}")
    print(f"pages: {doc.page_count}")
    print(f"fonts: {', '.join(embedded_fonts(doc)) or 'none'}")
    for index, page in enumerate(doc):
        lines = [line.strip() for line in page.get_text().splitlines() if line.strip()]
        body = [line for line in lines if line != f"- {index + 1} -"]
        first = body[0][:40] if body else ""
        last = body[-1][:40] if body else ""
        fill = max((block[3] for block in page.get_text("blocks") if not str(block[4]).strip().startswith(f"- {index + 1} -")), default=0) / page.rect.height
        print(f"page {index + 1}: first='{first}' last='{last}' filled={fill:.0%}")
    for path in sheets:
        print(f"preview: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
