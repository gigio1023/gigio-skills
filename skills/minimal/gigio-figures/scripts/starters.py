#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""Golden runnable bespoke idiom starters for gigio-figures v3.1.

Generates five synthetic, zero-error reference figures demonstrating:
  1. segmented_strip        (editorial mode, unit cost = segment width)
  2. unit_field             (editorial mode, one square = one ticket with fractional check)
  3. grouped_repeat_matrix  (dark mode, repeated runs on matched items)
  4. lane_timeline          (editorial mode, concurrent run lanes + finding arrival dots)
  5. paper_delta_quantile   (paper mode, 2-panel paper_grid with delta_bars + quantile_dotplot + vector PDF)

Usage:
    uv run --no-project starters.py [out_dir]   # or: python3 starters.py [out_dir]
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from matplotlib.patches import FancyBboxPatch, Rectangle

import viz_theme as vt

COLORS: dict[str, str] = {"System A": "green", "System B": "blue"}


def build_segmented_strip(out_dir: Path) -> tuple[Path, list[dict[str, str]]]:
    """Strip length = exact total spend; segment width = exact cost per verified finding."""
    vt.use(mode="editorial", width="notion", colors=COLORS, hangul=False)
    m = vt._STATE["mode_cfg"]
    fig, ax = vt.figure(height_px=210)
    ax.axis("off")
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.0)

    # Single source of truth: (name, findings, total_spend_usd)
    rows = [("System A", 8, 8.00), ("System B", 12, 2.64)]
    scale = 7.20 / max(r[2] for r in rows)  # exact linear dollar-to-x scale
    x0 = 1.9
    vt.frame(
        fig,
        "System B buys 50% more findings at one-third the spend",
        "One segment is one verified finding; total strip length is exact spend",
        "Synthetic benchmark: 12 matched tasks, identical tool budget",
    )

    for y, (name, n_find, spend) in zip((1.85, 0.78), rows):
        total_w = spend * scale
        seg_w = total_w / n_find
        for idx in range(n_find):
            ax.add_patch(
                Rectangle(
                    (x0 + idx * seg_w, y),
                    seg_w,
                    0.48,
                    facecolor=vt.color(name),
                    edgecolor=m["canvas"],
                    linewidth=1.1,
                    gid="unit-mark",
                )
            )
        ax.text(0.1, y + 0.24, name, va="center", fontweight="bold", color=m["ink"])
        lbl_col = vt.color(name, "text") if name == "System B" else m["mute"]
        lbl_wt = "bold" if name == "System B" else "normal"
        ax.text(x0 + total_w + 0.22, y + 0.24, f"{n_find} findings, ${spend:.2f}", va="center", fontweight=lbl_wt, color=lbl_col)

    return vt.check(
        fig,
        out_dir / "01_segmented_strip",
        {
            "claim": "System B buys 50% more findings at one-third the spend ($2.64 vs $8.00).",
            "mark_means": "One segment is one verified finding; total strip length is exact spend.",
            "source": "synthetic:starters.py",
            "route": "finding",
            "candidates": ["segmented-strip", "cost-vs-yield-scatter", "sorted-bars"],
            "units": {name: n_find for name, n_find, _ in rows},
            "look": {
                "claim_read": "System B delivers 12 findings for $2.64 vs System A's 8 findings for $8.00.",
                "mark_means": "One segment equals one finding; horizontal length is exact spend.",
                "first_mark": "The compact blue strip at one-third the length of the green strip.",
                "removable": "None; labels and keys directly explain the encoding.",
            },
        },
    )


