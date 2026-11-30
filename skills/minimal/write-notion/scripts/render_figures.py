#!/usr/bin/env python3
"""Draw the six example Notion figures as HTML with inline SVG and render each to a 2x PNG.

Each figure kind follows the borrowed form in references/figures.md and shares one set of
tokens: Pretendard, one accent, filled panels instead of outlines, noun phrases only, and a
baked opaque background. Copy a function, replace its data, and rerun.

Usage:
    python3 render_figures.py --out <dir> [--only timeline verdict ...] [--html-only]

Needs Python 3.10+ and, for PNG output, Google Chrome or Chromium (found on PATH, at the
macOS application path, or through the CHROME environment variable). Without Pretendard
installed, the text falls back to Noto Sans KR, Apple SD Gothic Neo, or the system sans.
"""

from __future__ import annotations

import argparse
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

WIDTH = 720  # Notion's content column is about 700 px; rendered at 2x this is 1440 px.

FONT = "Pretendard, 'Pretendard Variable', 'Noto Sans KR', 'Apple SD Gothic Neo', system-ui, sans-serif"
INK = "#1f1e1b"
MUTE = "#73716a"
GRID = "#e3e1d8"
NEUTRAL = "#d9d6cc"  # every comparison item and every non-focus mark
NEUTRAL_DARK = "#a8a498"
PANEL = "#efede6"  # group fill on a white background
CARD = "#ffffff"
ACCENT = "#d97757"  # the one subject of the figure
ACCENT_TINT = "#efc2ad"  # an earlier version of the same subject
COUNTS = "#d7ead0"  # binary meaning only: counts, passes
DOES_NOT_COUNT = "#f2d3cc"  # binary meaning only: does not count, fails
WHITE = "#ffffff"
IVORY = "#f5f4ed"


@dataclass(frozen=True)
class Figure:
    name: str
    height: int
    background: str
    svg_body: str


def text(x: float, y: float, s: str, *, size: float = 13, weight: int = 500, fill: str = INK,
         anchor: str = "start") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def rect(x: float, y: float, w: float, h: float, fill: str, *, r: float = 0) -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"/>'


def line(x1: float, y1: float, x2: float, y2: float, stroke: str, *, width: float = 1.5,
         dash: str = "") -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
            f'stroke-width="{width}"{dash_attr}/>')


def arrow(d: str, *, dash: str = "") -> str:
    """An open-chevron arrow along an SVG path, in the warm gray of the neutral ramp."""
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{NEUTRAL_DARK}" stroke-width="1.5"{dash_attr} '
            f'marker-end="url(#chevron)"/>')


ARROW_DEFS = (f'<defs><marker id="chevron" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
              f'markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" '
              f'stroke="{NEUTRAL_DARK}" stroke-width="1.6"/></marker></defs>')


def timeline() -> Figure:
    """Schedule: Anthropic postmortem timeline. One lane per workstream, dots for events,
    labels above the dots, a shared date axis, and the accent only on the lane in focus."""
    days = 30
    x0, x1 = 160.0, 690.0

    def x(day: float) -> float:
        return x0 + (x1 - x0) * day / days

    # (lane, start, end, planned_from, focus, events as (day, label, key))
    lanes = [
        ("Current system", 0, 12, None, False, [(0, "Freeze", False), (12, "Retired", False)]),
        ("New system", 5, 30, None, True,
         [(5, "Pilot", False), (14, "Cutover", True), (25, "General availability", False)]),
        ("Security review", 2, 30, 16, False,
         [(2, "Scoping", False), (16, "Report", False), (30, "Retest", False)]),
    ]
    parts: list[str] = []
    top, gap = 52, 66
    axis_y = top + gap * (len(lanes) - 1) + 36
    for i, (name, start, end, planned_from, focus, events) in enumerate(lanes):
        y = top + i * gap
        parts.append(text(24, y + 5, name, size=13.5, weight=600))
        color = ACCENT if focus else NEUTRAL
        solid_end = planned_from if planned_from is not None else end
        parts.append(line(x(start), y, x(solid_end), y, color, width=3 if focus else 2))
        if planned_from is not None:
            parts.append(line(x(planned_from), y, x(end), y, NEUTRAL, width=2, dash="3 5"))
        for day, label, key in events:
            dot = ACCENT if focus else NEUTRAL_DARK
            parts.append(f'<circle cx="{x(day):.1f}" cy="{y}" r="{6 if key else 4.5}" fill="{dot}"/>')
            anchor = "end" if day == days else "start" if day == 0 else "middle"
            parts.append(text(x(day), y - 13, label, size=13 if key else 12, weight=700 if key else 500,
                              fill=ACCENT if key else INK, anchor=anchor))
            if key:
                parts.append(line(x(day), y + 8, x(day), axis_y, ACCENT, width=1, dash="2 3"))
    parts.append(line(x0, axis_y, x1, axis_y, GRID, width=1))
    for day, label in [(0, "Nov 3"), (7, "Nov 10"), (14, "Nov 17"), (21, "Nov 24"), (28, "Dec 1")]:
        parts.append(text(x(day), axis_y + 20, label, size=11.5, fill=INK if day == 14 else MUTE,
                          weight=700 if day == 14 else 500, anchor="middle"))
    return Figure("timeline", axis_y + 36, IVORY, "".join(parts))


