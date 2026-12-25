#!/usr/bin/env python3
"""Audit plotting scripts, live Matplotlib figures, and delivered figure records.

Usage:
    python3 audit_figure.py static make_figs.py [more.py ...]
    python3 audit_figure.py deliver out/*.figure.json

Exit codes:
    0: no errors (notes may still appear in static/live; deliver requires all notes answered)
    1: at least one error found
    2: unreadable input or invalid invocation
"""

from __future__ import annotations

import ast
import json
import math
import sys
import warnings
from itertools import combinations
from pathlib import Path
from typing import Any

from colormath import apca_contrast, contrast, oklch

ROOT: Path = Path(__file__).resolve().parents[1]
TOKENS: dict[str, Any] = json.loads(
    (ROOT / "assets/tokens.json").read_text(encoding="utf-8")
)

BANNED_CALLS: dict[str, tuple[str, str, str]] = {
    "twinx": ("error", "dual_axis", "dual axis; use aligned panels"),
    "twiny": ("error", "dual_axis", "dual axis; use aligned panels"),
    "pie": ("note", "pie_chart", "pie chart; confirm whether sorted bars or a unit field reads better"),
}
RAINBOW_CMAPS: frozenset[str] = frozenset(
    {"jet", "rainbow", "hsv", "gist_rainbow", "nipy_spectral", "turbo"}
)
MAC_ONLY_FONTS: frozenset[str] = frozenset(
    {"Apple SD Gothic Neo", "AppleGothic", "AppleMyungjo"}
)
LOOK_FIELDS: tuple[str, ...] = (
    "claim_read",
    "mark_means",
    "first_mark",
    "removable",
)
NON_INDEPENDENT_HINTS: tuple[str, ...] = (
    "repeat",
    "shared",
    "cluster",
    "run",
    "same item",
    "same app",
    "same task",
)


def _finding(level: str, where: str, what: str, code: str = "") -> dict[str, str]:
    item = {"level": level, "where": str(where), "what": what}
    if code:
        item["code"] = code
    return item


def resolve_mode(mode: str = "editorial") -> dict[str, Any]:
    """Return concrete mode tokens, resolving inheritance (e.g., explorer -> editorial)."""
    modes = TOKENS["mode"]
    if mode not in modes:
        raise ValueError(f"unknown mode {mode!r}; expected one of {tuple(modes)}")
    cfg = dict(modes[mode])
    if "inherits" in cfg:
        base = dict(modes[cfg["inherits"]])
        base.update({k: v for k, v in cfg.items() if k != "inherits"})
        cfg = base
    return cfg


def resolve_width(width: str = "notion") -> dict[str, Any]:
    """Return destination width & typography tokens."""
    widths = TOKENS["width"]
    if width not in widths:
        raise ValueError(f"unknown width {width!r}; expected one of {tuple(widths)}")
    return dict(widths[width])


def hue_distance(h1: float, h2: float) -> float:
    return min(abs(h1 - h2), 360.0 - abs(h1 - h2))


def is_chromatic(hex_color: str) -> bool:
    hex_part = hex_color.lstrip("#")
    if len(hex_part) != 6:
        return False
    _, chroma, _ = oklch(hex_color)
    return chroma >= 0.05


def hue_count(colors: set[str] | list[str]) -> int:
    """Count distinct chromatic hue buckets (OKLCH chroma >= 0.05, separation > 25 deg)."""
    hues: list[float] = []
    for color in sorted(colors):
        hex_part = color.lstrip("#")
        if len(hex_part) != 6:
            continue
        _, chroma, hue = oklch(color)
        if chroma >= 0.05 and all(hue_distance(hue, existing) > 25.0 for existing in hues):
            hues.append(hue)
    return len(hues)


def _color_matches_palette(hex_color: str, allowed_hexes: list[str]) -> bool:
    """Return True if hex_color matches or is a same-hue tint (<= 25 deg) of an allowed hex."""
    target = hex_color.upper()
    if any(target == a.upper() for a in allowed_hexes):
        return True
    _, c1, h1 = oklch(hex_color)
    if c1 < 0.05:
        return True
    for a in allowed_hexes:
        if len(a.lstrip("#")) != 6:
            continue
        _, c2, h2 = oklch(a)
        if c2 >= 0.04 and hue_distance(h1, h2) <= 25.0:
            return True
    return False