def build_unit_field(out_dir: Path) -> tuple[Path, list[dict[str, str]]]:
    """Waffle/unit field where one square = one triaged ticket."""
    vt.use(
        mode="editorial",
        width="notion",
        colors={"Confirmed": "blue", "Blocked": "accent"},
        hangul=False,
    )
    m = vt._STATE["mode_cfg"]
    fig, ax = vt.figure(height_px=240)
    ax.axis("off")
    ax.set_xlim(-0.4, 21.5)
    ax.set_ylim(-0.6, 5.8)
    vt.frame(
        fig,
        "14 of 50 triaged tickets confirmed; 6 wait on missing logs",
        "One square is one ticket (n = 50 total across one release sprint)",
        "Synthetic triage queue; 30 closed as duplicate or non-reproducible",
    )

    counts = [("Confirmed", 14, vt.color("Confirmed")), ("Blocked", 6, vt.color("Blocked")), ("Closed", 30, m["empty"])]
    cells: list[str] = []
    for _, n_items, col in counts:
        cells.extend([col] * n_items)
    positions = vt.unit_positions(len(cells), per_row=10, size=0.82, gap=0.18)
    for (x, y, frac), col in zip(positions, cells):
        ax.add_patch(Rectangle((x, 4.0 - y), 0.82 * frac, 0.82, facecolor=col, edgecolor="none", gid="unit-mark"))

    # Direct right-hand tally (keeps legend integrated beside the blocks).
    ax.text(11.4, 4.2, "Confirmed: 14", va="center", fontweight="bold", color=vt.color("Confirmed", "text"))
    ax.text(11.4, 3.0, "Blocked: 6 (missing logs)", va="center", fontweight="bold", color=vt.color("Blocked", "text"))
    ax.text(11.4, 1.8, "Closed: 30 (duplicate / no repro)", va="center", color=m["mute"])

    return vt.check(
        fig,
        out_dir / "02_unit_field",
        {
            "claim": "14 of 50 triaged tickets confirmed; 6 wait on missing logs.",
            "mark_means": "One square is one ticket.",
            "source": "synthetic:starters.py",
            "candidates": ["unit-field", "stacked-bar", "sorted-bars"],
            "units": {"Confirmed": 14, "Blocked": 6, "Closed": 30},
            "look": {
                "claim_read": "Just over a quarter of tickets confirmed and six are blocked.",
                "mark_means": "One square equals one ticket out of 50.",
                "first_mark": "The blue and terracotta squares at the top-left of the grid.",
                "removable": "None.",
            },
        },
    )


def build_grouped_repeat_matrix_dark(out_dir: Path) -> tuple[Path, list[dict[str, str]]]:
    """Dark-mode item-by-repeat matrix showing exact hit consistency across 3 runs."""
    vt.use(mode="dark", width="notion", colors=COLORS, hangul=False)
    m = vt._STATE["mode_cfg"]
    fig, ax = vt.figure(height_px=250)
    ax.axis("off")
    ax.set_xlim(-0.2, 11.5)
    ax.set_ylim(-0.3, 4.3)
    vt.frame(
        fig,
        "System B reproduces 5 of 6 shared tasks across all 3 runs",
        "One cell is one run (R1-R3); filled = pass, hollow = miss",
        "Dark mode (polarity=dark); 6 matched items x 3 independent runs",
    )

    items = ["T1", "T2", "T3", "T4", "T5", "T6"]
    a_hits = [[1, 1, 1], [1, 0, 1], [0, 0, 1], [1, 1, 0], [0, 0, 0], [1, 0, 0]]
    b_hits = [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [0, 1, 0]]

    for col_idx, item in enumerate(items):
        cx = 2.4 + col_idx * 1.4
        ax.text(cx + 0.45, 3.6, item, ha="center", va="bottom", color=m["mute"])
        for row_y, (subj, hits) in enumerate(((("System B", b_hits)), ("System A", a_hits))):
            y_base = 0.65 + row_y * 1.45
            if col_idx == 0:
                ax.text(0.1, y_base + 0.42, subj, va="center", fontweight="bold", color=m["ink"])
            for r_idx, hit in enumerate(hits[col_idx]):
                rx = cx + r_idx * 0.34
                fc = vt.color(subj) if hit else m["empty"]
                ax.add_patch(
                    Rectangle((rx, y_base + 0.14), 0.27, 0.56, facecolor=fc, edgecolor=m["rule"], linewidth=0.7)
                )

    return vt.check(
        fig,
        out_dir / "03_grouped_repeat_matrix_dark",
        {
            "claim": "System B reproduces 5 of 6 shared tasks across all 3 runs.",
            "mark_means": "One cell is one task run; filled = pass, muted = miss.",
            "source": "synthetic:starters.py",
            "candidates": ["grouped-repeat-matrix", "rate-bars", "dot-strip"],
            "look": {
                "claim_read": "System B passes 5 of 6 tasks in every repeat while System A flickers.",
                "mark_means": "Each small vertical bar is one run of one task.",
                "first_mark": "The solid light-blue blocks on the lower row.",
                "removable": "None.",
            },
        },
    )


