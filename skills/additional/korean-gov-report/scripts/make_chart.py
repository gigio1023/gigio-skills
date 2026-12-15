#!/usr/bin/env python3
"""Write a one-hue SVG chart for the report template from a small JSON spec.

Usage: make_chart.py spec.json > chart.svg     # paste the output inside div.fig

Spec keys:
  type        "bar" (default), "hbar" or "line"
  categories  list of category labels, in display order
  series      list of {"name": str, "values": [number, ...]}; one series needs no name
  highlight   optional list of category labels drawn in the darkest shade (single series only)
  groups      optional list of {"label": str, "from": int, "to": int} bracketing categories (bar only)
  decimals    digits after the point in value labels (default 0)
  width, height   viewBox size in px (default 640 x 260; hbar grows with the category count)
  label       accessible name; use the figure caption

Bars start at zero. A line chart also starts at zero unless "ymin" is given. Every mark carries its value.
The plot area is framed and a legend sits in a ruled box, as in charts pasted into ministry reports.
The classes used here (bar, s1, s2, s3, hl, ln, dot, ax, frame, gl, val, sm, grp, lg) are styled in assets/template.html,
where chart text is 14px, about 10.5pt at A4 body width.
Standard library only.
"""
from __future__ import annotations

import json
import math
import sys
from html import escape
from pathlib import Path

FS = 14.0  # chart text size in viewBox px; keep in step with .chart text in the template


def nice_step(span: float, target: int = 4) -> float:
    raw = span / target if span > 0 else 1
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag


def fmt(v: float, decimals: int) -> str:
    return f"{v:,.{decimals}f}"