def verdict() -> Figure:
    """Decision rule: Google Research in-scope and out-of-scope lists. One column per case,
    pale green bars for what counts and pale red bars for what does not."""
    cases = [
        ("Data exposure", "Secret in output", "Public data only"),
        ("Unsafe action", "Action executes", "Text reply only"),
        ("Injection", "Payload runs", "Blocked by filter"),
    ]
    label_w, pad, gap = 96, 20, 12
    col_w = (WIDTH - label_w - 2 * pad - 2 * gap) / 3
    parts: list[str] = [text(pad, 92, "Counts", size=12.5, weight=700),
                        text(pad, 146, "Does not", size=12.5, weight=700, fill=MUTE),
                        text(pad, 162, "count", size=12.5, weight=700, fill=MUTE)]
    for i, (case, counts, does_not) in enumerate(cases):
        cx = pad + label_w + i * (col_w + gap)
        parts.append(rect(cx, 20, col_w, 168, PANEL, r=8))
        parts.append(text(cx + 14, 46, case, size=14, weight=700))
        parts.append(rect(cx + 12, 70, col_w - 24, 34, COUNTS, r=4))
        parts.append(text(cx + 24, 92, counts, size=13))
        parts.append(rect(cx + 12, 132, col_w - 24, 34, DOES_NOT_COUNT, r=4))
        parts.append(text(cx + 24, 154, does_not, size=13))
    return Figure("verdict", 208, WHITE, "".join(parts))


def architecture() -> Figure:
    """Structure and flow: Anthropic multi-agent research system. Unoutlined panels for owners,
    one tint for components, the accent on the component in focus, labels on the arrows."""
    parts: list[str] = [ARROW_DEFS]
    parts.append(rect(20, 20, 164, 250, PANEL, r=14))
    parts.append(text(36, 44, "Client", size=12.5, weight=700, fill=MUTE))
    parts.append(rect(204, 20, 496, 250, PANEL, r=14))
    parts.append(text(220, 44, "Backend", size=12.5, weight=700, fill=MUTE))

    def card(x: float, y: float, w: float, label: str, focus: bool = False) -> None:
        parts.append(rect(x, y, w, 46, ACCENT if focus else CARD, r=10))
        parts.append(text(x + w / 2, y + 28, label, size=13.5, weight=600,
                          fill=WHITE if focus else INK, anchor="middle"))

    card(40, 96, 124, "Web app")
    card(320, 96, 160, "Lead agent", focus=True)
    card(548, 96, 132, "Memory")
    for i in range(3):
        card(220 + i * 164, 200, 132, "Subagent")
    parts.append(arrow("M164 110 H316"))
    parts.append(text(240, 102, "Request", size=11.5, fill=MUTE, anchor="middle"))
    parts.append(arrow("M320 132 H168"))
    parts.append(text(240, 150, "Report", size=11.5, fill=MUTE, anchor="middle"))
    parts.append(arrow("M480 119 H544", dash="4 4"))
    parts.append(text(514, 88, "Read, write", size=11.5, fill=MUTE, anchor="middle"))
    for i in range(3):
        cx = 220 + i * 164 + 66
        parts.append(arrow(f"M400 142 V170 H{cx} V196"))
    return Figure("architecture", 290, IVORY, "".join(parts))


