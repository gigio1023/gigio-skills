"""Optional Matplotlib helper & token provider for gigio-figures v3.

Builds rcParams directly from assets/tokens.json (supporting editorial sans, paper serif,
subject-consistent colors, unit grids, and non-blocking figure checking).
"""

from __future__ import annotations

import json
import math
import textwrap
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm
from matplotlib.axes import Axes
from matplotlib.figure import Figure

import audit_figure
from colormath import contrast

ROOT: Path = Path(__file__).resolve().parents[1]
TOKENS: dict[str, Any] = json.loads(
    (ROOT / "assets/tokens.json").read_text(encoding="utf-8")
)
ENTITY: dict[str, dict[str, Any]] = TOKENS["entity"]
ACCENT: dict[str, str] = TOKENS["accent"]
STATUS: dict[str, str] = TOKENS["status"]
_STATE: dict[str, Any] = {
    "mode": "editorial",
    "mode_cfg": audit_figure.resolve_mode("editorial"),
    "width": "notion",
    "width_cfg": audit_figure.resolve_width("notion"),
    "colors": {},
    "extra_colors": {},
    "palette": None,
    "accent": ACCENT["mark"],
}


def _covers(family: str, char: str) -> bool:
    try:
        path = fm.findfont(fm.FontProperties(family=family), fallback_to_default=False)
    except ValueError:
        return False
    return fm.get_font(path).get_char_index(ord(char)) != 0


def _px_to_pt(px: float, scale: float = 1.0) -> float:
    return px * (72.0 / 96.0) * scale


def _resolve_color_spec(
    spec: str,
    part: str = "mark",
    mode_cfg: dict[str, Any] | None = None,
) -> str:
    cfg = mode_cfg or _STATE["mode_cfg"]
    is_dark = cfg.get("polarity") == "dark"
    dark_key = f"dark_{part}"
    if spec in ENTITY:
        ent = ENTITY[spec]
        if is_dark:
            return str(ent.get(dark_key) or ent.get("dark_mark") or ent["mark"])
        return str(ent.get(part) or ent["mark"])
    if spec == "accent":
        if is_dark:
            return str(ACCENT.get(dark_key) or ACCENT.get("dark_mark") or ACCENT["mark"])
        return str(ACCENT.get(part) or ACCENT["mark"])
    if spec in STATUS:
        return str(STATUS[spec])
    return spec