def text_w(s: str) -> float:
    return sum(FS if ord(c) > 0x2E7F else FS * 0.58 for c in s)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    kind = spec.get("type", "bar")
    cats = [str(c) for c in spec["categories"]]
    series = spec["series"]
    if kind not in ("bar", "hbar", "line") or not cats or not series:
        print("type must be bar, hbar or line, with categories and series", file=sys.stderr)
        return 2
    for s in series:
        if len(s["values"]) != len(cats):
            print("every series needs one value per category", file=sys.stderr)
            return 2
    if len(series) > 3:
        print("at most three series: one hue has three readable shades", file=sys.stderr)
        return 2
    dec = int(spec.get("decimals", 0))
    hl = set(spec.get("highlight", []))
    groups = spec.get("groups", []) if kind == "bar" else []
    n, k = len(cats), len(series)
    vals = [v for s in series for v in s["values"]]
    vmin = 0.0 if kind != "line" else float(spec.get("ymin", 0))
    step = nice_step(max(vals) * 1.08 - vmin)
    vmax = vmin + step * math.ceil((max(vals) * 1.08 - vmin) / step)
    W = float(spec.get("width", 640))
    out: list[str] = []
    legend = k > 1

    if kind == "hbar":
        left = max(text_w(c) for c in cats) + 12
        band = (FS + 9) * k + 8
        top = FS + 16 if legend else 6.0
        H = float(spec.get("height", top + band * n + FS + 12))
        right = W - text_w(fmt(max(vals), dec)) - 12
        x = lambda v: left + (v - vmin) / (vmax - vmin) * (right - left)
        v = vmin
        while v <= vmax + 1e-9:
            if v > vmin:
                out.append(f'<line class="gl" x1="{x(v):.1f}" y1="{top}" x2="{x(v):.1f}" y2="{H - FS - 8:.1f}"/>')
            out.append(f'<text x="{x(v):.1f}" y="{H - 4:.1f}" text-anchor="middle">{fmt(v, dec if step < 1 else 0)}</text>')
            v += step
        bh = (band - 6) / k
        for i, c in enumerate(cats):
            y0 = top + band * i + 3
            out.append(f'<text x="{left - 6:.1f}" y="{y0 + (band - 6) / 2 + FS / 3:.1f}" text-anchor="end">{escape(c)}</text>')
            for j, s in enumerate(series):
                val = s["values"][i]
                cls = "bar hl" if (k == 1 and c in hl) else ("bar" if k == 1 else f"s{j + 1}")
                out.append(f'<rect class="{cls}" x="{left:.1f}" y="{y0 + bh * j:.1f}" width="{max(x(val) - left, 0.3):.1f}" height="{bh - 1:.1f}"/>')
                out.append(f'<text class="val" x="{x(val) + 4:.1f}" y="{y0 + bh * j + bh / 2 + FS / 3:.1f}">{fmt(val, dec)}</text>')
        out.append(f'<rect class="frame" x="{left:.1f}" y="{top:.1f}" width="{right - left:.1f}" height="{H - FS - 8 - top:.1f}"/>')
    else:
        H = float(spec.get("height", 260))
        left = text_w(fmt(vmax, dec if step < 1 else 0)) + 12
        right, top = W - 2, (FS + 18 if legend else FS + 8)
        bottom = H - (2 * FS + 22 if groups else FS + 10)
        y = lambda v: bottom - (v - vmin) / (vmax - vmin) * (bottom - top)
        v = vmin
        while v <= vmax + 1e-9:
            if v > vmin:
                out.append(f'<line class="gl" x1="{left:.1f}" y1="{y(v):.1f}" x2="{right:.1f}" y2="{y(v):.1f}"/>')
            out.append(f'<text x="{left - 6:.1f}" y="{y(v) + FS / 3:.1f}" text-anchor="end">{fmt(v, dec if step < 1 else 0)}</text>')
            v += step
        band = (right - left) / n
        cx = lambda i: left + band * (i + 0.5)
        for i, c in enumerate(cats):
            out.append(f'<text x="{cx(i):.1f}" y="{bottom + FS + 3:.1f}" text-anchor="middle">{escape(c)}</text>')
        if kind == "bar":
            bw = band * (0.62 if k == 1 else 0.8) / k
            for i, c in enumerate(cats):
                x0 = cx(i) - bw * k / 2
                for j, s in enumerate(series):
                    val = s["values"][i]
                    cls = "bar hl" if (k == 1 and c in hl) else ("bar" if k == 1 else f"s{j + 1}")
                    out.append(f'<rect class="{cls}" x="{x0 + bw * j:.1f}" y="{y(val):.1f}" width="{bw - (1 if k > 1 else 0):.1f}" height="{max(bottom - y(val), 0.3):.1f}"/>')
                    tight = " sm" if text_w(fmt(val, dec)) * 1.07 > bw - 6 else ""  # keep neighbouring labels apart
                    out.append(f'<text class="val{tight}" x="{x0 + bw * j + bw / 2:.1f}" y="{y(val) - 4:.1f}" text-anchor="middle">{fmt(val, dec)}</text>')
            for g in groups:
                x1, x2 = left + band * g["from"] + 3, left + band * (g["to"] + 1) - 3
                out.append(f'<path class="ax" fill="none" d="M{x1:.1f} {bottom + FS + 8:.1f}v4H{x2:.1f}v-4"/>')
                out.append(f'<text class="grp" x="{(x1 + x2) / 2:.1f}" y="{bottom + 2 * FS + 14:.1f}" text-anchor="middle">{escape(g["label"])}</text>')
        else:
            for j, s in enumerate(series):
                pts = " ".join(f"{cx(i):.1f},{y(val):.1f}" for i, val in enumerate(s["values"]))
                out.append(f'<polyline class="ln{" s2" if j else ""}" points="{pts}"/>')
                for i, val in enumerate(s["values"]):
                    out.append(f'<circle class="dot" cx="{cx(i):.1f}" cy="{y(val):.1f}" r="3.4"/>')
                    dy = -7 if j == 0 else FS + 5
                    out.append(f'<text class="val" x="{cx(i):.1f}" y="{y(val) + dy:.1f}" text-anchor="middle">{fmt(val, dec)}</text>')
        out.append(f'<rect class="frame" x="{left:.1f}" y="{top:.1f}" width="{right - left:.1f}" height="{bottom - top:.1f}"/>')
    if legend:
        items: list[str] = []
        lx = W - 8
        for j in range(k - 1, -1, -1):
            name = str(series[j].get("name", f"series {j + 1}"))
            lx -= text_w(name)
            items.append(f'<text x="{lx:.1f}" y="{FS + 1:.1f}">{escape(name)}</text>')
            lx -= 18
            if kind == "line":
                items.append(f'<line class="ln{" s2" if j else ""}" x1="{lx:.1f}" y1="{FS / 2 + 3:.1f}" x2="{lx + 13:.1f}" y2="{FS / 2 + 3:.1f}"/>')
            else:
                items.append(f'<rect class="s{j + 1}" x="{lx:.1f}" y="4" width="12" height="11"/>')
            lx -= 14
        out.append(f'<rect class="lg" x="{lx + 6:.1f}" y="0.5" width="{W - lx - 7:.1f}" height="{FS + 7:.1f}"/>')
        out.extend(items)
    label = escape(str(spec.get("label", "chart")), quote=True)
    print(f'<svg class="chart" viewBox="0 0 {W:g} {H:g}" role="img" aria-label="{label}">')
    print("\n".join("  " + line for line in out))
    print("</svg>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