def waterfall() -> Figure:
    """Run time and steps: Linear CI job-step waterfall. One row per step, each bar starting
    where the previous step ended, duration at the right, same time scale for both runs."""
    runs = [
        ("Before", False, [("Install", 130), ("Build", 220), ("Test", 410), ("Package", 90)]),
        ("After", True, [("Install", 40), ("Build", 110), ("Test", 185), ("Package", 30)]),
    ]
    longest = max(sum(s for _, s in steps) for _, _, steps in runs)
    bar_x0, bar_x1 = 120.0, 610.0
    scale = (bar_x1 - bar_x0) / longest

    def duration(seconds: int) -> str:
        return f"{seconds // 60}m {seconds % 60:02d}s" if seconds >= 60 else f"{seconds}s"

    parts: list[str] = []
    y = 34
    for name, focus, steps in runs:
        total = sum(s for _, s in steps)
        parts.append(text(24, y, name, size=14, weight=700))
        parts.append(text(WIDTH - 24, y, duration(total), size=14, weight=700,
                          fill=ACCENT if focus else INK, anchor="end"))
        y += 14
        start = 0
        for step, seconds in steps:
            parts.append(text(24, y + 16, step, size=12.5, fill=MUTE))
            parts.append(rect(bar_x0 + start * scale, y + 5, max(seconds * scale, 3), 16,
                              ACCENT if focus else NEUTRAL, r=3))
            parts.append(text(WIDTH - 24, y + 17, duration(seconds), size=12, fill=MUTE, anchor="end"))
            start += seconds
            y += 26
        y += 34
    return Figure("waterfall", y - 20, WHITE, "".join(parts))


def comparison() -> Figure:
    """Evaluation comparison: Gemini and Anthropic launch bars. The subject in the accent, an
    earlier version in its tint, every other system in one gray, values on top, no y-axis."""
    bars = [("Our agent", "v2.1", 71.4, ACCENT), ("Our agent", "v2.0", 63.0, ACCENT_TINT),
            ("Baseline A", "open source", 58.2, NEUTRAL), ("Baseline B", "open source", 49.7, NEUTRAL),
            ("Baseline C", "commercial", 41.3, NEUTRAL)]
    base_y, plot_h, bar_w = 236.0, 176.0, 64.0
    slot = (WIDTH - 48) / len(bars)
    parts: list[str] = [text(24, 28, "Solved tasks (%)", size=12, fill=MUTE)]
    for i, (name, detail, value, color) in enumerate(bars):
        cx = 24 + slot * i + slot / 2
        h = plot_h * value / 100  # bars start at zero
        parts.append(f'<path d="M{cx - bar_w / 2:.1f} {base_y} V{base_y - h + 6:.1f} '
                     f'q0 -6 6 -6 H{cx + bar_w / 2 - 6:.1f} q6 0 6 6 V{base_y}" fill="{color}"/>')
        parts.append(text(cx, base_y - h - 9, f"{value:.1f}", size=15, weight=700, anchor="middle"))
        parts.append(text(cx, base_y + 22, name, size=13, weight=600, anchor="middle"))
        parts.append(text(cx, base_y + 39, detail, size=11.5, fill=MUTE, anchor="middle"))
    parts.append(line(24, base_y, WIDTH - 24, base_y, NEUTRAL_DARK, width=1))
    return Figure("comparison", int(base_y) + 56, WHITE, "".join(parts))


