"""Unit tests for results-report cross-artifact report-figure consistency linter."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_report_figures as crf  # noqa: E402


def _good_record(colors: dict[str, str], claim: str = "System B lowers latency.") -> dict[str, object]:
    return {
        "mode": "editorial",
        "width": "notion",
        "claim": claim,
        "mark_means": "One bar is median latency.",
        "source": "runs.csv",
        "colors": colors,
        "candidates": ["sorted-bars", "dot-strip"],
        "interval": None,
        "findings": [],
        "note_answers": {},
        "look": {
            "claim_read": "System B is faster.",
            "mark_means": "Median latency bars.",
            "first_mark": "Blue bar.",
            "removable": "None.",
        },
    }


class CheckReportFiguresTests(unittest.TestCase):
    def test_clean_report_and_consistent_figures_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            rep = t / "report.md"
            rep.write_text(
                "# Router Evaluation\n\n"
                "System B reduced median latency from 2.4 s to 1.3 s across 3 runs.\n"
                "System A missed 14/60 deadline attempts.\n",
                encoding="utf-8",
            )
            f1 = t / "f1.figure.json"
            f2 = t / "f2.figure.json"
            f1.write_text(json.dumps(_good_record({"System A": "#2D8A68", "System B": "#235796"})), encoding="utf-8")
            f2.write_text(json.dumps(_good_record({"System A": "#87CDAA", "System B": "#6496DC"})), encoding="utf-8")
            findings = crf.check_report_and_figures(rep, [f1, f2])
            self.assertEqual([f for f in findings if f["level"] == "error"], [])

    def test_catches_strength_inflation_color_swap_and_weasel_words(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            rep = t / "bad.md"
            rep.write_text(
                "# Single Run Readout\n\n"
                "Observed in one run: System B demonstrated superior throughput.\n"
                "The new pipeline is significantly faster overall.\n",
                encoding="utf-8",
            )
            f1 = t / "f1.figure.json"
            f2 = t / "f2.figure.json"
            f1.write_text(json.dumps(_good_record({"System A": "#2D8A68", "System B": "#235796"})), encoding="utf-8")
            f2.write_text(json.dumps(_good_record({"System A": "#235796", "System B": "#2D8A68"})), encoding="utf-8")
            findings = crf.check_report_and_figures(rep, [f1, f2])
            err_codes = {f["code"] for f in findings if f["level"] == "error"}
            note_codes = {f["code"] for f in findings if f["level"] == "note"}
            self.assertIn("strength_inflation", err_codes)
            self.assertIn("cross_figure_color", err_codes)
            self.assertIn("weasel_word", note_codes)
            self.assertIn("missing_subject_in_prose", note_codes)

    def test_catches_backtick_number_spam_and_rubric_badges(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rep = Path(tmp) / "noisy.md"
            rep.write_text(
                "SLA 미달은 `14/60`에서 `5/60`으로 (**측정됨**), 비용은 `$4.80`에서 `$1.60`으로 줄었다.\n"
                "Commits checked: `9f8e1a2`, `3b4c5d6`, `7e8f9a0`.\n",
                encoding="utf-8",
            )
            findings = crf.check_report_and_figures(rep, [])
            line1_codes = {f["code"] for f in findings if f["where"].endswith(":1")}
            line2_codes = {f["code"] for f in findings if f["where"].endswith(":2")}
            self.assertIn("backtick_number_spam", line1_codes)
            self.assertIn("rubric_badge_spam", line1_codes)
            self.assertNotIn("backtick_number_spam", line2_codes)

    def test_scoped_single_run_korean_negations_weasel_digits_and_missing_images(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            # 1. Legitimate Korean 11-run report + negated single-run caveat + mixed-run isolation pass with 0 errors.
            ok_rep = t / "ok.md"
            ok_rep.write_text(
                "11회 실행에서 효과를 입증했다.\n\n"
                "단일 실행이므로 지속 용량을 입증했다고 볼 수 없다.\n\n"
                "Pilot check: K=1 smoke run completed cleanly.\n\n"
                "Main benchmark (20 independent runs): System B demonstrated lower latency.\n",
                encoding="utf-8",
            )
            self.assertEqual([f for f in crf.check_report_and_figures(ok_rep, []) if f["level"] == "error"], [])

            # 2. Closed-loop one-run inflation, 'not a loss' non-negation, version-tag weasel, and unverified local image.
            bad_rep = t / "bad2.md"
            bad_rep.write_text(
                "In one closed-loop run, System B demonstrated capacity.\n\n"
                "Single run: System B demonstrated a gain, not a loss.\n\n"
                "1. Router v2 is significantly faster overall.\n\n"
                "![Summary chart](untracked_chart.png)\n",
                encoding="utf-8",
            )
            findings = crf.check_report_and_figures(bad_rep, [])
            err_lines = {f["where"] for f in findings if f["level"] == "error" and f["code"] == "strength_inflation"}
            self.assertIn("bad2.md:1", err_lines)
            self.assertIn("bad2.md:3", err_lines)
            note_codes = {f["code"] for f in findings if f["level"] == "note"}
            self.assertIn("weasel_word", note_codes)
            self.assertIn("unverified_image", note_codes)

            # 3. Malformed JSON array raises ValueError (exit code 2 in CLI).
            arr = t / "bad.figure.json"
            arr.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                crf.check_report_and_figures(ok_rep, [arr])


if __name__ == "__main__":
    unittest.main()
