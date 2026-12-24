"""Contract and accept/reject fixture tests for gigio-figures v3."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import audit_figure  # noqa: E402
import colormath  # noqa: E402
import figkit  # noqa: E402
import render  # noqa: E402


class ColorAccessibilityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tokens = json.loads((ROOT / "assets/tokens.json").read_text(encoding="utf-8"))

    def test_wcag_contrast_on_mode_canvases(self) -> None:
        for mode_name in ("editorial", "paper"):
            m = audit_figure.resolve_mode(mode_name)
            bg = m["canvas"]
            self.assertGreaterEqual(colormath.contrast(m["ink"], bg), 7.0, f"{mode_name} ink")
            self.assertGreaterEqual(colormath.contrast(m["mute"], bg), 4.5, f"{mode_name} mute")
            self.assertGreaterEqual(colormath.contrast(m["neutral"], bg), 3.0, f"{mode_name} neutral")
            self.assertGreaterEqual(
                colormath.contrast(self.tokens["accent"]["text"], bg), 4.5, f"{mode_name} accent text"
            )
            for name, ent in self.tokens["entity"].items():
                self.assertGreaterEqual(
                    colormath.contrast(ent["mark"], bg), 3.0, f"{mode_name} entity.{name}.mark"
                )
                self.assertGreaterEqual(
                    colormath.contrast(ent["text"], bg), 4.5, f"{mode_name} entity.{name}.text"
                )

    def test_primary_entities_and_accent_cvd_separation(self) -> None:
        # Blue, green, and terracotta accent must remain distinguishable under CVD.
        core = [
            self.tokens["entity"]["blue"]["mark"],
            self.tokens["entity"]["green"]["mark"],
            self.tokens["accent"]["mark"],
        ]
        for vision in (None, "protan", "deutan", "tritan"):
            for a, b in combinations(core, 2):
                dist = colormath.distance(a, b, vision=vision)
                self.assertGreaterEqual(
                    dist, 8.0, f"CVD separation failed for ({a}, {b}) under {vision}: {dist:.2f}"
                )

    def test_sequential_lightness_monotonically_decreases(self) -> None:
        lightnesses = [colormath.oklch(h)[0] for h in self.tokens["sequential"]]
        self.assertEqual(lightnesses, sorted(lightnesses, reverse=True))


class StaticAndRecordAuditTests(unittest.TestCase):
    def test_static_allows_custom_rcparams_and_axes_off_while_catching_real_bugs(self) -> None:
        good_custom = "\n".join(
            [
                "import matplotlib.pyplot as plt",
                "from matplotlib.patches import Rectangle",
                "plt.rcParams['font.family'] = 'serif'",
                "fig, ax = plt.subplots()",
                "ax.axis('off')",
                "ax.add_patch(Rectangle((0, 0), 1, 1))",
                "fig.savefig('unit_field.png')",
            ]
        )
        bad_code = "\n".join(
            [
                "import matplotlib.pyplot as plt",
                "fig, ax = plt.subplots(subplot_kw={'projection': '3d'})",
                "ax.twinx()",
                "ax.imshow([[1, 2]], cmap='rainbow')",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            p_good = Path(tmp) / "good.py"
            p_good.write_text(good_custom, encoding="utf-8")
            good_errs = [f for f in audit_figure.static(p_good) if f["level"] == "error"]
            self.assertEqual(good_errs, [])

            p_bad = Path(tmp) / "bad.py"
            p_bad.write_text(bad_code, encoding="utf-8")
            bad_codes = {f.get("code") for f in audit_figure.static(p_bad) if f["level"] == "error"}
            self.assertIn("dual_axis", bad_codes)
            self.assertIn("banned_cmap", bad_codes)
            self.assertIn("banned_projection", bad_codes)

    def test_deliver_enforces_look_notes_wilson_and_cross_figure_color_consistency(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rec1 = Path(tmp) / "fig1.figure.json"
            rec2 = Path(tmp) / "fig2.figure.json"
            base = {
                "mode": "editorial",
                "width": "notion",
                "claim": "System B finds more items per dollar.",
                "mark_means": "One block is one finding.",
                "source": "runs.csv",
                "colors": {"System A": "#2D8A68", "System B": "#235796"},
                "candidates": ["segmented-strip", "unit-field", "sorted-bars"],
                "interval": None,
                "findings": [{"level": "note", "where": "figure", "what": "example note", "code": "n1"}],
                "note_answers": {},
                "look": None,
            }
            rec1.write_text(json.dumps(base), encoding="utf-8")
            errs = audit_figure.deliver(rec1)
            codes = {e.get("code") for e in errs}
            self.assertIn("empty_look", codes)
            self.assertIn("unanswered_note", codes)

            # Invalid Wilson on repeated shared-item runs fails deliver.
            bad_wilson = dict(base)
            bad_wilson["look"] = {k: "checked" for k in audit_figure.LOOK_FIELDS}
            bad_wilson["note_answers"] = {"n1": "kept intentionally"}
            bad_wilson["interval"] = {
                "method": "95% Wilson CI",
                "sampling_unit": "3 repeated runs on shared items",
                "decision": "rank A vs B",
            }
            rec1.write_text(json.dumps(bad_wilson), encoding="utf-8")
            self.assertIn("invalid_wilson", {e.get("code") for e in audit_figure.deliver(rec1)})

            # Valid consistent set passes.
            good1 = dict(bad_wilson, interval=None)
            good2 = dict(good1, colors={"System A": "#9BCAB8", "System B": "#235796"})  # tint of green allowed
            rec1.write_text(json.dumps(good1), encoding="utf-8")
            rec2.write_text(json.dumps(good2), encoding="utf-8")
            self.assertEqual(audit_figure.deliver([rec1, rec2]), [])

            # Swapping System A to blue across figures fails deliver.
            swapped = dict(good1, colors={"System A": "#235796", "System B": "#2D8A68"})
            rec2.write_text(json.dumps(swapped), encoding="utf-8")
            self.assertIn("cross_figure_color", {e.get("code") for e in audit_figure.deliver([rec1, rec2])})


class AcceptAndRejectMatplotlibFixtureTests(unittest.TestCase):
    def test_accept_bespoke_unit_strip_and_paper_serif_figures(self) -> None:
        from matplotlib.patches import Rectangle
        import viz_theme as vt

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)

            # 1. Bespoke segmented unit strip (editorial mode, axis off + custom patches, 2 entity hues).
            vt.use(mode="editorial", width="notion", colors={"System A": "green", "System B": "blue"}, hangul=False)
            fig, ax = vt.figure(height_px=210)
            ax.axis("off")
            ax.set_xlim(0, 10)
            ax.set_ylim(0, 3)
            vt.frame(fig, "System B costs less per finding", "One block is one finding; strip length is spend", "n=12 runs")
            for idx in range(8):
                ax.add_patch(Rectangle((1.8 + idx * 0.9, 1.8), 0.8, 0.45, facecolor=vt.color("System A")))
            for idx in range(12):
                ax.add_patch(Rectangle((1.8 + idx * 0.25, 0.8), 0.2, 0.45, facecolor=vt.color("System B")))
            ax.text(0.1, 2.0, "System A", va="center")
            ax.text(0.1, 1.0, "System B", va="center")
            _, findings = vt.check(
                fig,
                out / "segmented_strip",
                {
                    "claim": "System B costs less per finding",
                    "mark_means": "One block is one finding",
                    "source": "runs.csv",
                    "candidates": ["segmented-strip", "scatter", "sorted-bars"],
                },
            )
            self.assertEqual([f for f in findings if f["level"] == "error"], [])

            # 2. Paper mode serif single-question chart (no frame title inside image).
            vt.use(mode="paper", width="notion", colors={"Target": "blue"}, hangul=False)
            fig, ax = vt.figure(height_px=200)
            vt.rate_bars(ax, [("Target", 42, 50), ("Baseline", 28, 50)], accent="Target")
            _, findings = vt.check(
                fig,
                out / "paper_bars",
                {
                    "claim": "Target solves 84% vs 56% baseline",
                    "mark_means": "One bar is solve rate",
                    "source": "bench.csv",
                    "candidates": ["sorted-bars", "unit-matrix", "dot-plot"],
                },
            )
            self.assertEqual([f for f in findings if f["level"] == "error"], [])

            # 3. Fractional unit_positions math check.
            pos = vt.unit_positions(3.4, per_row=2, size=1.0, gap=0.2)
            self.assertEqual(len(pos), 4)
            self.assertAlmostEqual(pos[-1][2], 0.4, places=5)

    def test_reject_text_card_wall_unnamed_color_and_bad_bars(self) -> None:
        from matplotlib.patches import FancyBboxPatch
        import viz_theme as vt

        vt.use(mode="editorial", width="notion", hangul=False)
        # 1. Text-card wall (>50% canvas covered by 3+ prose cards).
        fig, ax = vt.figure(height_px=320)
        ax.axis("off")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        for idx, y in enumerate((6.8, 3.6, 0.4)):
            ax.add_patch(FancyBboxPatch((0.4, y), 9.2, 2.7, facecolor="#EFEADC", edgecolor="#DEDBD0"))
            ax.text(0.8, y + 1.3, f"Card {idx}: long prose sentence explaining system\nsecond line of prose in box", va="center")
        findings = audit_figure.live(fig, mode="editorial", width="notion")
        self.assertIn("text_card_wall", {f.get("code") for f in findings if f["level"] == "error"})

        # 2. Bar omitting zero + error bar + dense hatch + unnamed color.
        fig, ax = vt.figure(height_px=180)
        ax.bar(["A", "B"], [60, 80], yerr=[5, 6], hatch="///", color="#235796")
        ax.set_ylim(50, 90)
        findings = audit_figure.live(fig, mode="editorial", width="notion", record={"colors": {}, "candidates": ["a", "b"]})
        codes = {f.get("code") for f in findings if f["level"] == "error"}
        self.assertIn("bar_no_zero", codes)
        self.assertIn("error_bar_on_bar", codes)
        self.assertIn("dense_hatch", codes)
        self.assertIn("unnamed_color", codes)


class RenderDomContractTests(unittest.TestCase):
    def test_evaluate_dom_catches_html_text_card_wall_and_accepts_explorer(self) -> None:
        fake_cards = {
            "width": 720,
            "height": 400,
            "console_errors": [],
            "font_issues": [],
            "texts": [],
            "card_boxes": [
                {"chars": 80, "lines": 3, "area": 60000},
                {"chars": 90, "lines": 3, "area": 60000},
                {"chars": 85, "lines": 3, "area": 60000},
            ],
            "fills": [],
            "pattern_count": 0,
            "mark_count": 0,
            "record": {"mode": "editorial", "candidates": ["a", "b"]},
        }
        ed_errs = {f.get("code") for f in render.evaluate_dom_report(fake_cards, "card.html", 720) if f["level"] == "error"}
        self.assertIn("text_card_wall", ed_errs)

        # In explorer mode at 390 px, cards stay a note, while horizontal overflow is an error.
        fake_cards["record"] = {"mode": "explorer"}
        ov_errs = {f.get("code") for f in render.evaluate_dom_report(fake_cards, "exp.html", 390) if f["level"] == "error"}
        self.assertIn("horizontal_overflow", ov_errs)

        fake_cards["width"] = 390
        exp_errs = [f for f in render.evaluate_dom_report(fake_cards, "exp.html", 390) if f["level"] == "error"]
        self.assertEqual(exp_errs, [])

    def test_figkit_record_script_embeds_valid_json(self) -> None:
        html_doc = figkit.page(
            figkit.svg(figkit.rect(20, 20, 100, 20, figkit.ENTITY["blue"]["mark"]), 80),
            record={"mode": "editorial", "claim": "A", "mark_means": "bar", "colors": {"A": "#235796"}},
        )
        self.assertIn('id="figure-record"', html_doc)
        self.assertNotIn("ACCENT_FACE", dir(figkit))


if __name__ == "__main__":
    unittest.main()
