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
  width, height   viewBox size in px (default 640 x 240; hbar grows with the category count)
  label       accessible name; use the figure caption

Bars start at zero. A line chart also starts at zero unless "ymin" is given. Every mark carries its value.
The classes used here (bar, s1, s2, s3, hl, ln, dot, ax, gl, val, grp) are styled in assets/template.html.
Standard library only.
"""
from __future__ import annotations

import json
import math
import sys
from html import escape
from pathlib import Path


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
    return sum(10.5 if ord(c) > 0x2E7F else 6.0 for c in s)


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
        left = max(text_w(c) for c in cats) + 10
        band = 20.0 * k + 6
        top = 18.0 if legend else 6.0
        H = float(spec.get("height", top + band * n + 20))
        right = W - 44
        x = lambda v: left + (v - vmin) / (vmax - vmin) * (right - left)
        v = vmin
        while v <= vmax + 1e-9:
            if v > vmin:
                out.append(f'<line class="gl" x1="{x(v):.1f}" y1="{top}" x2="{x(v):.1f}" y2="{H - 18:.1f}"/>')
            out.append(f'<text x="{x(v):.1f}" y="{H - 5:.1f}" text-anchor="middle">{fmt(v, dec if step < 1 else 0)}</text>')
            v += step
        bh = (band - 6) / k
        for i, c in enumerate(cats):
            y0 = top + band * i + 3
            out.append(f'<text x="{left - 6:.1f}" y="{y0 + (band - 6) / 2 + 3:.1f}" text-anchor="end">{escape(c)}</text>')
            for j, s in enumerate(series):
                val = s["values"][i]
                cls = "bar hl" if (k == 1 and c in hl) else ("bar" if k == 1 else f"s{j + 1}")
                out.append(f'<rect class="{cls}" x="{left:.1f}" y="{y0 + bh * j:.1f}" width="{max(x(val) - left, 0.3):.1f}" height="{bh - 1:.1f}"/>')
                out.append(f'<text class="val" x="{x(val) + 4:.1f}" y="{y0 + bh * j + bh / 2 + 3:.1f}">{fmt(val, dec)}</text>')
        out.append(f'<line class="ax" x1="{left:.1f}" y1="{top}" x2="{left:.1f}" y2="{H - 18:.1f}"/>')
    else:
        H = float(spec.get("height", 240))
        left = text_w(fmt(vmax, dec if step < 1 else 0)) + 12
        right, top = W - 10, (22.0 if legend else 12.0)
        bottom = H - (34 if groups else 20)
        y = lambda v: bottom - (v - vmin) / (vmax - vmin) * (bottom - top)
        v = vmin
        while v <= vmax + 1e-9:
            if v > vmin:
                out.append(f'<line class="gl" x1="{left:.1f}" y1="{y(v):.1f}" x2="{right:.1f}" y2="{y(v):.1f}"/>')
            out.append(f'<text x="{left - 5:.1f}" y="{y(v) + 3:.1f}" text-anchor="end">{fmt(v, dec if step < 1 else 0)}</text>')
            v += step
        band = (right - left) / n
        cx = lambda i: left + band * (i + 0.5)
        for i, c in enumerate(cats):
            out.append(f'<text x="{cx(i):.1f}" y="{bottom + 13:.1f}" text-anchor="middle">{escape(c)}</text>')
        if kind == "bar":
            bw = band * (0.62 if k == 1 else 0.8) / k
            for i, c in enumerate(cats):
                x0 = cx(i) - bw * k / 2
                for j, s in enumerate(series):
                    val = s["values"][i]
                    cls = "bar hl" if (k == 1 and c in hl) else ("bar" if k == 1 else f"s{j + 1}")
                    out.append(f'<rect class="{cls}" x="{x0 + bw * j:.1f}" y="{y(val):.1f}" width="{bw - (1 if k > 1 else 0):.1f}" height="{max(bottom - y(val), 0.3):.1f}"/>')
                    out.append(f'<text class="val" x="{x0 + bw * j + bw / 2:.1f}" y="{y(val) - 3.5:.1f}" text-anchor="middle">{fmt(val, dec)}</text>')
            for g in groups:
                x1, x2 = left + band * g["from"] + 3, left + band * (g["to"] + 1) - 3
                out.append(f'<path class="ax" fill="none" d="M{x1:.1f} {bottom + 18:.1f}v4H{x2:.1f}v-4"/>')
                out.append(f'<text class="grp" x="{(x1 + x2) / 2:.1f}" y="{bottom + 32:.1f}" text-anchor="middle">{escape(g["label"])}</text>')
        else:
            for j, s in enumerate(series):
                pts = " ".join(f"{cx(i):.1f},{y(val):.1f}" for i, val in enumerate(s["values"]))
                out.append(f'<polyline class="ln{" s2" if j else ""}" points="{pts}"/>')
                for i, val in enumerate(s["values"]):
                    out.append(f'<circle class="dot" cx="{cx(i):.1f}" cy="{y(val):.1f}" r="2.6"/>')
                    dy = -6 if j == 0 else 13
                    out.append(f'<text class="val" x="{cx(i):.1f}" y="{y(val) + dy:.1f}" text-anchor="middle">{fmt(val, dec)}</text>')
        out.append(f'<line class="ax" x1="{left:.1f}" y1="{bottom:.1f}" x2="{right:.1f}" y2="{bottom:.1f}"/>')
    if legend:
        lx = W - 10
        for j in range(k - 1, -1, -1):
            name = str(series[j].get("name", f"series {j + 1}"))
            lx -= text_w(name)
            out.append(f'<text x="{lx:.1f}" y="11">{escape(name)}</text>')
            lx -= 14
            if kind == "line":
                out.append(f'<line class="ln{" s2" if j else ""}" x1="{lx:.1f}" y1="8" x2="{lx + 10:.1f}" y2="8"/>')
            else:
                out.append(f'<rect class="s{j + 1}" x="{lx:.1f}" y="3" width="10" height="9"/>')
            lx -= 12
    label = escape(str(spec.get("label", "chart")), quote=True)
    print(f'<svg class="chart" viewBox="0 0 {W:g} {H:g}" role="img" aria-label="{label}">')
    print("\n".join("  " + line for line in out))
    print("</svg>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