def build_lane_timeline(out_dir: Path) -> tuple[Path, list[dict[str, str]]]:
    """Concurrent run lanes on a shared wall-clock axis with finding arrival dots."""
    vt.use(mode="editorial", width="notion", colors=COLORS, hangul=False)
    m = vt._STATE["mode_cfg"]
    fig, ax = vt.figure(height_px=230)
    vt.frame(
        fig,
        "System B finds all 4 issues by 12m; System A stalls after 20m",
        "Bar = active run window; dot = verified finding arrival",
        "Shared 30-minute timeout; synthetic trace timestamps",
    )

    lanes = [
        ("System A", 0.0, 28.0, [7.5, 19.2]),
        ("System B", 0.0, 14.5, [2.8, 5.4, 8.1, 11.2]),
    ]
    for y, (name, start, end, hits) in enumerate(lanes):
        c = vt.color(name)
        tint = vt.color(name, "tint")
        ax.add_patch(FancyBboxPatch((start, y - 0.18), end - start, 0.36, boxstyle="round,pad=0.02,rounding_size=0.08", facecolor=tint, edgecolor="none"))
        for t in hits:
            ax.plot(t, y, "o", color=c, ms=8.0, mec=m["canvas"], mew=1.2, zorder=3)
        ax.text(end + 0.6, y, f"{len(hits)} hits ({end:.0f}m)", va="center", color=m["ink"] if name == "System B" else m["mute"])

    ax.set_yticks([0, 1], ["System A", "System B"])
    ax.set_ylim(1.6, -0.6)
    ax.set_xlim(0, 36)
    ax.set_xticks([0, 10, 20, 30], ["0m", "10m", "20m", "30m"])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=m["rule"], lw=0.8)
    ax.axvline(30, color=m["mute"], lw=1.0, ls=(0, (4, 3)))

    return vt.check(
        fig,
        out_dir / "04_lane_timeline",
        {
            "claim": "System B finds all 4 issues before minute 12 while System A stalls after minute 20.",
            "mark_means": "One bar is one run lane; one dot is one verified finding arrival.",
            "source": "synthetic:starters.py",
            "candidates": ["lane-timeline", "cumulative-step-curve", "sorted-bars"],
            "look": {
                "claim_read": "System B finishes early with four hits; System A runs near timeout with two.",
                "mark_means": "Horizontal tinted lane = active duration; dark dot = arrival time.",
                "first_mark": "The tight cluster of four blue dots before 12 minutes.",
                "removable": "None.",
            },
        },
    )


def build_paper_delta_and_quantile(out_dir: Path) -> tuple[Path, list[dict[str, str]]]:
    """Two-panel paper mode figure (serif, vector PDF, delta_bars + quantile_dotplot)."""
    vt.use(
        mode="paper",
        width="notion",
        colors=COLORS | {"4s SLA": "accent"},
        hangul=False,
    )
    fig, axes = vt.paper_grid(1, 2, height_px=250)

    vt.delta_bars(
        axes[0],
        [("System B", 52.0, 78.0), ("System A", 52.0, 63.0)],
        accent="System B",
        xlabel="Pass rate (%): base + gain",
    )
    vt.quantile_dotplot(
        axes[1],
        [
            ("System B", [1.1, 1.3, 1.4, 1.6, 1.7, 1.8, 1.9, 2.0, 2.2, 2.5, 2.8, 3.1]),
            ("System A", [2.4, 2.8, 3.1, 3.5, 3.9, 4.1, 4.4, 4.8, 5.2, 5.7, 6.1, 6.8]),
        ],
        n_dots=20,
        accent="System B",
        threshold=4.0,
        threshold_label="4s SLA",
        xlabel="Latency (s); 1 dot = 5%",
    )

    return vt.check(
        fig,
        out_dir / "05_paper_delta_quantile",
        {
            "claim": "System B adds +26 pp over baseline and stays under the 4s SLA in 20/20 quantiles.",
            "mark_means": "Panel A: baseline + incremental gain bar; Panel B: 1 dot = 5% latency quantile.",
            "source": "synthetic:starters.py",
            "candidates": ["delta-and-quantile-grid", "error-bar-table", "box-and-bar"],
            "look": {
                "claim_read": "System B gains more pass rate and avoids breaching the 4s SLA.",
                "mark_means": "Stacked gain bars on left; frequency-framed quantile dots on right.",
                "first_mark": "The blue gain segment and terracotta SLA-crossing dots on System A.",
                "removable": "None.",
            },
        },
        pdf=True,
    )


def build_all(out_dir: Path) -> list[tuple[Path, list[dict[str, str]]]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    builders = [
        build_segmented_strip,
        build_unit_field,
        build_grouped_repeat_matrix_dark,
        build_lane_timeline,
        build_paper_delta_and_quantile,
    ]
    return [fn(out_dir) for fn in builders]


def main(argv: list[str]) -> int:
    target = Path(argv[0]) if argv else Path("out_starters")
    results = build_all(target)
    errors = 0
    for rec_path, findings in results:
        errs = [f for f in findings if f["level"] == "error"]
        errors += len(errs)
        print(f"{rec_path.name}: {len(errs)} errors, {len(findings) - len(errs)} notes")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