def _obb_corners(box: Any, angle_deg: float) -> list[tuple[float, float]]:
    """Approximate tight oriented bounding box corners for a Matplotlib text box."""
    x0, y0, x1, y1 = float(box.x0), float(box.y0), float(box.x1), float(box.y1)
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    bw, bh = max(x1 - x0, 1e-6), max(y1 - y0, 1e-6)
    rad = math.radians(angle_deg % 180.0)
    if abs(math.sin(rad)) < 0.15 or abs(math.cos(rad)) < 0.15:
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    # Estimate tight rotated rectangle dimensions inside axis-aligned bbox.
    s, c = abs(math.sin(rad)), abs(math.cos(rad))
    denom = c * c - s * s
    if abs(denom) > 0.15:
        w = max((bw * c - bh * s) / denom, min(bw, bh) * 0.25)
        h = max((bh * c - bw * s) / denom, min(bw, bh) * 0.25)
    else:
        diag = math.hypot(bw, bh)
        w, h = diag * 0.65, min(bw, bh) * 0.28
    hw, hh = w / 2.0, h / 2.0
    cos_a, sin_a = math.cos(rad), math.sin(rad)
    local = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
    return [(cx + lx * cos_a - ly * sin_a, cy + lx * sin_a + ly * cos_a) for lx, ly in local]


def _polygons_overlap(poly_a: list[tuple[float, float]], poly_b: list[tuple[float, float]], margin: float = 2.0) -> bool:
    """Separating Axis Theorem overlap check between two convex polygons with a small px tolerance."""
    for poly in (poly_a, poly_b):
        for i in range(len(poly)):
            p1, p2 = poly[i], poly[(i + 1) % len(poly)]
            edge_x, edge_y = p2[0] - p1[0], p2[1] - p1[1]
            length = math.hypot(edge_x, edge_y)
            if length < 1e-9:
                continue
            nx, ny = -edge_y / length, edge_x / length
            proj_a = [x * nx + y * ny for x, y in poly_a]
            proj_b = [x * nx + y * ny for x, y in poly_b]
            overlap = min(max(proj_a), max(proj_b)) - max(min(proj_a), min(proj_b))
            if overlap <= margin:
                return False
    return True


def static(path: str | Path) -> list[dict[str, str]]:
    """Run AST static checks on a Python plotting script (blocks reader-facing defects only)."""
    source_path = Path(path)
    nodes = list(ast.walk(ast.parse(source_path.read_text(encoding="utf-8"))))
    out: list[dict[str, str]] = []

    for node in nodes:
        at = f"{source_path}:{getattr(node, 'lineno', 0)}"
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if node.value in MAC_ONLY_FONTS:
                out.append(_finding("note", at, f"macOS-only font: {node.value}", "mac_font"))
        if isinstance(node, ast.Dict):
            for k_node, v_node in zip(node.keys, node.values):
                if (
                    isinstance(k_node, ast.Constant)
                    and k_node.value == "projection"
                    and isinstance(v_node, ast.Constant)
                    and v_node.value == "3d"
                ):
                    out.append(_finding("error", at, "projection=3d", "banned_projection"))
        if not isinstance(node, ast.Call):
            continue
        name = getattr(node.func, "attr", getattr(node.func, "id", ""))
        if name in BANNED_CALLS:
            level, code, msg = BANNED_CALLS[name]
            out.append(_finding(level, at, msg, code))
        for kw in node.keywords:
            value = kw.value.value if isinstance(kw.value, ast.Constant) else "<expr>"
            if kw.arg == "hatch" and value:
                out.append(
                    _finding(
                        "note",
                        at,
                        "hatch pattern used; keep <= 5% of marks with a direct text key or replace with color/label",
                        "hatch_usage",
                    )
                )
            if (kw.arg == "cmap" and value in RAINBOW_CMAPS) or (
                kw.arg == "projection" and value == "3d"
            ):
                out.append(_finding("error", at, f"{kw.arg}={value}", f"banned_{kw.arg}"))
    return out


