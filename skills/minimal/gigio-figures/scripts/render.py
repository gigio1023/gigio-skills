#!/usr/bin/env python3
"""Render HTML/SVG figures or interactive explorers to 2x PNG and write audited .figure.json records.

Checks ALL visible HTML and SVG text (not just SVG), catches prose-stuffed text-card walls,
low text contrast, clipped/overlapping labels, undersized text at the reading width, console errors,
and horizontal overflow at 720 px or 390 px phone width.

Usage:
    python3 render.py figure.html [more.html ...] [--width 720] [--state '#trace'] [--pdf]

Exit status: 0 when every page has zero error findings (notes may still appear),
1 when an error finding or render failure occurred, 2 when no browser was found.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from audit_figure import (
    TOKENS,
    _finding,
    is_chromatic,
    validate_record_semantics,
)
from colormath import apca_contrast, contrast, oklch

CHECK_SCRIPT = r"""
<script>
(() => {
  const consoleErrors = [];
  const origError = console.error;
  console.error = (...args) => {
    consoleErrors.push(args.map(String).join(' '));
    origError.apply(console, args);
  };
  window.addEventListener('error', e => consoleErrors.push(String(e.message || e.error || 'page error')));
  window.addEventListener('unhandledrejection', e => consoleErrors.push(String(e.reason || 'unhandled rejection')));

  function parseRgb(str) {
    if (!str || str === 'none' || str === 'transparent') return null;
    const m = str.match(/rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)/);
    if (!m) return null;
    const a = m[4] === undefined ? 1 : parseFloat(m[4]);
    if (a <= 0.02) return null;
    return [Math.round(parseFloat(m[1])), Math.round(parseFloat(m[2])), Math.round(parseFloat(m[3]))];
  }
  function rgbHex(rgb) {
    if (!rgb) return null;
    return '#' + rgb.map(v => Math.max(0, Math.min(255, v)).toString(16).padStart(2, '0')).join('').toUpperCase();
  }
  function effectiveBg(el) {
    let cur = el;
    while (cur && cur.nodeType === 1) {
      const rgb = parseRgb(getComputedStyle(cur).backgroundColor);
      if (rgb) return rgbHex(rgb);
      cur = cur.parentElement;
    }
    const bodyRgb = parseRgb(getComputedStyle(document.body).backgroundColor);
    return rgbHex(bodyRgb) || '#FFFFFF';
  }
  function isVisible(el) {
    if (!el || el.nodeType !== 1) return false;
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) <= 0.01) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0.5 && r.height > 0.5;
  }

  document.fonts.ready.then(() => {
    const targetW = Number(document.documentElement.dataset.targetWidth || window.innerWidth);
    if (window.innerWidth > targetW) {
      document.documentElement.style.width = targetW + 'px';
      document.body.style.width = targetW + 'px';
    }
    setTimeout(() => {
      const vw = targetW;
      const docRect = document.body.getBoundingClientRect();
      let maxRight = Math.ceil(document.body.scrollWidth);
      for (const el of document.body.querySelectorAll('*')) {
        if (!isVisible(el)) continue;
        maxRight = Math.max(maxRight, Math.ceil(el.getBoundingClientRect().right));
      }
      const out = {
        width: maxRight,
        height: Math.max(1, Math.ceil(docRect.height)),
        console_errors: consoleErrors,
        font_issues: [],
        texts: [],
        card_boxes: [],
        fills: [],
        pattern_count: 0,
        mark_count: 0,
        non_tabular_numeric: 0,
        record: null
      };

      const recEl = document.getElementById('figure-record');
      if (recEl) {
        try { out.record = JSON.parse(recEl.textContent); } catch (err) { out.console_errors.push('Invalid #figure-record JSON: ' + err); }
      }

      const ctx = document.createElement('canvas').getContext('2d');
      const sample = 'Figure 0123 가나다';
      const widthIn = font => { ctx.font = `40px ${font}`; return ctx.measureText(sample).width; };
      const required = new Set([...document.querySelectorAll('[data-required-font]')].map(e => e.dataset.requiredFont));
      for (const family of required) {
        if (['monospace', 'serif'].every(base => widthIn(base) === widthIn(`"${family}", ${base}`))) {
          out.font_issues.push(`Required font unavailable: ${family}`);
        }
      }

      // 1. Collect SVG text elements.
      for (const t of document.querySelectorAll('svg text')) {
        if (!isVisible(t)) continue;
        const s = (t.textContent || '').trim();
        if (!s) continue;
        const st = getComputedStyle(t);
        const matrix = t.getScreenCTM();
        const scale = matrix ? Math.hypot(matrix.c, matrix.d) : 1;
        const r = t.getBoundingClientRect();
        const svgR = t.ownerSVGElement.getBoundingClientRect();
        out.texts.push({
          kind: 'svg', s, size: parseFloat(st.fontSize) * scale,
          bold: parseInt(st.fontWeight, 10) >= 600 || st.fontWeight === 'bold',
          fg: rgbHex(parseRgb(st.fill)) || '#000000',
          bg: effectiveBg(t.ownerSVGElement),
          l: r.left, t: r.top, r: r.right, b: r.bottom,
          bl: svgR.left, bt: svgR.top, br: svgR.right, bb: svgR.bottom
        });
      }

      // 2. Collect visible HTML leaf text blocks (outside SVG/script/style).
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const seenParents = new Set();
      let node;
      while ((node = walker.nextNode())) {
        const s = (node.nodeValue || '').trim();
        if (!s) continue;
        const el = node.parentElement;
        if (!el || el.closest('svg, script, style, template') || !isVisible(el)) continue;
        if (seenParents.has(el)) continue;
        seenParents.add(el);
        const st = getComputedStyle(el);
        const r = el.getBoundingClientRect();
        out.texts.push({
          kind: 'html', s: (el.innerText || el.textContent || '').trim(),
          size: parseFloat(st.fontSize),
          bold: parseInt(st.fontWeight, 10) >= 600 || st.fontWeight === 'bold',
          fg: rgbHex(parseRgb(st.color)) || '#000000',
          bg: effectiveBg(el),
          l: r.left, t: r.top, r: r.right, b: r.bottom,
          bl: 0, bt: 0, br: vw, bb: out.height
        });
      }

      // 3. Detect prose-stuffed cards in HTML and SVG.
      const cardCandidates = [...document.querySelectorAll('div, section, article, aside, li, figure')].filter(el => {
        if (!isVisible(el) || el.closest('svg')) return false;
        const st = getComputedStyle(el);
        const hasBox = parseRgb(st.backgroundColor) !== null || parseFloat(st.borderTopWidth) >= 0.5;
        if (!hasBox) return false;
        const nestedBoxes = [...el.querySelectorAll('div, section, article, aside')].filter(c => {
          if (!isVisible(c)) return false;
          const cst = getComputedStyle(c);
          return parseRgb(cst.backgroundColor) !== null || parseFloat(cst.borderTopWidth) >= 0.5;
        });
        return nestedBoxes.length === 0;
      });
      for (const el of cardCandidates) {
        const txt = (el.innerText || '').trim();
        const r = el.getBoundingClientRect();
        const lh = parseFloat(getComputedStyle(el).lineHeight) || parseFloat(getComputedStyle(el).fontSize) * 1.3;
        const lines = Math.max(txt.split('\n').filter(Boolean).length, Math.round(r.height / Math.max(lh, 10)));
        if (txt.length >= 30 && lines >= 2 && r.width < vw * 0.92) {
          out.card_boxes.push({chars: txt.length, lines, area: r.width * r.height});
        }
      }
      for (const rect of document.querySelectorAll('svg rect')) {
        if (!isVisible(rect) || rect.closest('defs')) continue;
        const r = rect.getBoundingClientRect();
        if (r.width >= vw * 0.92 || r.width < 60 || r.height < 40) continue;
        const inside = out.texts.filter(t => t.kind === 'svg' && t.l >= r.left - 4 && t.r <= r.right + 4 && t.t >= r.top - 4 && t.b <= r.bottom + 4);
        const joined = inside.map(t => t.s).join('\n');
        if (inside.length >= 2 && joined.length >= 30) {
          out.card_boxes.push({chars: joined.length, lines: inside.length, area: r.width * r.height});
        }
      }

      // 4. SVG mark fills & pattern count.
      const marks = [...document.querySelectorAll('svg :is(rect,path,circle,ellipse,polygon,line)')]
        .filter(e => !e.closest('defs') && isVisible(e));
      out.mark_count = marks.length;
      const fillMap = new Map();
      for (const e of marks) {
        const st = getComputedStyle(e);
        const f = st.fill;
        if (f && f.startsWith('url(')) out.pattern_count += 1;
        const hex = rgbHex(parseRgb(f)) || rgbHex(parseRgb(st.stroke));
        if (hex) {
          const r = e.getBoundingClientRect();
          fillMap.set(hex, (fillMap.get(hex) || 0) + (r.width * r.height));
        }
      }
      out.fills = [...fillMap.entries()].map(([hex, area]) => ({hex, area}));

      // 5. Tabular-nums check on numeric table/metric cells.
      const numRe = /^[+\-\u2212]?[$€£₩]?\d[\d,.]*(%|ms|s|x|×|pp|pt|px|KB|MB|GB|k|M)?$/;
      for (const cell of document.querySelectorAll('td, [data-numeric], .num, .metric-val')) {
        if (!isVisible(cell) || cell.closest('svg')) continue;
        const txt = (cell.innerText || '').trim();
        if (!txt || !numRe.test(txt)) continue;
        const st = getComputedStyle(cell);
        const fvn = (st.fontVariantNumeric || '').toLowerCase();
        const ffs = (st.fontFeatureSettings || '').toLowerCase();
        const fam = (st.fontFamily || '').toLowerCase();
        const hasTnum = fvn.includes('tabular-nums') || ffs.includes('tnum') || /(mono|menlo|consolas|courier|jetbrains)/.test(fam);
        if (!hasTnum) out.non_tabular_numeric += 1;
      }
      document.body.setAttribute('data-figure-check', JSON.stringify(out));
    }, 60);
  });
})();
</script>
"""


@dataclass
class Result:
    page: Path
    png: Path | None = None
    pdf: Path | None = None
    record_path: Path | None = None
    size: tuple[int, int] | None = None
    findings: list[dict[str, str]] = field(default_factory=list)


def _playwright_revision(path: Path) -> int:
    for part in path.parts:
        if part.startswith("chromium_headless_shell-"):
            try:
                return int(part.rsplit("-", 1)[1])
            except ValueError:
                return 0
    return 0


def find_chrome() -> str | None:
    """Locate Chrome, Chromium, or a Playwright headless shell binary."""
    if configured := os.environ.get("CHROME"):
        return configured if os.access(configured, os.X_OK) else None
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if found := shutil.which(name):
            return found
    for path in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
    ):
        if Path(path).exists():
            return path
    pw_root = Path(os.environ.get("PLAYWRIGHT_BROWSERS_PATH", Path.home() / ".cache/ms-playwright"))
    if pw_root.exists():
        shells = [
            p
            for p in pw_root.glob("chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell")
            if os.access(p, os.X_OK)
        ]
        newest = max(shells, key=_playwright_revision, default=None)
        if newest is not None:
            return str(newest)
    return None


def _headless_flag(chrome: str) -> str:
    return "--headless" if Path(chrome).name == "chrome-headless-shell" else "--headless=new"


def run_chrome(chrome: str, args: list[str], url: str) -> subprocess.CompletedProcess[str]:
    with tempfile.TemporaryDirectory() as profile:
        return subprocess.run(
            [
                chrome,
                _headless_flag(chrome),
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                "--no-first-run",
                "--no-default-browser-check",
                f"--user-data-dir={profile}",
                "--virtual-time-budget=3000",
                *args,
                url,
            ],
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )


def _url_with_state(path: Path, state: str | None) -> str:
    uri = path.resolve().as_uri()
    if state:
        frag = state if state.startswith("#") else f"#{state}"
        return f"{uri}{frag}"
    return uri


def measure(chrome: str, page: Path, width: int, state: str | None = None) -> dict[str, Any]:
    """Open a copy of the page with the check script appended and read the DOM report."""
    source = page.read_text(encoding="utf-8")
    width_tag = f'<script>document.documentElement.dataset.targetWidth="{width}";</script>'
    checked = re.sub(r"</body>", lambda _m: width_tag + CHECK_SCRIPT + "</body>", source, count=1, flags=re.IGNORECASE)
    if checked == source:
        checked = source + width_tag + CHECK_SCRIPT
    probe = page.with_name(f".{page.stem}.check.html")
    probe.write_text(checked, encoding="utf-8")
    try:
        done = run_chrome(
            chrome,
            ["--dump-dom", f"--window-size={width},4000"],
            _url_with_state(probe, state),
        )
    finally:
        probe.unlink(missing_ok=True)
    found = re.search(r'data-figure-check="([^"]*)"', done.stdout)
    if done.returncode != 0 or found is None:
        detail = done.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(f"Chrome could not measure {page.name} (exit {done.returncode}): {detail[0]}")
    return json.loads(html.unescape(found.group(1)))


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    return struct.unpack(">II", header[16:24])


def _floor_for_width(width: int) -> float:
    if width <= 420:
        return float(TOKENS["width"]["phone"]["floor"])
    return float(TOKENS["width"]["notion"]["floor"])


def evaluate_dom_report(
    report: dict[str, Any],
    where: str,
    width: int,
    mode_override: str | None = None,
) -> list[dict[str, str]]:
    """Convert raw DOM measurements into structured error/note findings."""
    findings: list[dict[str, str]] = []
    record = report.get("record") if isinstance(report.get("record"), dict) else None
    mode = mode_override or (str(record.get("mode")) if record and record.get("mode") else "editorial")
    floor_px = _floor_for_width(width)

    for err in report.get("console_errors") or []:
        findings.append(_finding("error", where, f"console error: {err}", "console_error"))
    for fi in report.get("font_issues") or []:
        findings.append(_finding("error", where, str(fi), "missing_font"))

    content_w = int(report.get("width") or width)
    height = max(1, int(report.get("height") or 1))
    canvas_area = float(width * height)
    if content_w > width + 1:
        findings.append(
            _finding("error", where, f"content is {content_w} px wide, wider than {width} px window", "horizontal_overflow")
        )

    texts = report.get("texts") or []
    svg_texts = [t for t in texts if t.get("kind") == "svg"]
    for t in texts:
        size = float(t.get("size") or 0.0)
        s = str(t.get("s") or "")
        if size < floor_px - 0.3:
            findings.append(_finding("error", where, f"text {size:.1f} px below {floor_px} px floor: {s[:40]!r}", "small_text"))
        if t.get("kind") == "svg":
            if t["l"] < t["bl"] - 1.0 or t["r"] > t["br"] + 1.0 or t["t"] < t["bt"] - 1.0 or t["b"] > t["bb"] + 1.0:
                findings.append(_finding("error", where, f"clipped at figure edge: {s[:40]!r}", "clipped_text"))
        fg, bg = str(t.get("fg") or "#000000"), str(t.get("bg") or "#FFFFFF")
        if len(fg.lstrip("#")) == 6 and len(bg.lstrip("#")) == 6:
            ratio = contrast(fg, bg)
            lc = abs(apca_contrast(fg, bg))
            min_r = 3.0 if (size >= 24.0 or (size >= 18.7 and t.get("bold"))) else 4.5
            if ratio < min_r - 0.05:
                findings.append(_finding("error", where, f"low text contrast {ratio:.2f}:1 (< {min_r}:1, APCA |Lc|={lc:.0f}): {s[:40]!r}", "low_contrast"))
            elif lc < 30.0:
                findings.append(_finding("error", where, f"low APCA contrast |Lc|={lc:.0f} (< 30): {s[:40]!r}", "low_apca_contrast"))
            elif lc < 45.0 and size < 20.0:
                findings.append(_finding("note", where, f"borderline APCA contrast |Lc|={lc:.0f} (< 45): {s[:40]!r}", "low_apca_contrast"))

    for i in range(len(svg_texts)):
        for j in range(i + 1, len(svg_texts)):
            a, b = svg_texts[i], svg_texts[j]
            ov_w = min(a["r"], b["r"]) - max(a["l"], b["l"])
            ov_h = min(a["b"], b["b"]) - max(a["t"], b["t"])
            if ov_w > 1.5 and ov_h > 3.5:
                findings.append(_finding("error", where, f"labels overlap: {a['s']!r} and {b['s']!r}", "label_overlap"))

    # Text-card-wall check (HTML and SVG).
    cards = report.get("card_boxes") or []
    if len(cards) >= 3:
        area_frac = min(1.0, sum(float(c.get("area") or 0.0) for c in cards) / max(canvas_area, 1.0))
        if area_frac >= 0.50:
            lvl = "note" if mode == "explorer" else "error"
            findings.append(_finding(lvl, where, f"text-card wall: {len(cards)} prose boxes cover {area_frac * 100:.0f}% of canvas", "text_card_wall"))
        elif area_frac >= 0.25:
            findings.append(_finding("note", where, f"text boxes cover {area_frac * 100:.0f}% of canvas ({len(cards)} boxes)", "text_card_area"))

    # Pattern fills & high-chroma glare.
    mark_count = max(int(report.get("mark_count") or 0), 1)
    pat_count = int(report.get("pattern_count") or 0)
    if pat_count > 0:
        if pat_count / mark_count > 0.05:
            findings.append(_finding("error", where, f"pattern fill on {pat_count}/{mark_count} marks (>5%)", "dense_hatch"))
        else:
            findings.append(_finding("note", where, f"sparse pattern fill on {pat_count}/{mark_count} marks (<=5%)", "sparse_hatch"))

    chromatic_marks: set[str] = set()
    high_chroma_area = 0.0
    for item in report.get("fills") or []:
        hx = str(item.get("hex") or "").upper()
        area = float(item.get("area") or 0.0)
        if is_chromatic(hx):
            chromatic_marks.add(hx)
            if oklch(hx)[1] > 0.17:
                high_chroma_area += area
    if high_chroma_area / max(canvas_area, 1.0) >= 0.02:
        findings.append(_finding("note", where, "high-chroma fill (OKLCH C > 0.17) covers >= 2% of canvas", "high_chroma"))

    if int(report.get("non_tabular_numeric") or 0) >= 3:
        findings.append(
            _finding(
                "note",
                where,
                f"{int(report['non_tabular_numeric'])} numeric table/metric cells lack tabular-nums (or monospace)",
                "missing_tabular_nums",
            )
        )

    if record is not None:
        findings.extend(
            validate_record_semantics(
                record,
                where=where,
                visible_texts=[str(t.get("s") or "") for t in texts],
                chromatic_marks=chromatic_marks,
                observed_units=None,
            )
        )
    return findings


def render(chrome: str, page: Path, width: int, pdf: bool, state: str | None = None) -> Result:
    result = Result(page)
    report = measure(chrome, page, width, state=state)
    result.findings = evaluate_dom_report(report, str(page), width)

    height = max(1, int(report["height"]))
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", state.lstrip("#")).strip("-") if state else ""
    png = page.with_name(f"{page.stem}-{slug}.png") if slug else page.with_suffix(".png")
    shot_target = page
    temp_shot: Path | None = None
    if width < 500:
        # Full macOS Chrome enforces a 500 px minimum inner window width; pin body width for narrow captures.
        raw_html = page.read_text(encoding="utf-8")
        pin_css = f"<style>html,body{{max-width:{width}px;width:{width}px;}}</style>"
        pinned = re.sub(r"</head>", lambda _m: pin_css + "</head>", raw_html, count=1, flags=re.IGNORECASE)
        if pinned == raw_html:
            pinned = pin_css + raw_html
        temp_shot = page.with_name(f".{page.stem}.shot.html")
        temp_shot.write_text(pinned, encoding="utf-8")
        shot_target = temp_shot
    try:
        shot = run_chrome(
            chrome,
            [
                f"--window-size={width},{height}",
                "--force-device-scale-factor=2",
                f"--screenshot={png}",
            ],
            _url_with_state(shot_target, state),
        )
    finally:
        if temp_shot is not None:
            temp_shot.unlink(missing_ok=True)
    if shot.returncode != 0 or not png.exists():
        detail = shot.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(f"Chrome did not render {page.name} (exit {shot.returncode}): {detail[0]}")
    result.png, result.size = png, png_size(png)
    if result.size != (width * 2, height * 2):
        result.findings.append(
            _finding(
                "note",
                str(page),
                f"{png.name} is {result.size[0]}x{result.size[1]}, expected {width * 2}x{height * 2}",
                "viewport_size",
            )
        )

    if isinstance(report.get("record"), dict):
        rec_path = page.with_suffix(".figure.json")
        merged = dict(report["record"])
        if rec_path.exists():
            try:
                prev = json.loads(rec_path.read_text(encoding="utf-8"))
                if prev.get("look") and not merged.get("look"):
                    merged["look"] = prev["look"]
                if prev.get("note_answers") and not merged.get("note_answers"):
                    merged["note_answers"] = prev["note_answers"]
            except json.JSONDecodeError:
                pass
        merged.setdefault("tokens", TOKENS["version"])
        merged.setdefault("look", None)
        merged.setdefault("note_answers", {})
        merged["findings"] = result.findings
        rec_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
        result.record_path = rec_path

    if pdf:
        out = page.with_suffix(".pdf")
        printed = run_chrome(
            chrome,
            ["--no-pdf-header-footer", f"--print-to-pdf={out}"],
            _url_with_state(page, state),
        )
        if printed.returncode != 0 or not out.exists():
            result.findings.append(_finding("error", str(page), f"Chrome did not print {out.name}", "pdf_failed"))
        else:
            result.pdf = out
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pages", nargs="+", type=Path, help="HTML pages, each holding one figure or explorer")
    parser.add_argument("--width", type=int, default=720, help="drawn width in CSS px (default 720; 390 for phone)")
    parser.add_argument("--state", type=str, default=None, help="URL hash state for interactive explorer, e.g. '#timeline'")
    parser.add_argument("--pdf", action="store_true", help="also print each page to PDF")
    args = parser.parse_args()

    chrome = find_chrome()
    if chrome is None:
        print("Chrome, Chromium, or Playwright headless shell not found; set CHROME.", file=sys.stderr)
        return 2
    failed = False
    for page in args.pages:
        try:
            result = render(chrome, page, args.width, args.pdf, state=args.state)
        except (OSError, RuntimeError, subprocess.TimeoutExpired, ValueError) as error:
            print(f"{page}: {error}", file=sys.stderr)
            failed = True
            continue
        size = f"{result.size[0]}x{result.size[1]}" if result.size else "no PNG"
        rec_note = f" + {result.record_path.name}" if result.record_path else ""
        print(f"{result.png} {size}" + (f" + {result.pdf.name}" if result.pdf else "") + rec_note)
        for f in result.findings:
            print(f"  {f['level']} [{f.get('code', '')}]: {f['what']}", file=sys.stderr)
        failed = failed or any(f["level"] == "error" for f in result.findings)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
