"""Optional token-backed SVG helpers for custom figures in gigio-figures v3.

Reads mode, entity, accent, and typography tokens directly from assets/tokens.json.
Render generated HTML pages at 2x with render.py. Python 3.10+ stdlib only.
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path
from typing import Any

_ROOT = Path(__file__).resolve().parents[1]
TOKENS: dict[str, Any] = json.loads((_ROOT / "assets/tokens.json").read_text(encoding="utf-8"))
ENTITY: dict[str, dict[str, Any]] = TOKENS["entity"]
ACCENT: dict[str, str] = TOKENS["accent"]


def mode_tokens(mode: str = "editorial") -> dict[str, Any]:
    cfg = dict(TOKENS["mode"][mode])
    if "inherits" in cfg:
        base = dict(TOKENS["mode"][cfg["inherits"]])
        base.update({k: v for k, v in cfg.items() if k != "inherits"})
        return base
    return cfg


def width_tokens(width: str = "notion") -> dict[str, Any]:
    return dict(TOKENS["width"][width])


def font_stack(mode: str = "editorial") -> str:
    kind = mode_tokens(mode)["font"]
    names = TOKENS["font"][kind]
    fallback = "Georgia, serif" if kind == "serif" else "system-ui, sans-serif"
    return ", ".join(f"'{n}'" if " " in n else n for n in names) + f", {fallback}"


_ED = mode_tokens("editorial")
_NW = width_tokens("notion")

WIDTH = _NW["css_px"]
PHONE = width_tokens("phone")["css_px"]
FONT = font_stack("editorial")
INK = _ED["ink"]
MUTE = _ED["mute"]
RULE = _ED["rule"]
CANVAS = _ED["canvas"]
NEUTRAL = _ED["neutral"]
NEUTRAL_LIGHT = _ED["neutral_light"]
ACCENT_MARK = ACCENT["mark"]
ACCENT_WASH = ACCENT["wash"]

SIZE_TITLE = _NW["title"]
SIZE_NAME = _NW["name"]
SIZE_VALUE = _NW["value"]
SIZE_NOTE = _NW["note"]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def text_width(s: str, size: float, *, weight: int = 500) -> float:
    w = 0.0
    for ch in s:
        if ord(ch) >= 0x1100:
            w += 0.92
        elif ch in "il.,:;|!'":
            w += 0.28
        elif ch == " ":
            w += 0.27
        elif ch.isupper() or ch in "%mwMW":
            w += 0.68
        else:
            w += 0.55
    return w * size * (1.06 if weight >= 700 else 1.0)


def text(
    x: float,
    y: float,
    s: str,
    *,
    size: float = SIZE_VALUE,
    weight: int = 500,
    fill: str = INK,
    anchor: str = "start",
) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
        f'text-anchor="{anchor}">{esc(s)}</text>'
    )


def rect(x: float, y: float, w: float, h: float, fill: str, *, r: float = 0) -> str:
    if w <= 0 or h <= 0:
        return ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"/>'


def line(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str,
    *,
    width: float = 1.0,
    dash: str = "",
    cap: str = "butt",
) -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" '
        f'stroke-width="{width}" stroke-linecap="{cap}"{dash_attr}/>'
    )


def circle(cx: float, cy: float, r: float, fill: str, *, ring: str = CANVAS) -> str:
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{ring}" stroke-width="1.8"/>'


def arrow_defs(stroke: str = ACCENT_MARK) -> str:
    return (
        f'<defs><marker id="chevron" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" '
        f'stroke="{stroke}" stroke-width="1.6"/></marker></defs>'
    )


def arrow(d: str, *, stroke: str = ACCENT_MARK, dash: str = "") -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="1.6"{dash_attr} '
        f'marker-end="url(#chevron)"/>'
    )


def unit_positions(
    n: float,
    per_row: int,
    size: float = 10.0,
    gap: float = 2.0,
) -> list[tuple[float, float, float]]:
    """Return (x, y, fraction) for unit/waffle fields, keeping exact fractional widths."""
    if n <= 0 or per_row <= 0:
        return []
    full = int(math.floor(n))
    rem = n - full
    step = size + gap
    out = [((i % per_row) * step, (i // per_row) * step, 1.0) for i in range(full)]
    if rem > 1e-6:
        out.append(((full % per_row) * step, (full // per_row) * step, rem))
    return out


def frame(
    title: str,
    key: str = "",
    conditions: str = "",
    *,
    width: float = WIDTH,
    height: float = 360,
    pad: float = 24,
    mode: str = "editorial",
) -> str:
    """Return editorial title, reading key, and condition footer SVG text elements."""
    m = mode_tokens(mode)
    if m.get("words") == "caption":
        return ""
    parts = [text(pad, pad + SIZE_TITLE, title, size=SIZE_TITLE, weight=700, fill=m["ink"])]
    if key:
        parts.append(text(pad, pad + SIZE_TITLE + 22, key, size=SIZE_NOTE, fill=m["mute"]))
    if conditions:
        parts.append(text(pad, height - 14, conditions, size=SIZE_NOTE, fill=m["mute"]))
    return "".join(parts)


def svg(
    body: str,
    height: float,
    *,
    width: float = WIDTH,
    mode: str = "editorial",
    background: str | None = None,
    required_font: str | None = None,
) -> str:
    m = mode_tokens(mode)
    bg = background or m["canvas"]
    font = font_stack(mode)
    font_check = f' data-required-font="{esc(required_font)}"' if required_font else ""
    h = round(height)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" '
        f'viewBox="0 0 {width} {h}" font-family="{esc(font)}"{font_check} '
        f'style="font-variant-ligatures:none;max-width:100%;height:auto">'
        f"{rect(0, 0, width, h, esc(bg))}{body}</svg>"
    )


def record_script(record: dict[str, Any]) -> str:
    """Embed figure metadata JSON so render.py writes an audited .figure.json record."""
    return f'<script type="application/json" id="figure-record">{json.dumps(record, ensure_ascii=False)}</script>'


def entity_color(name: str, part: str = "mark", mode: str = "editorial") -> str:
    """Resolve an entity hue (blue/green/plum) for light or dark polarity."""
    ent = ENTITY[name]
    if mode_tokens(mode).get("polarity") == "dark":
        return str(ent.get(f"dark_{part}") or ent.get("dark_mark") or ent["mark"])
    return str(ent.get(part) or ent["mark"])


def accent_color(part: str = "mark", mode: str = "editorial") -> str:
    """Resolve the focal terracotta accent for light or dark polarity."""
    if mode_tokens(mode).get("polarity") == "dark":
        return str(ACCENT.get(f"dark_{part}") or ACCENT.get("dark_mark") or ACCENT["mark"])
    return str(ACCENT.get(part) or ACCENT["mark"])


def page(body_html: str, *, mode: str = "editorial", record: dict[str, Any] | None = None) -> str:
    bg = mode_tokens(mode)["canvas"]
    rec = record_script(record) if record is not None else ""
    return (
        f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:{bg}}}'
        f"svg{{display:block}}.tnum{{font-variant-numeric:tabular-nums}}</style></head><body>{body_html}{rec}</body></html>"
    )


def save(path: Path, body_html: str, *, mode: str = "editorial", record: dict[str, Any] | None = None) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page(body_html, mode=mode, record=record), encoding="utf-8")
    return path