REQUIRED_RECORD_FIELDS: tuple[str, ...] = (
    "claim",
    "mark_means",
    "source",
    "mode",
    "width",
)


def validate_record_semantics(
    record: dict[str, Any],
    where: str = "record",
    visible_texts: list[str] | None = None,
    chromatic_marks: set[str] | None = None,
    observed_units: float | None = None,
) -> list[dict[str, str]]:
    """Validate figure record metadata: interval rules, color naming, and unit reconciliation."""
    out: list[dict[str, str]] = []

    # 1. Interval validity gate (catches ritualistic or invalid Wilson CIs, even if independent=True contradicts unit).
    interval = record.get("interval")
    if interval is not None:
        if not isinstance(interval, dict):
            out.append(_finding("error", where, "interval must be an object with method, sampling_unit, decision", "interval_schema"))
        else:
            for req in ("method", "sampling_unit", "decision"):
                if not str(interval.get(req) or "").strip():
                    out.append(_finding("error", where, f"interval.{req} is empty", f"interval_missing_{req}"))
            method_s = str(interval.get("method") or "").lower()
            unit_s = str(interval.get("sampling_unit") or "").lower()
            independent = interval.get("independent")
            if "wilson" in method_s:
                non_indep = independent is False or any(h in unit_s for h in NON_INDEPENDENT_HINTS)
                if non_indep:
                    out.append(
                        _finding(
                            "error",
                            where,
                            f"Wilson interval used on non-independent sampling unit ({interval.get('sampling_unit')!r})",
                            "invalid_wilson",
                        )
                    )

    # 2. Color naming check (every chromatic mark named in record["colors"] or declared palette).
    color_map = record.get("colors")
    palette_name = str(record.get("palette") or "").lower()
    palette_hexes: list[str] = list(TOKENS.get(palette_name, [])) if palette_name in ("sequential", "diverging") else []
    if chromatic_marks:
        if (not isinstance(color_map, dict) or not color_map) and not palette_hexes:
            out.append(
                _finding(
                    "error",
                    where,
                    f"chromatic marks present ({', '.join(sorted(chromatic_marks))}) but record.colors is empty",
                    "unnamed_color",
                )
            )
        else:
            allowed = [str(v) for v in (color_map or {}).values() if isinstance(v, str)] + palette_hexes
            for hex_c in sorted(chromatic_marks):
                if not _color_matches_palette(hex_c, allowed):
                    out.append(
                        _finding(
                            "error",
                            where,
                            f"chromatic color {hex_c} is not named in record.colors",
                            "unnamed_color",
                        )
                    )
            if visible_texts is not None and isinstance(color_map, dict):
                joined = " ".join(visible_texts).lower()
                for subj in color_map:
                    if str(subj).strip() and str(subj).strip().lower() not in joined:
                        out.append(
                            _finding(
                                "error",
                                where,
                                f"color subject {subj!r} from record.colors does not appear in figure text",
                                "missing_color_label",
                            )
                        )

    # 3. Exact unit count reconciliation (preserving fractional values).
    units = record.get("units")
    if isinstance(units, dict) and units and observed_units is not None:
        expected = sum(float(v) for v in units.values() if isinstance(v, (int, float)))
        if abs(expected - float(observed_units)) > 1e-3:
            out.append(
                _finding(
                    "error",
                    where,
                    f"unit count mismatch: record.units expects {expected:g} marks, figure drew {float(observed_units):g}",
                    "unit_count_mismatch",
                )
            )
    return out


