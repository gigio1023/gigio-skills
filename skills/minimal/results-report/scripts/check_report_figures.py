#!/usr/bin/env python3
"""Cross-artifact consistency linter for Markdown reports and gigio-figures .figure.json records.

Checks:
  1. Every linked .figure.json passes core delivery checks (complete required schema, 0 error
     findings across all render slots, look filled, answered notes, no invalid Wilson CI on
     shared/repeated runs, pairwise cross-figure subject hue consistency).
  2. Scoped claim-strength inflation: flags 'demonstrated' / 'proven' / '입증' in the same
     sentence/paragraph as single-run evidence (without poisoning unrelated multi-run sections
     or falsely blocking negated caveats like '입증했다고 볼 수 없다').
  3. Subject & image coverage: flags chromatic subjects absent from prose and local Markdown
     image embeds missing a corresponding .figure.json argument.
  4. Review notes for unanchored weasel words (ignoring list numbers & version tags like 'v2'),
     plain numbers wrapped in backticks (excluding commit SHAs / CLI flags), bold parenthetical
     rubric badges, and verbatim editorial chart-title echoes.

Usage:
    python3 check_report_figures.py report.md [fig1.figure.json ...]

Exit codes:
    0: zero error findings (notes may still appear)
    1: at least one error finding
    2: invalid arguments or malformed files
"""

from __future__ import annotations

import json
import math
import re
import sys
from itertools import combinations
from pathlib import Path
from typing import Any

REQUIRED_RECORD_FIELDS: tuple[str, ...] = ("claim", "mark_means", "source", "mode", "width")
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
    r"\b(demonstrated|proves|proven|conclusively|statistically\s+proven)\b|(?:입증했|입증되었|입증한다|증명했|확실히\s*우수)",
    re.IGNORECASE,
)
LOCAL_NEGATION_EN_RE = re.compile(
    r"\b(?:not|never|cannot|can't|avoid|fail(?:s|ed)?\s+to|cannot\s+be\s+used\s+to|no\s+single\s+run\s+is)\s+(?:\w+\s+){0,4}(?:demonstrat|prov|verif)",
    re.IGNORECASE,
)
LOCAL_NEGATION_KO_RE = re.compile(
    r"(?:입증|증명)[^\n.!?]{0,24}(?:않|못|없|아니|금지|불가|어렵|부족)"
)
SINGLE_RUN_RE = re.compile(
    r"\b(?:observed\s+in\s+(?:a\s+)?(?:single|one)\s+(?:[\w-]+\s+)?run"
    r"|in\s+(?:a\s+)?(?:single|one)\s+(?:[\w-]+\s+)?run"
    r"|(?:a\s+)?single\s+(?:[\w-]+\s+)?run"
    r"|one\s+[\w-]+\s+run"
    r"|measured\s+once"
    r"|k\s*=\s*1)\b"
    r"|(?:단일\s*실행|(?<!\d)1회\s*실행|한\s*번\s*실행)",
    re.IGNORECASE,
)
WEASEL_RE = re.compile(
    r"\b(significantly|substantially|dramatically|vast\s+majority|nearly\s+all|overwhelmingly)\b|"
    r"(?:압도적으로|현저히|상당히|획기적으로|대부분의\s*경우)",
    re.IGNORECASE,
)
BACKTICK_TOKEN_RE = re.compile(r"`([^`\n]+)`")
PLAIN_BACKTICK_NUM_RE = re.compile(r"^[+\-−]?[$€£₩]?\d[\d.,/\s]*(?:%|건|개|명|회|ms|s|x|×|pp|pt|px|KB|MB|GB)?$")
HEX_SHA_RE = re.compile(r"^[0-9a-f]{7,40}$", re.IGNORECASE)
RUBRIC_BADGE_RE = re.compile(
    r"\(\*\*(?:측정됨|모든\s*실행에서\s*유지|경계선|미측정|measured|borderline|not\s+measured)[^*]*\*\*\)"
)
LOCAL_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
HAS_MEASURED_NUMBER_RE = re.compile(r"\d")
NON_METRIC_DIGITS_RE = re.compile(
    r"^\s*\d+[.)]\s+|\b(?:v|r|step|phase|wave|pr|issue|query|run)\s*#?\d+(?:\.\d+)*\b|#\d+\b",
    re.IGNORECASE,
)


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


def _is_locally_negated(line: str) -> bool:
    return bool(LOCAL_NEGATION_EN_RE.search(line) or LOCAL_NEGATION_KO_RE.search(line))