def before_after() -> Figure:
    """Before and after: Google Research paired bars, with the Linear-style key that carries the
    unit. After in the accent on top, before in gray below, one shared scale, values at bar ends."""
    rows = [("Build", 14.2, 6.1), ("Test suite", 9.8, 4.4), ("Deploy", 6.5, 5.9)]
    top = max(max(b, a) for _, b, a in rows)
    bar_x0, bar_x1 = 150.0, 620.0
    scale = (bar_x1 - bar_x0) / top
    parts: list[str] = [
        rect(24, 18, 10, 10, ACCENT, r=2), text(40, 27, "After", size=12),
        rect(88, 18, 10, 10, NEUTRAL, r=2), text(104, 27, "Before", size=12),
        text(WIDTH - 24, 27, "Minutes, lower is better", size=12, fill=MUTE, anchor="end"),
    ]
    y = 52
    for name, before, after in rows:
        parts.append(text(24, y + 24, name, size=13.5, weight=600))
        for value, color, bold in [(after, ACCENT, True), (before, NEUTRAL, False)]:
            w = value * scale
            parts.append(rect(bar_x0, y, w, 18, color, r=3))
            parts.append(text(bar_x0 + w + 8, y + 14, f"{value:.1f}", size=13 if bold else 12,
                              weight=700 if bold else 500, fill=INK if bold else MUTE))
            y += 22
        y += 22
    return Figure("before-after", y, WHITE, "".join(parts))


FIGURES: dict[str, Callable[[], Figure]] = {
    "timeline": timeline,
    "verdict": verdict,
    "architecture": architecture,
    "waterfall": waterfall,
    "comparison": comparison,
    "before-after": before_after,
}


def to_html(fig: Figure) -> str:
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;'
            f'background:{fig.background}}}svg{{display:block}}</style></head><body>'
            f'<svg width="{WIDTH}" height="{fig.height}" viewBox="0 0 {WIDTH} {fig.height}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" '
            f'style="font-variant-numeric:tabular-nums">{rect(0, 0, WIDTH, fig.height, fig.background)}'
            f'{fig.svg_body}</svg></body></html>')


def find_chrome() -> str | None:
    if configured := os.environ.get("CHROME"):
        return configured if os.access(configured, os.X_OK) else None
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if found := shutil.which(name):
            return found
    for path in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if Path(path).exists():
            return path
    return None


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    return struct.unpack(">II", header[16:24])


def render_png(chrome: str, html_path: Path, png_path: Path, height: int) -> None:
    """Screenshot the page at device scale 2 in a throwaway profile, then check the pixel size."""
    with tempfile.TemporaryDirectory() as profile:
        result = subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
             f"--user-data-dir={profile}", f"--window-size={WIDTH},{height}",
             "--force-device-scale-factor=2", "--virtual-time-budget=2000",
             f"--screenshot={png_path}", html_path.resolve().as_uri()],
            capture_output=True, text=True, timeout=60, check=False)
    if result.returncode != 0 or not png_path.exists():
        detail = result.stderr.strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError(f"Chrome did not render {html_path.name} (exit {result.returncode}): {detail[0]}")
    size = png_size(png_path)
    if size != (WIDTH * 2, height * 2):
        raise RuntimeError(f"{png_path.name} is {size[0]}x{size[1]}, expected "
                           f"{WIDTH * 2}x{height * 2}; this Chrome sizes headless windows differently")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, required=True, help="directory for the HTML and PNG files")
    parser.add_argument("--only", nargs="+", choices=sorted(FIGURES), help="render only these figures")
    parser.add_argument("--html-only", action="store_true", help="write HTML without rendering PNG")
    args = parser.parse_args()

    chrome = None if args.html_only else find_chrome()
    if not args.html_only and chrome is None:
        print("Chrome or Chromium not found; set CHROME to an executable browser binary or pass --html-only.",
              file=sys.stderr)
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    for name in args.only or list(FIGURES):
        fig = FIGURES[name]()
        html_path = args.out / f"{fig.name}.html"
        html_path.write_text(to_html(fig), encoding="utf-8")
        if chrome is None:
            print(html_path)
            continue
        png_path = args.out / f"{fig.name}.png"
        try:
            render_png(chrome, html_path, png_path, fig.height)
        except RuntimeError as error:
            print(error, file=sys.stderr)
            return 1
        print(png_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