def live(
    fig: Any,
    mode: str = "editorial",
    width: str = "notion",
    record: dict[str, Any] | None = None,
) -> list[dict[str, str]]:
    """Inspect a live Matplotlib Figure before export for reader-facing defects."""
    from matplotlib.colors import to_hex, to_rgba
    from matplotlib.container import BarContainer
    from matplotlib.patches import FancyBboxPatch, Rectangle
    from matplotlib.text import Text

    mode_cfg = resolve_mode(mode)
    width_cfg = resolve_width(width)
    out: list[dict[str, str]] = []
    chromatic_marks: set[str] = set()
    high_chroma_area = 0.0
    outside_ticks: set[Any] = set()

    def add(level: str, what: str, code: str = "") -> None:
        out.append(_finding(level, "figure", what, code))

    def to_hex_visible(raw: Any, bg_hex: str | None = None) -> str | None:
        if raw is None or (isinstance(raw, str) and raw.lower() == "none"):
            return None
        try:
            rgba = to_rgba(raw)
        except (ValueError, TypeError):
            return None
        a = float(rgba[3])
        if a <= 0.01:
            return None
        if a < 0.995 and bg_hex:
            br, bg_c, bb, _ = to_rgba(bg_hex)
            comp = (
                a * rgba[0] + (1.0 - a) * br,
                a * rgba[1] + (1.0 - a) * bg_c,
                a * rgba[2] + (1.0 - a) * bb,
                1.0,
            )
            return to_hex(comp, keep_alpha=False).upper()
        return to_hex(rgba, keep_alpha=False).upper()

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.canvas.draw()
    for message in sorted(
        {str(w.message) for w in caught if "missing from" in str(w.message)}
    ):
        add("error", message, "missing_glyph")

    renderer = fig.canvas.get_renderer()
    fig_area = max(float(fig.bbox.width * fig.bbox.height), 1.0)
    canvas_hex = to_hex_visible(fig.get_facecolor()) or mode_cfg["canvas"].upper()

    axes = [ax for ax in fig.axes if ax.get_visible()]
    total_patches = 0
    hatched_patches = 0
    observed_units = 0.0
    has_unit_marks = False
    box_patches: list[tuple[Any, str | None]] = []
    mesh_cells: list[tuple[tuple[float, float, float, float], str]] = []

    for ax in axes:
        for axis in (ax.xaxis, ax.yaxis):
            low, high = sorted(axis.get_view_interval())
            for tick in (*axis.get_major_ticks(), *axis.get_minor_ticks()):
                if not (ax.axison and low - 1e-9 <= tick.get_loc() <= high + 1e-9):
                    outside_ticks |= {tick.label1, tick.label2}
        for patch in ax.patches:
            if not patch.get_visible():
                continue
            total_patches += 1
            if patch.get_gid() == "unit-mark":
                has_unit_marks = True
                observed_units += 1.0
            if patch.get_hatch():
                hatched_patches += 1
            fc_raw = to_hex_visible(patch.get_facecolor())
            fc_comp = to_hex_visible(patch.get_facecolor(), bg_hex=canvas_hex)
            if fc_raw and fc_raw != canvas_hex and is_chromatic(fc_raw):
                chromatic_marks.add(fc_raw)
                _, chroma, _ = oklch(fc_comp or fc_raw)
                if chroma > 0.17:
                    try:
                        pb = patch.get_window_extent(renderer=renderer)
                        high_chroma_area += max(0.0, float(pb.width * pb.height))
                    except Exception:
                        pass
            if isinstance(patch, (Rectangle, FancyBboxPatch)):
                try:
                    pb = patch.get_window_extent(renderer=renderer)
                    if pb.width > 20 and pb.height > 20:
                        box_patches.append((pb, fc_comp))
                except Exception:
                    pass
        for line in ax.lines:
            if not line.get_visible():
                continue
            ls = str(line.get_linestyle() or "")
            if ls not in ("None", "none", "", " "):
                lc = to_hex_visible(line.get_color())
                if lc and lc != canvas_hex and is_chromatic(lc):
                    chromatic_marks.add(lc)
            marker = str(line.get_marker() or "")
            if marker not in ("None", "none", "", " "):
                for raw_mc in (line.get_markerfacecolor(), line.get_markeredgecolor()):
                    mc = to_hex_visible(raw_mc)
                    if mc and mc != canvas_hex and is_chromatic(mc):
                        chromatic_marks.add(mc)
        for col in ax.collections:
            if not col.get_visible():
                continue
            fcs = col.get_facecolors()
            for raw_fc in fcs:
                fc = to_hex_visible(raw_fc)
                if fc and fc != canvas_hex and is_chromatic(fc):
                    chromatic_marks.add(fc)
            # Extract QuadMesh (pcolormesh) cell boxes for accurate heatmap text contrast.
            if col.__class__.__name__ == "QuadMesh" and hasattr(col, "get_coordinates"):
                try:
                    coords = col.get_coordinates()
                    nrows_m, ncols_m = coords.shape[0] - 1, coords.shape[1] - 1
                    for r_i in range(nrows_m):
                        for c_i in range(ncols_m):
                            idx_f = r_i * ncols_m + c_i
                            if idx_f >= len(fcs):
                                continue
                            cell_hex = to_hex_visible(fcs[idx_f], bg_hex=canvas_hex)
                            if not cell_hex:
                                continue
                            p0 = ax.transData.transform(coords[r_i, c_i])
                            p1 = ax.transData.transform(coords[r_i + 1, c_i + 1])
                            mesh_cells.append(
                                ((min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1])), cell_hex)
                            )
                except Exception:
                    pass
        bars = [c for c in ax.containers if isinstance(c, BarContainer)]
        for bar in bars:
            low, high = sorted(
                ax.get_xlim() if bar.orientation == "horizontal" else ax.get_ylim()
            )
            if not (low <= 0 <= high):
                add("error", "bar axis leaves out zero", "bar_no_zero")
            if bar.errorbar is not None:
                add("error", "error bar on a bar; show individual runs or point-and-range", "error_bar_on_bar")

    if hatched_patches > 0:
        frac = hatched_patches / max(total_patches, 1)
        if frac > 0.05:
            add("error", f"hatch on {hatched_patches}/{total_patches} marks (>5%); use color or direct text", "dense_hatch")
        else:
            add("note", f"sparse hatch on {hatched_patches}/{total_patches} marks (<=5%); ensure text names its meaning", "sparse_hatch")

    if high_chroma_area / fig_area >= 0.02:
        add("note", "high-chroma fill (OKLCH C > 0.17) covers >= 2% of canvas; consider lowering chroma", "high_chroma")

    spots = [tuple(round(v, 3) for v in ax.get_position().bounds) for ax in axes]
    if len(set(spots)) < len(spots):
        add("error", "two axes in one panel; use aligned panels", "dual_axis")
    if len(axes) > 12:
        add("note", f"{len(axes)} panels in one figure; consider splitting", "many_panels")

    # Scale factor from figure inches to destination CSS px (catches oversized canvas shrunk to destination).
    fig_w_in, _ = fig.get_size_inches()
    target_css_px = float(width_cfg["css_px"])
    css_scale = target_css_px / max(fig_w_in * 96.0, 1.0)
    floor_px = float(width_cfg["floor"])

    boxes: list[tuple[str, float, Any, list[tuple[float, float]], str | None, bool]] = []
    for t in fig.findobj(Text):
        if t in outside_ticks or not t.get_visible():
            continue
        text_str = t.get_text().strip()
        if not text_str:
            continue
        size_pt = float(t.get_fontsize())
        displayed_px = size_pt * (96.0 / 72.0) * css_scale
        bbox = t.get_window_extent(renderer=renderer)
        rot = float(t.get_rotation() or 0.0)
        poly = _obb_corners(bbox, rot)
        tc = to_hex_visible(t.get_color())
        weight = str(t.get_fontweight()).lower()
        is_bold = weight in ("bold", "semibold", "demibold", "heavy", "black") or (
            weight.isdigit() and int(weight) >= 600
        )
        boxes.append((text_str, displayed_px, bbox, poly, tc, is_bold))

        if displayed_px < floor_px - 0.3:
            add(
                "error",
                f"text {displayed_px:.1f} px at {int(target_css_px)} px width is below {floor_px} px floor: {text_str!r}",
                "small_text",
            )
        if (
            bbox.x0 < -2.0
            or bbox.y0 < -2.0
            or bbox.x1 > fig.bbox.width + 2.0
            or bbox.y1 > fig.bbox.height + 2.0
        ):
            add("error", f"clipped text: {text_str!r}", "clipped_text")

        # Contrast check against enclosing QuadMesh cell or filled patch (if any) else canvas.
        if tc:
            bg = canvas_hex
            cx, cy = (bbox.x0 + bbox.x1) / 2.0, (bbox.y0 + bbox.y1) / 2.0
            enclosing_mesh = [
                ((x1 - x0) * (y1 - y0), chx)
                for (x0, y0, x1, y1), chx in mesh_cells
                if x0 <= cx <= x1 and y0 <= cy <= y1
            ]
            enclosing = [
                (pb.width * pb.height, pfc)
                for pb, pfc in box_patches
                if pfc and pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1
            ]
            candidates_bg = enclosing_mesh + enclosing
            if candidates_bg:
                bg = min(candidates_bg, key=lambda item: item[0])[1] or canvas_hex
            ratio = contrast(tc, bg)
            min_ratio = 3.0 if (displayed_px >= 24.0 or (displayed_px >= 18.7 and is_bold)) else 4.5
            lc = abs(apca_contrast(tc, bg))
            if ratio < min_ratio - 0.05:
                add(
                    "error",
                    f"low text contrast {ratio:.2f}:1 (< {min_ratio}:1, APCA |Lc|={lc:.0f}) for {text_str!r} ({tc} on {bg})",
                    "low_contrast",
                )
            elif lc < 30.0:
                add(
                    "error",
                    f"low APCA perceptual contrast |Lc|={lc:.0f} (< 30) for {text_str!r} ({tc} on {bg})",
                    "low_apca_contrast",
                )
            elif lc < 45.0 and displayed_px < 20.0:
                add(
                    "note",
                    f"borderline APCA contrast |Lc|={lc:.0f} (< 45 for body/label text) for {text_str!r} ({tc} on {bg})",
                    "low_apca_contrast",
                )

    for (a, _, _, poly_a, _, _), (b, _, _, poly_b, _, _) in combinations(boxes, 2):
        if _polygons_overlap(poly_a, poly_b, margin=2.0):
            add("error", f"labels overlap: {a!r} and {b!r}", "label_overlap")

    # Text-card-wall detector (prose stuffed into boxes).
    card_areas: list[float] = []
    for pb, _ in box_patches:
        inside = [
            txt
            for txt, _, tb, _, _, _ in boxes
            if tb.x0 >= pb.x0 - 4 and tb.x1 <= pb.x1 + 4 and tb.y0 >= pb.y0 - 4 and tb.y1 <= pb.y1 + 4
        ]
        combined = "\n".join(inside)
        line_count = len([ln for ln in combined.splitlines() if ln.strip()])
        if line_count >= 2 and len(combined) >= 30:
            card_areas.append(float(pb.width * pb.height))
    if len(card_areas) >= 3:
        frac = min(1.0, sum(card_areas) / fig_area)
        if frac >= 0.50:
            level = "note" if mode == "explorer" else "error"
            add(level, f"text-card wall: {len(card_areas)} prose boxes cover {frac * 100:.0f}% of canvas", "text_card_wall")
        elif frac >= 0.25:
            add("note", f"text boxes cover {frac * 100:.0f}% of canvas ({len(card_areas)} boxes); verify prose belongs on page", "text_card_area")

    density_limit = 25 if mode == "paper" else 45
    if len(boxes) > density_limit:
        add(
            "note",
            f"high label density ({len(boxes)} text elements > {density_limit} for {mode}); split figure or move lookup numbers to a table",
            "label_density",
        )

    if record is not None:
        out.extend(
            validate_record_semantics(
                record,
                where="figure",
                visible_texts=[b[0] for b in boxes],
                chromatic_marks=chromatic_marks,
                observed_units=observed_units if has_unit_marks else None,
            )
        )
    return out