def _collect_record_findings(rec: dict[str, Any]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str, str]] = set()
    sources: list[list[Any]] = []
    if isinstance(rec.get("findings"), list):
        sources.append(rec["findings"])
    renders = rec.get("renders")
    if isinstance(renders, dict):
        for slot in renders.values():
            if isinstance(slot, dict) and isinstance(slot.get("findings"), list):
                sources.append(slot["findings"])
    for flist in sources:
        for f in flist:
            if not isinstance(f, dict):
                continue
            key = (str(f.get("level") or ""), str(f.get("code") or ""), str(f.get("where") or ""), str(f.get("what") or ""))
            if key not in seen:
                seen.add(key)
                out.append(f)
    return out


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
    figure_stems: set[str] = set()
    figure_single_run = False

    for fp in figure_paths:
        raw = json.loads(fp.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError(f"{fp}: expected JSON object, got {type(raw).__name__}")
        rec: dict[str, Any] = raw
        stem = fp.name[:-len(".figure.json")] if fp.name.endswith(".figure.json") else fp.stem
        figure_stems.add(stem.lower())

        for req_field in REQUIRED_RECORD_FIELDS:
            if not str(rec.get(req_field) or "").strip():
                findings.append(_finding("error", fp.name, f"required field {req_field!r} is missing or empty", f"missing_{req_field}"))

        ans = rec.get("note_answers") if isinstance(rec.get("note_answers"), dict) else {}
        for f in _collect_record_findings(rec):
            lvl = f.get("level")
            if lvl == "error":
                findings.append(_finding("error", fp.name, f"unresolved figure error: {f.get('what')}", "figure_error"))
            elif lvl == "note":
                code = str(f.get("code") or "")
                what = str(f.get("what") or "")
                if not ((code and str(ans.get(code) or "").strip()) or (what and str(ans.get(what) or "").strip())):
                    findings.append(_finding("error", fp.name, f"unanswered figure note: {what}", "unanswered_figure_note"))

        look = rec.get("look") if isinstance(rec.get("look"), dict) else {}
        for field in LOOK_FIELDS:
            if not str(look.get(field) or "").strip():
                findings.append(_finding("error", fp.name, f"look.{field} is empty", "empty_figure_look"))

        interval = rec.get("interval")
        if isinstance(interval, dict):
            method = str(interval.get("method") or "").lower()
            unit = str(interval.get("sampling_unit") or "").lower()
            indep = interval.get("independent")
            if "wilson" in method and (indep is False or any(h in unit for h in NON_INDEPENDENT_HINTS)):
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
        for (f0, h0, hue0), (f1, h1, hue1) in combinations(entries, 2):
            if _hue_dist(hue0, hue1) > 25.0:
                findings.append(
                    _finding(
                        "error",
                        f"{f0} vs {f1}",
                        f"inconsistent subject hue for {subj!r}: {h0} vs {h1}",
                        "cross_figure_color",
                    )
                )

    # 2. Check local image embeds in report.md have matching audited .figure.json inputs.
    in_code_block = False
    paragraphs: list[list[tuple[int, str]]] = []
    cur_para: list[tuple[int, str]] = []
    for lineno, line in enumerate(report_text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            in_code_block = not in_code_block
            if cur_para:
                paragraphs.append(cur_para)
                cur_para = []
            continue
        if in_code_block:
            continue
        if not stripped:
            if cur_para:
                paragraphs.append(cur_para)
                cur_para = []
            continue
        cur_para.append((lineno, stripped))

        # Check local embedded image coverage when figure_paths were supplied or image is local raster/svg.
        for target in LOCAL_IMAGE_RE.findall(stripped):
            if target.startswith(("http://", "https://", "data:")):
                continue
            img_path = Path(target.split("#")[0].split("?")[0])
            if img_path.suffix.lower() in (".png", ".svg", ".jpg", ".jpeg", ".webp"):
                if img_path.stem.lower() not in figure_stems:
                    findings.append(
                        _finding(
                            "note",
                            f"{report_path.name}:{lineno}",
                            f"embedded local figure {target!r} has no matching .figure.json passed to check_report_figures.py",
                            "unverified_image",
                        )
                    )

        # Weasel-word check ignoring numbered-list markers & version tags.
        if WEASEL_RE.search(stripped):
            cleaned = NON_METRIC_DIGITS_RE.sub(" ", stripped)
            if not HAS_MEASURED_NUMBER_RE.search(cleaned):
                findings.append(
                    _finding(
                        "note",
                        f"{report_path.name}:{lineno}",
                        f"unanchored magnifier without a concrete number on this line: {stripped[:80]!r}",
                        "weasel_word",
                    )
                )

        # Backticked plain-number spam (excluding commit SHAs and CLI flags).
        plain_bt = [
            tok
            for tok in BACKTICK_TOKEN_RE.findall(stripped)
            if not HEX_SHA_RE.match(tok.strip())
            and not tok.strip().startswith("-")
            and PLAIN_BACKTICK_NUM_RE.match(tok.strip())
        ]
        if len(plain_bt) >= 3:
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
    if cur_para:
        paragraphs.append(cur_para)

    # 3. Scoped claim-strength inflation check (per sentence/paragraph, never poisoning unrelated sections).
    for para in paragraphs:
        para_single_run = any(SINGLE_RUN_RE.search(txt) for _, txt in para)
        for lineno, stripped in para:
            if not STRONG_CLAIM_RE.search(stripped) or _is_locally_negated(stripped):
                continue
            if SINGLE_RUN_RE.search(stripped):
                findings.append(
                    _finding(
                        "error",
                        f"{report_path.name}:{lineno}",
                        f"strong claim word used with single-run evidence: {stripped[:80]!r}",
                        "strength_inflation",
                    )
                )
            elif para_single_run or figure_single_run:
                findings.append(
                    _finding(
                        "note",
                        f"{report_path.name}:{lineno}",
                        f"strong claim word appears near single-run context; verify evidence meets 'demonstrated' bar: {stripped[:80]!r}",
                        "strength_inflation_review",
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
