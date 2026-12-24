#!/usr/bin/env python3
"""Cross-artifact consistency linter for Markdown reports and gigio-figures .figure.json records.

Checks:
  1. Every linked .figure.json passes core delivery checks (0 error findings, look filled,
     answered notes, no invalid Wilson CI on shared/repeated runs, cross-figure color consistency).
  2. Claim-strength inflation: flags 'demonstrated' / 'proven' / '입증' when the report or a
     linked figure indicates a single run ('observed in one run', 'single run', '단일 실행').
  3. Subject naming: flags chromatic subjects in figure records that never appear in the report.
  4. Amazon weasel-word review notes: flags unanchored magnifiers ('significantly', 'substantially',
     'nearly all', '압도적으로', '현저히', '대부분') on lines containing no concrete number.
  5. Editorial claim duplication note: flags verbatim copy-paste of an editorial figure's claim
     sentence in the Markdown prose.

Usage:
    python3 check_report_figures.py report.md [fig1.figure.json ...]

Exit codes:
    0: zero error findings (notes may still appear)
    1: at least one error finding
    2: invalid arguments or unreadable files
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any

LOOK_FIELDS: tuple[str, ...] = ("claim_read", "mark_means", "first_mark", "removable")
NON_INDEPENDENT_HINTS: tuple[str, ...] = (
    "repeat",
    "shared",
    "cluster",
    "run",
    "same item",
    "same app",
    "same task",
)
STRONG_CLAIM_RE = re.compile(
    r"\b(demonstrated|proves|proven|conclusively|statistically\s+proven)\b|(?:입증했|입증되었|증명했|확실히\s*우수)",
    re.IGNORECASE,
)
SINGLE_RUN_RE = re.compile(
    r"\b(observed\s+in\s+one\s+run|single\s+run|one\s+run|k\s*=\s*1)\b|(?:단일\s*실행|1회\s*실행|한\s*번\s*실행)",
    re.IGNORECASE,
)
WEASEL_RE = re.compile(
    r"\b(significantly|substantially|dramatically|vast\s+majority|nearly\s+all|overwhelmingly)\b|"
    r"(?:압도적으로|현저히|상당히|획기적으로|대부분의\s*경우)",
    re.IGNORECASE,
)
BACKTICK_NUMBER_RE = re.compile(r"`[+\-−]?[$€£₩]?\d[\d.,/\s%a-zA-Z가-힣]*`")
RUBRIC_BADGE_RE = re.compile(r"\(\*\*(?:측정됨|모든\s*실행에서\s*유지|경계선|미측정|measured|borderline|not\s+measured)[^*]*\*\*\)")
HAS_NUMBER_RE = re.compile(r"\d")


def _finding(level: str, where: str, what: str, code: str) -> dict[str, str]:
    return {"level": level, "where": where, "what": what, "code": code}


def _hex_to_oklch(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    l_ = 0.4122214708 * lin[0] + 0.5363325363 * lin[1] + 0.0514459929 * lin[2]
    m_ = 0.2119034982 * lin[0] + 0.6806995451 * lin[1] + 0.1073969566 * lin[2]
    s_ = 0.0883024619 * lin[0] + 0.2817188376 * lin[1] + 0.6299787005 * lin[2]
    l3, m3, s3 = max(l_, 0.0) ** (1 / 3), max(m_, 0.0) ** (1 / 3), max(s_, 0.0) ** (1 / 3)
    L = 0.2104542553 * l3 + 0.7936177850 * m3 - 0.0040720468 * s3
    a = 1.9779984951 * l3 - 2.4285922050 * m3 + 0.4505937099 * s3
    b = 0.0259040371 * l3 + 0.7827717662 * m3 - 0.8086757660 * s3
    return (L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360.0)


def _hue_dist(h1: float, h2: float) -> float:
    return min(abs(h1 - h2), 360.0 - abs(h1 - h2))


def check_report_and_figures(
    report_path: Path,
    figure_paths: list[Path],
) -> list[dict[str, str]]:
    """Audit a Markdown report together with its .figure.json records."""
    findings: list[dict[str, str]] = []
    report_text = report_path.read_text(encoding="utf-8")
    report_lower = report_text.lower()

    # 1. Check .figure.json delivery state & collect cross-figure subject hues.
    subject_hues: dict[str, list[tuple[str, str, float]]] = {}
    figure_single_run = False
    for fp in figure_paths:
        rec: dict[str, Any] = json.loads(fp.read_text(encoding="utf-8"))
        for f in rec.get("findings") or []:
            lvl = f.get("level")
            if lvl == "error":
                findings.append(_finding("error", fp.name, f"unresolved figure error: {f.get('what')}", "figure_error"))
            elif lvl == "note":
                ans = rec.get("note_answers") or {}
                code = str(f.get("code") or "")
                what = str(f.get("what") or "")
                if not ((code and str(ans.get(code) or "").strip()) or (what and str(ans.get(what) or "").strip())):
                    findings.append(_finding("error", fp.name, f"unanswered figure note: {what}", "unanswered_figure_note"))

        look = rec.get("look") or {}
        for field in LOOK_FIELDS:
            if not str(look.get(field) or "").strip():
                findings.append(_finding("error", fp.name, f"look.{field} is empty", "empty_figure_look"))

        interval = rec.get("interval")
        if isinstance(interval, dict):
            method = str(interval.get("method") or "").lower()
            unit = str(interval.get("sampling_unit") or "").lower()
            indep = interval.get("independent")
            if "wilson" in method and (indep is False or (indep is not True and any(h in unit for h in NON_INDEPENDENT_HINTS))):
                findings.append(_finding("error", fp.name, f"invalid Wilson CI on non-independent unit ({interval.get('sampling_unit')})", "invalid_wilson"))

        claim_str = str(rec.get("claim") or "").strip()
        if SINGLE_RUN_RE.search(claim_str) or SINGLE_RUN_RE.search(str(rec.get("source") or "")):
            figure_single_run = True

        # Check verbatim editorial claim copy-paste right inside report prose.
        if str(rec.get("mode") or "editorial") in ("editorial", "dark") and len(claim_str) >= 24:
            if claim_str.rstrip(".").lower() in report_lower:
                findings.append(
                    _finding(
                        "note",
                        f"{report_path.name} <-> {fp.name}",
                        f"editorial figure claim appears verbatim in prose ({claim_str[:60]!r}); avoid echoing chart titles",
                        "duplicate_editorial_claim",
                    )
                )

        colors = rec.get("colors") or {}
        if isinstance(colors, dict):
            for subj, hx in colors.items():
                subj_clean = str(subj).strip()
                if subj_clean and subj_clean.lower() not in report_lower:
                    findings.append(
                        _finding(
                            "note",
                            f"{report_path.name} <-> {fp.name}",
                            f"figure color subject {subj_clean!r} is not mentioned in {report_path.name}",
                            "missing_subject_in_prose",
                        )
                    )
                if isinstance(hx, str) and len(hx.lstrip("#")) == 6:
                    _, chroma, hue = _hex_to_oklch(hx)
                    if chroma >= 0.05:
                        subject_hues.setdefault(subj_clean.lower(), []).append((fp.name, hx.upper(), hue))

    for subj, entries in sorted(subject_hues.items()):
        if len(entries) < 2:
            continue
        f0, h0, hue0 = entries[0]
        for f1, h1, hue1 in entries[1:]:
            if _hue_dist(hue0, hue1) > 25.0:
                findings.append(
                    _finding(
                        "error",
                        f"{f0} vs {f1}",
                        f"inconsistent subject hue for {subj!r}: {h0} vs {h1}",
                        "cross_figure_color",
                    )
                )

    # 2. Claim-strength inflation vs single-run context.
    has_single_run = figure_single_run or bool(SINGLE_RUN_RE.search(report_text))
    in_code_block = False
    for lineno, line in enumerate(report_text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block or not stripped:
            continue
        if has_single_run and STRONG_CLAIM_RE.search(stripped):
            # Allow explicit negation examples like "never 'demonstrated'" or "cannot prove".
            if not re.search(r"\b(never|not|cannot|avoid)\b|금지|불가", stripped, re.IGNORECASE):
                findings.append(
                    _finding(
                        "error",
                        f"{report_path.name}:{lineno}",
                        f"strong claim word used in a single-run report: {stripped[:80]!r}",
                        "strength_inflation",
                    )
                )
        if WEASEL_RE.search(stripped) and not HAS_NUMBER_RE.search(stripped):
            findings.append(
                _finding(
                    "note",
                    f"{report_path.name}:{lineno}",
                    f"unanchored magnifier without a concrete number on this line: {stripped[:80]!r}",
                    "weasel_word",
                )
            )
        if len(BACKTICK_NUMBER_RE.findall(stripped)) >= 3:
            findings.append(
                _finding(
                    "note",
                    f"{report_path.name}:{lineno}",
                    f"3+ plain numbers wrapped in code backticks on one line; reserve backticks for code/IDs: {stripped[:80]!r}",
                    "backtick_number_spam",
                )
            )
        if RUBRIC_BADGE_RE.search(stripped):
            findings.append(
                _finding(
                    "note",
                    f"{report_path.name}:{lineno}",
                    f"bold parenthetical rubric badge in prose; weave claim strength naturally: {stripped[:80]!r}",
                    "rubric_badge_spam",
                )
            )
    return findings


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    report_path = Path(argv[0])
    fig_paths = [Path(p) for p in argv[1:]]
    try:
        findings = check_report_and_figures(report_path, fig_paths)
    except (OSError, ValueError, json.JSONDecodeError) as err:
        print(err, file=sys.stderr)
        return 2
    for f in findings:
        print(f"{f['level']} [{f['code']}]: {f['where']}: {f['what']}")
    return 1 if any(f["level"] == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