def deliver(paths: str | Path | list[str | Path]) -> list[dict[str, str]]:
    """Verify one or more .figure.json records: complete schema, 0 errors across all renders, notes answered, look filled, cross-figure color consistency."""
    path_list = [Path(paths)] if isinstance(paths, (str, Path)) else [Path(p) for p in paths]
    out: list[dict[str, str]] = []
    subject_hues: dict[str, list[tuple[str, str, float]]] = {}

    for record_path in path_list:
        raw = json.loads(record_path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError(f"{record_path}: expected JSON object, got {type(raw).__name__}")
        record: dict[str, Any] = raw

        for req_field in REQUIRED_RECORD_FIELDS:
            if not str(record.get(req_field) or "").strip():
                out.append(
                    _finding("error", str(record_path), f"required field {req_field!r} is missing or empty", f"missing_{req_field}")
                )

        look = record.get("look") if isinstance(record.get("look"), dict) else {}
        note_answers = record.get("note_answers") if isinstance(record.get("note_answers"), dict) else {}

        # Aggregate findings across both top-level findings and any multi-state/width render slots.
        all_findings: list[dict[str, Any]] = []
        seen_keys: set[tuple[str, str, str, str]] = set()
        raw_lists: list[list[Any]] = []
        if isinstance(record.get("findings"), list):
            raw_lists.append(record["findings"])
        renders = record.get("renders")
        if isinstance(renders, dict):
            for slot_data in renders.values():
                if isinstance(slot_data, dict) and isinstance(slot_data.get("findings"), list):
                    raw_lists.append(slot_data["findings"])
        for flist in raw_lists:
            for f in flist:
                if not isinstance(f, dict):
                    continue
                key = (str(f.get("level") or ""), str(f.get("code") or ""), str(f.get("where") or ""), str(f.get("what") or ""))
                if key not in seen_keys:
                    seen_keys.add(key)
                    all_findings.append(f)

        for f in all_findings:
            lvl = f.get("level")
            if lvl == "error":
                out.append(f)
            elif lvl == "note":
                code = str(f.get("code") or "")
                what = str(f.get("what") or "")
                answered = (code and str(note_answers.get(code) or "").strip()) or (
                    what and str(note_answers.get(what) or "").strip()
                )
                if not answered:
                    out.append(
                        _finding(
                            "error",
                            str(record_path),
                            f"unanswered note ({code or 'note'}): {what}",
                            "unanswered_note",
                        )
                    )

        for field in LOOK_FIELDS:
            if not str(look.get(field) or "").strip():
                out.append(_finding("error", str(record_path), f"look.{field} is empty", "empty_look"))

        # Re-check interval schema & Wilson rule on deliver (covers HTML/SVG records too).
        for sem in validate_record_semantics({"interval": record.get("interval")}, where=str(record_path)):
            if sem["level"] == "error":
                out.append(sem)

        # Collect subject hues for pairwise cross-figure consistency check.
        colors = record.get("colors") or {}
        if isinstance(colors, dict):
            for subj, hex_c in colors.items():
                if not isinstance(hex_c, str) or len(hex_c.lstrip("#")) != 6:
                    continue
                _, chroma, hue = oklch(hex_c)
                if chroma >= 0.05:
                    subject_hues.setdefault(str(subj).strip().lower(), []).append(
                        (record_path.name, hex_c.upper(), hue)
                    )

    for subj, entries in sorted(subject_hues.items()):
        for (f_a, hex_a, hue_a), (f_b, hex_b, hue_b) in combinations(entries, 2):
            if hue_distance(hue_a, hue_b) > 25.0:
                out.append(
                    _finding(
                        "error",
                        f"{f_a} vs {f_b}",
                        f"inconsistent color for {subj!r}: {hex_a} vs {hex_b}",
                        "cross_figure_color",
                    )
                )
    return out


def main(argv: list[str]) -> int:
    """CLI entry point for static and deliver audit modes."""
    if len(argv) < 2 or argv[0] not in ("static", "deliver"):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if argv[0] == "static":
            findings = [f for path in argv[1:] for f in static(path)]
        else:
            findings = deliver(argv[1:])
    except (OSError, SyntaxError, KeyError, ValueError, json.JSONDecodeError) as error:
        print(error, file=sys.stderr)
        return 2
    for finding in findings:
        code = f" [{finding['code']}]" if finding.get("code") else ""
        print(f"{finding['level']}{code}: {finding['where']}: {finding['what']}")
    return int(any(f["level"] == "error" for f in findings))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