def use(
    mode: str = "editorial",
    width: str = "notion",
    colors: dict[str, str] | None = None,
    canvas: str | None = None,
    hangul: bool | str = "auto",
) -> dict[str, Any]:
    """Configure Matplotlib fonts, canvas, and sizes directly from tokens.json.

    hangul="auto" prefers Hangul-capable fonts when installed without crashing on
    Latin-only hosts (audit_figure.live still catches any actual missing Hangul glyph).
    Pass hangul=True to require a Hangul font upfront, or hangul=False for Latin-first math glyphs.
    """
    m = audit_figure.resolve_mode(mode)
    w = audit_figure.resolve_width(width)
    font_kind = m["font"]
    installed = {f.name for f in fm.fontManager.ttflist}
    stack = [name for name in TOKENS["font"][font_kind] if name in installed]
    if hangul is not False and not any(_covers(name, "가") for name in stack):
        # Fallback to sans stack if serif Hangul font is missing on Linux/macOS.
        alt_stack = [name for name in TOKENS["font"]["sans"] if name in installed]
        stack = stack + [n for n in alt_stack if n not in stack]
        if hangul is True and not any(_covers(name, "가") for name in stack):
            raise RuntimeError(
                "no installed font covers Hangul; install Pretendard or Noto Sans CJK KR"
            )
    if hangul is False:
        # Prefer fonts covering Unicode minus (U+2212) first for Latin-only figures.
        minus_ok = [n for n in stack if _covers(n, "\u2212")]
        minus_missing = [n for n in stack if n not in minus_ok]
        stack = minus_ok + minus_missing
    if not stack:
        stack = ["DejaVu Serif" if font_kind == "serif" else "DejaVu Sans"]

    bg = canvas or m["canvas"]
    scale = float(m.get("screen_scale", 1.0))
    mpl_family = "sans-serif" if font_kind == "sans" else font_kind
    mpl.rcParams.update(
        {
            "font.family": mpl_family,
            f"font.{mpl_family}": stack,
            "font.size": _px_to_pt(w["value"], scale),
            "figure.dpi": w["dpi"],
            "figure.facecolor": bg,
            "axes.facecolor": bg,
            "savefig.facecolor": bg,
            "savefig.edgecolor": bg,
            "text.color": m["ink"],
            "axes.labelcolor": m["mute"],
            "axes.edgecolor": m["rule"],
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.axisbelow": True,
            "axes.grid": False,
            "grid.color": m["rule"],
            "grid.linewidth": 0.7,
            "xtick.color": m["mute"],
            "ytick.color": m["ink"],
            "xtick.labelsize": _px_to_pt(w["note"], scale),
            "ytick.labelsize": _px_to_pt(w["name"], scale),
            "axes.labelsize": _px_to_pt(w["note"], scale),
            "axes.titlesize": _px_to_pt(w["name"], scale),
            "axes.unicode_minus": False,
            "text.parse_math": False,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )
    resolved_colors = dict(colors or {})
    _STATE.update(
        mode=mode,
        mode_cfg=m,
        width=width,
        width_cfg=w,
        colors=resolved_colors,
        extra_colors={},
        palette=None,
        canvas=bg,
        accent=_resolve_color_spec("accent", "mark", m),
    )
    return {"mode": m, "width": w}


def color(subject: str, part: str = "mark") -> str:
    """Return consistent hex color for a named subject (mark, text, or tint)."""
    spec = _STATE["colors"].get(subject)
    if spec:
        return _resolve_color_spec(spec, part)
    return str(_STATE["mode_cfg"]["neutral"])


def color_map() -> dict[str, str]:
    """Return concrete {subject: hex} mapping for the figure record."""
    merged = {subj: _resolve_color_spec(spec, "mark") for subj, spec in _STATE["colors"].items()}
    for subj, hex_c in _STATE.get("extra_colors", {}).items():
        merged.setdefault(subj, hex_c)
    return merged


def figure(
    height_px: float = 240,
    nrows: int = 1,
    ncols: int = 1,
    **kw: Any,
) -> tuple[Figure, Any]:
    """Create a figure at exact destination width in CSS px (96 px/in)."""
    w = _STATE["width_cfg"]
    size = (w["css_px"] / 96.0, height_px / 96.0)
    return plt.subplots(nrows, ncols, figsize=size, layout="constrained", **kw)


def _wrap_for_px(text: str, max_px: float, font_px: float) -> str:
    if "\n" in text or not text.strip():
        return text
    has_cjk = any(ord(ch) >= 0x1100 for ch in text)
    avg_char_px = font_px * (0.95 if has_cjk else 0.58)
    cols = max(14, int(max_px / max(avg_char_px, 1.0)))
    if len(text) <= cols:
        return text
    return textwrap.fill(text, width=cols, break_long_words=False, break_on_hyphens=False)


def frame(fig: Figure, title: str, key: str = "", conditions: str = "") -> None:
    """Place editorial title, 1-line reading key, and condition footer (no-op in paper mode)."""
    m = _STATE["mode_cfg"]
    if m.get("words") == "caption":
        return
    w = _STATE["width_cfg"]
    scale = float(m.get("screen_scale", 1.0))
    fig_w_px = max(float(fig.get_size_inches()[0] * 96.0), 120.0)
    fig_h_px = max(float(fig.get_size_inches()[1] * 96.0), 100.0)
    top_y = 1.0 - (6.0 / fig_h_px)
    title_px = float(w["title"]) * scale
    note_px = float(w["note"]) * scale
    usable_px = fig_w_px * 0.94

    wrapped_title = _wrap_for_px(title, usable_px, title_px)
    title_lines = wrapped_title.count("\n") + 1
    fig.text(
        0.02,
        top_y,
        wrapped_title,
        ha="left",
        va="top",
        fontsize=_px_to_pt(w["title"], scale),
        fontweight="bold",
        color=m["ink"],
    )
    title_block_px = title_lines * title_px * 1.25
    header_px = title_block_px + 10.0
    if key:
        wrapped_key = _wrap_for_px(key, usable_px, note_px)
        key_lines = wrapped_key.count("\n") + 1
        key_y = top_y - ((title_block_px + 4.0) / fig_h_px)
        fig.text(
            0.02,
            key_y,
            wrapped_key,
            ha="left",
            va="top",
            fontsize=_px_to_pt(w["note"], scale),
            color=m["mute"],
        )
        header_px += key_lines * note_px * 1.25 + 8.0
    footer_px = 8.0
    if conditions:
        wrapped_cond = _wrap_for_px(conditions, usable_px, note_px)
        cond_lines = wrapped_cond.count("\n") + 1
        fig.text(
            0.02,
            6.0 / fig_h_px,
            wrapped_cond,
            ha="left",
            va="bottom",
            fontsize=_px_to_pt(w["note"], scale),
            color=m["mute"],
        )
        footer_px += cond_lines * note_px * 1.25 + 8.0
    engine = fig.get_layout_engine()
    if engine is not None and hasattr(engine, "set"):
        engine.set(rect=(0.0, footer_px / fig_h_px, 1.0, max(0.2, 1.0 - (header_px + footer_px) / fig_h_px)))


def unit_positions(
    n: float,
    per_row: int,
    size: float = 1.0,
    gap: float = 0.2,
) -> list[tuple[float, float, float]]:
    """Return (x, y, fraction) for n unit marks; any fractional remainder keeps true width fraction."""
    if n <= 0 or per_row <= 0:
        return []
    full = int(math.floor(n))
    rem = n - full
    step = size + gap
    out: list[tuple[float, float, float]] = []
    for idx in range(full):
        out.append(((idx % per_row) * step, (idx // per_row) * step, 1.0))
    if rem > 1e-6:
        idx = full
        out.append(((idx % per_row) * step, (idx // per_row) * step, rem))
    return out


def facets(
    names: Sequence[str],
    ncols: int = 3,
    panel_px: float = 150,
    **kw: Any,
) -> tuple[Figure, list[Axes]]:
    """Create small multiples on shared axes."""
    nrows = math.ceil(len(names) / ncols)
    defaults: dict[str, Any] = {"sharex": True, "sharey": True, "squeeze": False}
    opts = defaults | kw
    fig, grid = figure(panel_px * nrows, nrows, ncols, **opts)
    axes: list[Axes] = list(grid.flat)
    m = _STATE["mode_cfg"]
    for idx, (ax, name) in enumerate(zip(axes, names)):
        ax.set_title(name, loc="left", color=m["ink"])
        if opts.get("sharex") and idx < len(names) - ncols:
            ax.spines["bottom"].set_visible(False)
    for ax in axes[len(names) :]:
        ax.set_visible(False)
    return fig, axes[: len(names)]


def _tone(label: str, accent: str | None) -> tuple[str, str]:
    if label in _STATE["colors"]:
        return (color(label, "mark"), "bold" if label == accent else "normal")
    if accent is not None and label == accent:
        _STATE["extra_colors"][label] = _STATE["accent"]
        return (_STATE["accent"], "bold")
    return (_STATE["mode_cfg"]["neutral"], "normal")


def _rows(
    ax: Axes,
    labels: Sequence[str],
    accent: str | None,
    shown: Sequence[str] | None = None,
) -> None:
    ax.set_yticks(range(len(labels)), list(shown or labels))
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.spines["left"].set_visible(False)
    m = _STATE["mode_cfg"]
    for tick, label in zip(ax.get_yticklabels(), labels):
        tick.set(color=m["ink"], fontweight="bold" if label == accent else "normal")


def _threshold(ax: Axes, x: float, label: str) -> None:
    m = _STATE["mode_cfg"]
    ax.axvline(x, color=m["mute"], lw=1.0, ls=(0, (4, 3)), zorder=0)
    if label:
        ax.text(
            x,
            1.02,
            label,
            transform=ax.get_xaxis_transform(),
            ha="center",
            va="bottom",
            color=m["mute"],
        )


def rate_bars(
    ax: Axes,
    rows: Sequence[tuple[str, int | float, int]],
    accent: str | None = None,
    counts: bool = False,
    digits: int = 0,
    max_pct: float = 100.0,
) -> None:
    """Horizontal percentage bars from zero. rows: (label, successes, total)."""
    m = _STATE["mode_cfg"]
    labels = [r[0] for r in rows]
    totals = [r[2] for r in rows]
    for y, (label, k, n) in enumerate(rows):
        if n == 0:
            ax.text(0, y, " n=0", va="center", color=m["mute"])
            continue
        pct = 100.0 * k / n
        c, weight = _tone(label, accent)
        if pct > 0:
            ax.barh(y, pct, height=0.52, color=c)
        suffix = f" ({k}/{n})" if counts else ""
        ax.text(pct, y, f" {pct:.{digits}f}%{suffix}", va="center", color=m["ink"], fontweight=weight)
    same = len(set(totals)) == 1
    shown = None if same else [f"{name}, n={n}" for name, n in zip(labels, totals)]
    _rows(ax, labels, accent, shown)
    ax.set_xlim(0.0, max_pct * (1.28 if counts else 1.16))
    ticks = [0, max_pct / 2, max_pct]
    ax.set_xticks(ticks, [f"{t:g}%" for t in ticks])
    if same:
        ax.set_xlabel(f"n={totals[0]}", loc="left")


def dot_interval(
    ax: Axes,
    rows: Sequence[tuple[str, float, float, float]],
    accent: str | None = None,
    zero: bool = False,
    threshold: float | None = None,
    threshold_label: str = "",
    xlabel: str = "",
    show_values: bool = False,
    value_fmt: str = "{:.0f}%",
) -> None:
    """Point estimates with uncertainty intervals. Use only when a decision rests on the interval."""
    m = _STATE["mode_cfg"]
    for y, (label, mid, low, high) in enumerate(rows):
        c, weight = _tone(label, accent)
        ax.plot([low, high], [y, y], color=c, lw=2.4, solid_capstyle="round")
        ax.plot(mid, y, "o", color=c, ms=7.0, mec=m["canvas"], mew=1.2)
        if show_values:
            ax.text(high, y, "  " + value_fmt.format(mid), va="center", color=m["ink"] if label == accent else m["mute"], fontweight=weight)
    _rows(ax, [r[0] for r in rows], accent)
    if zero:
        reach = 1.15 * max(abs(v) for r in rows for v in r[1:])
        ax.set_xlim(-reach, reach)
        ax.axvline(0, color=m["ink"], lw=0.8, zorder=0)
    if threshold is not None:
        _threshold(ax, threshold, threshold_label)
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.set_xlabel(xlabel, loc="left")


def run_dots(
    ax: Axes,
    rows: Sequence[tuple[str, Sequence[float]]],
    accent: str | None = None,
    threshold: float | None = None,
    threshold_label: str = "",
    xlabel: str = "",
    log: bool = True,
) -> None:
    """Plot every individual run without hiding spread behind means or error bars."""
    m = _STATE["mode_cfg"]
    for y, (label, values) in enumerate(rows):
        c, _ = _tone(label, accent)
        n_vals = len(values)
        step = min(0.12, 0.72 / max(n_vals - 1, 1))
        for i, value in enumerate(values):
            offset = (i - (n_vals - 1) / 2.0) * step
            ax.plot(value, y + offset, "o", color=c, ms=6.5, mec=m["canvas"], mew=0.8)
    _rows(ax, [r[0] for r in rows], accent)
    if log:
        ax.set_xscale("log")
        ax.xaxis.set_major_locator(mpl.ticker.LogLocator(base=10, subs=(1, 2, 5)))
        ax.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter("{x:g}"))
        ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())
    if threshold is not None:
        _threshold(ax, threshold, threshold_label)
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.set_xlabel(xlabel, loc="left")


def dumbbell(
    ax: Axes,
    rows: Sequence[tuple[str, float, float]],
    ends: tuple[str, str],
    accent: str | None = None,
    xlabel: str = "",
) -> None:
    """Before-and-after comparison on matched items. rows: (label, before, after)."""
    m = _STATE["mode_cfg"]
    for y, (label, start, stop) in enumerate(rows):
        c, _ = _tone(label, accent)
        ax.plot([start, stop], [y, y], color=m["neutral_light"], lw=3.0, zorder=1)
        ax.plot(start, y, "o", color=m["neutral"], ms=7.0, zorder=2)
        ax.plot(stop, y, "o", color=c, ms=8.0, zorder=3)
    _rows(ax, [r[0] for r in rows], accent)
    if rows:
        for x_val, name in zip(rows[0][1:], ends):
            ax.annotate(name, (x_val, 0), xytext=(0, 8), textcoords="offset points", ha="center", color=m["mute"])
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.set_xlabel(xlabel, loc="left")


def count_grid(
    ax: Axes,
    values: Sequence[Sequence[float | None]],
    row_names: Sequence[str],
    col_names: Sequence[str],
    vmax: float,
) -> None:
    """Monochrome sequential heatmap with canvas gutters and polarity-independent cell contrast."""
    m = _STATE["mode_cfg"]
    _STATE["palette"] = "sequential"
    data = np.ma.masked_invalid([[math.nan if v is None else float(v) for v in row] for row in values])
    cmap = mpl.colors.LinearSegmentedColormap.from_list("gigio", TOKENS["sequential"])
    ax.pcolormesh(data, cmap=cmap, vmin=0, vmax=vmax, edgecolors=m["canvas"], linewidth=1.8)
    ax.set_ylim(len(values), 0)
    ax.set_xticks([i + 0.5 for i in range(len(col_names))], list(col_names))
    ax.set_yticks([i + 0.5 for i in range(len(row_names))], list(row_names))
    ax.xaxis.tick_top()
    for spine in ax.spines.values():
        spine.set_visible(False)
    for r, row in enumerate(values):
        for c, v in enumerate(row):
            if v is None or data.size <= 40:
                norm_v = 0.0 if vmax == 0 else min(1.0, max(0.0, (v or 0.0) / vmax))
                face = m["canvas"] if v is None else mpl.colors.to_hex(cmap(norm_v))
                # Always pick between dark and light ink independently of canvas polarity.
                ink = max(("#141413", "#FFFFFF"), key=lambda t: contrast(t, face))
                ax.text(c + 0.5, r + 0.5, "–" if v is None else f"{v:g}", ha="center", va="center", color=ink)


def line_series(
    ax: Axes,
    series: Sequence[tuple[str, Sequence[float], Sequence[float]]],
    accent: str | None = None,
    xlabel: str = "",
    ylabel: str = "",
    xlog: bool = False,
    ylog: bool = False,
    threshold_y: float | None = None,
    threshold_label: str = "",
) -> None:
    """Direct end-labeled line chart honoring subject color mapping."""
    m = _STATE["mode_cfg"]
    end_points: list[tuple[float, float, str, str, str]] = []
    for name, xs, ys in series:
        c, weight = _tone(name, accent)
        lw = 2.4 if (name == accent or name in _STATE["colors"]) else 1.5
        zorder = 3 if name == accent else 2
        ax.plot(xs, ys, color=c, lw=lw, marker="o", ms=4.5, zorder=zorder)
        if xs and ys:
            end_points.append((float(xs[-1]), float(ys[-1]), name, c, weight))
    if xlog:
        ax.set_xscale("log")
    if ylog:
        ax.set_yscale("log")
    if threshold_y is not None:
        ax.axhline(threshold_y, color=m["mute"], lw=1.0, ls=(0, (4, 3)), zorder=0)
        if threshold_label:
            ax.text(0.01, threshold_y, f" {threshold_label}", transform=ax.get_yaxis_transform(), va="bottom", ha="left", color=m["mute"])
    ax.grid(axis="y", color=m["rule"], lw=0.8)
    for x_end, y_end, name, c, weight in end_points:
        ax.annotate(f"  {name}", (x_end, y_end), xytext=(4, 0), textcoords="offset points", va="center", color=m["ink"] if weight == "bold" else m["mute"], fontweight=weight)
    ax.set_xlabel(xlabel, loc="left")
    ax.set_ylabel(ylabel)


def paper_grid(
    nrows: int,
    ncols: int,
    height_px: float = 360,
    panel_labels: bool = True,
    **kw: Any,
) -> tuple[Figure, list[Axes]]:
    """Create a multi-panel paper figure with bold uppercase panel labels (A, B, C, ...)."""
    opts = {"squeeze": False} | kw
    fig, grid = figure(height_px=height_px, nrows=nrows, ncols=ncols, **opts)
    axes: list[Axes] = list(grid.flat)
    m = _STATE["mode_cfg"]
    w = _STATE["width_cfg"]
    scale = float(m.get("screen_scale", 1.0))
    if panel_labels:
        for idx, ax in enumerate(axes):
            letter = chr(ord("A") + idx)
            ax.set_title(
                f"{letter}",
                loc="left",
                fontsize=_px_to_pt(w["name"], scale),
                fontweight="bold",
                color=m["ink"],
                pad=8,
            )
    return fig, axes


def delta_bars(
    ax: Axes,
    rows: Sequence[tuple[str, float, float]],
    baseline_label: str = "Baseline",
    gain_label: str = "Added gain",
    accent: str | None = None,
    xlabel: str = "",
    unit: str = "%",
    digits: int = 0,
) -> None:
    """Horizontal stacked baseline + incremental gain bars (rows: (label, baseline, total))."""
    m = _STATE["mode_cfg"]
    labels = [r[0] for r in rows]
    max_val = max((max(b, t) for _, b, t in rows), default=100.0)
    for y, (label, base, total) in enumerate(rows):
        delta = total - base
        c, weight = _tone(label, accent)
        if base > 0:
            ax.barh(y, base, height=0.52, color=m["neutral_light"], edgecolor="none")
        if delta > 0:
            ax.barh(y, delta, left=base, height=0.52, color=c, edgecolor="none")
            tag = f" {total:.{digits}f}{unit} (+{delta:.{digits}f})"
            ax.text(total, y, tag, va="center", color=m["ink"], fontweight=weight)
        elif delta < 0:
            _STATE["extra_colors"][label] = _STATE["accent"]
            ax.barh(y, abs(delta), left=total, height=0.52, color=_STATE["accent"], alpha=0.35, edgecolor=_STATE["accent"], lw=1.0)
            tag = f" {total:.{digits}f}{unit} ({delta:.{digits}f})"
            ax.text(base, y, tag, va="center", color=_resolve_color_spec("accent", "text", m), fontweight="bold")
        else:
            ax.text(total, y, f" {total:.{digits}f}{unit}", va="center", color=m["ink"], fontweight=weight)
    _rows(ax, labels, accent)
    ax.set_xlim(0.0, max_val * 1.28)
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.set_xlabel(xlabel or f"{baseline_label} (neutral) + {gain_label} (colored)", loc="left")


def quantile_dotplot(
    ax: Axes,
    rows: Sequence[tuple[str, Sequence[float]]],
    n_dots: int = 20,
    accent: str | None = None,
    threshold: float | None = None,
    threshold_label: str = "",
    xlabel: str = "",
) -> None:
    """Frequency-framed quantile dotplot (Kay et al., CHI 2016): each dot is 1/n_dots probability mass.

    Classifies original quantiles against threshold BEFORE binning (never moving a point across the
    decision line) and scales vertical stack spacing to row height so all n_dots remain visible.
    """
    m = _STATE["mode_cfg"]
    all_vals = [float(v) for _, vals in rows for v in vals]
    if not all_vals:
        return
    vmin, vmax = min(all_vals), max(all_vals)
    span = max(vmax - vmin, 1e-6)
    bin_w = span / 18.0
    probs = (np.arange(n_dots) + 0.5) / float(n_dots)
    any_breach = False

    for y, (label, vals) in enumerate(rows):
        arr = np.asarray(list(vals), dtype=float)
        if arr.size == 0:
            continue
        qs = np.quantile(arr, probs)
        c, _ = _tone(label, accent)
        # Partition bins strictly by threshold side so no bin crosses the decision boundary.
        buckets: dict[tuple[bool, int], list[float]] = {}
        for q_raw in qs:
            q = float(q_raw)
            breach = threshold is not None and q >= threshold
            if breach:
                any_breach = True
            if threshold is not None:
                offset = q - threshold
                b = int(math.floor(offset / bin_w)) if breach else int(math.floor(offset / bin_w))
            else:
                b = int(round((q - vmin) / bin_w))
            buckets.setdefault((breach, b), []).append(q)
        max_stack = max((len(v) for v in buckets.values()), default=1)
        y_step = min(0.13, 0.70 / max(max_stack - 1, 1))
        ms = 5.5 if max_stack <= 6 else max(3.4, 5.5 * (6.0 / max_stack) ** 0.5)
        y_bottom = y + 0.35
        for (breach, b), bvals in sorted(buckets.items()):
            if threshold is not None:
                # Place bin center strictly on its true side of the threshold.
                x_pos = threshold + (b + 0.5) * bin_w
                if breach and x_pos < threshold:
                    x_pos = threshold + 0.25 * bin_w
                elif not breach and x_pos >= threshold:
                    x_pos = threshold - 0.25 * bin_w
            else:
                x_pos = vmin + b * bin_w
            dot_c = _STATE["accent"] if breach else c
            for stack_idx in range(len(bvals)):
                y_pos = y_bottom - stack_idx * y_step
                ax.plot(x_pos, y_pos, "o", color=dot_c, ms=ms, mec=m["canvas"], mew=0.5)
    if any_breach and threshold_label:
        _STATE["extra_colors"].setdefault(threshold_label, _STATE["accent"])
    _rows(ax, [r[0] for r in rows], accent)
    x_lo = min(vmin, threshold if threshold is not None else vmin)
    x_hi = max(vmax, threshold if threshold is not None else vmax)
    x_span = max(x_hi - x_lo, 1e-6)
    ax.set_xlim(x_lo - x_span * 0.08, x_hi + x_span * 0.12)
    if threshold is not None:
        _threshold(ax, threshold, threshold_label)
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.set_xlabel(xlabel or f"Each dot = 1/{n_dots} ({100.0 / n_dots:.0f}%) quantile", loc="left")


def check(
    fig: Figure,
    stem: str | Path,
    record: dict[str, Any],
    *,
    pdf: bool = False,
) -> tuple[Path, list[dict[str, str]]]:
    """Audit any Matplotlib figure, always writing PNG, SVG, optional vector PDF, and .figure.json."""
    out_stem = Path(stem)
    out_stem.parent.mkdir(parents=True, exist_ok=True)
    mode = str(record.get("mode") or _STATE["mode"])
    width = str(record.get("width") or _STATE["width"])

    full_record = dict(record)
    full_record.setdefault("mode", mode)
    full_record.setdefault("width", width)
    merged_colors = color_map()
    if isinstance(full_record.get("colors"), dict):
        merged_colors.update(full_record["colors"])
    full_record["colors"] = merged_colors
    if _STATE.get("palette") and not full_record.get("palette"):
        full_record["palette"] = _STATE["palette"]
    full_record.setdefault("tokens", TOKENS["version"])
    full_record.setdefault("note_answers", {})
    full_record.setdefault("look", None)
    full_record["audited"] = True

    findings = audit_figure.live(fig, mode=mode, width=width, record=full_record)
    full_record["findings"] = findings

    fig.savefig(f"{out_stem}.png")
    fig.savefig(f"{out_stem}.svg")
    if pdf:
        fig.savefig(f"{out_stem}.pdf")
    record_path = Path(f"{out_stem}.figure.json")
    record_path.write_text(json.dumps(full_record, ensure_ascii=False, indent=2), encoding="utf-8")
    plt.close(fig)
    return record_path, findings
