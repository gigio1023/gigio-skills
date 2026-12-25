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

    def test_wcag_and_apca_contrast_on_light_and_dark_canvases(self) -> None:
        for mode_name in ("editorial", "paper", "dark"):
            m = audit_figure.resolve_mode(mode_name)
            bg = m["canvas"]
            is_dark = m.get("polarity") == "dark"
            self.assertGreaterEqual(colormath.contrast(m["ink"], bg), 7.0, f"{mode_name} ink")
            self.assertGreaterEqual(abs(colormath.apca_contrast(m["ink"], bg)), 80.0, f"{mode_name} ink APCA")
            self.assertGreaterEqual(colormath.contrast(m["mute"], bg), 4.5, f"{mode_name} mute")
            self.assertGreaterEqual(abs(colormath.apca_contrast(m["mute"], bg)), 45.0, f"{mode_name} mute APCA")
            self.assertGreaterEqual(colormath.contrast(m["neutral"], bg), 3.0, f"{mode_name} neutral")
            acc_text = self.tokens["accent"]["dark_text" if is_dark else "text"]
            self.assertGreaterEqual(colormath.contrast(acc_text, bg), 4.5, f"{mode_name} accent text")
            self.assertGreaterEqual(abs(colormath.apca_contrast(acc_text, bg)), 45.0, f"{mode_name} accent APCA")
            for name, ent in self.tokens["entity"].items():
                mark_hex = ent["dark_mark" if is_dark else "mark"]
                text_hex = ent["dark_text" if is_dark else "text"]
                self.assertGreaterEqual(colormath.contrast(mark_hex, bg), 3.0, f"{mode_name} entity.{name}.mark")
                self.assertGreaterEqual(colormath.contrast(text_hex, bg), 4.5, f"{mode_name} entity.{name}.text")
                self.assertGreaterEqual(abs(colormath.apca_contrast(text_hex, bg)), 45.0, f"{mode_name} entity.{name}.text APCA")

    def test_primary_entities_and_accent_cvd_separation(self) -> None:
        # Blue, green, and terracotta accent must remain distinguishable under CVD in both light and dark modes.
        for key in ("mark", "dark_mark"):
            core = [
                self.tokens["entity"]["blue"][key],
                self.tokens["entity"]["green"][key],
                self.tokens["accent"][key],
            ]
            for vision in (None, "protan", "deutan", "tritan"):
                for a, b in combinations(core, 2):
                    dist = colormath.distance(a, b, vision=vision)
                    self.assertGreaterEqual(
                        dist, 8.0, f"CVD separation failed for {key} ({a}, {b}) under {vision}: {dist:.2f}"
                    )

    def test_sequential_lightness_monotonically_decreases(self) -> None:
        lightnesses = [colormath.oklch(h)[0] for h in self.tokens["sequential"]]
        self.assertEqual(lightnesses, sorted(lightnesses, reverse=True))

    def test_academic_print_width_presets_schema(self) -> None:
        expected = {
            "paper-col": (312, 3.25),
            "paper-full": (660, 6.875),
            "paper-1col": (528, 5.5),
        }
        required_keys = {"css_px", "dpi", "title", "name", "value", "note", "floor"}
        for preset, (css_px, inches) in expected.items():
            self.assertIn(preset, self.tokens["width"])
            cfg = self.tokens["width"][preset]
            self.assertEqual(set(cfg.keys()), required_keys)
            self.assertEqual(cfg["css_px"], css_px)
            self.assertAlmostEqual(cfg["css_px"] / 96.0, inches, places=4)
            self.assertEqual(cfg["dpi"], 300)
            self.assertGreaterEqual(cfg["note"], cfg["floor"])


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

    def test_paper_fonttype_42_and_print_column_presets(self) -> None:
        import matplotlib as mpl
        import viz_theme as vt

        expected_widths = {
            "paper-col": (312, 3.25),
            "paper-full": (660, 6.875),
            "paper-1col": (528, 5.5),
        }
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for preset, (css_px, inches) in expected_widths.items():
                cfg = audit_figure.resolve_width(preset)
                self.assertEqual(cfg["css_px"], css_px)
                self.assertEqual(cfg["dpi"], 300)
                vt.use(mode="paper", width=preset, colors={"Target": "blue"}, hangul=False)
                self.assertEqual(mpl.rcParams["pdf.fonttype"], 42)
                self.assertEqual(mpl.rcParams["ps.fonttype"], 42)
                fig, ax = vt.figure(height_px=180)
                self.assertAlmostEqual(fig.get_size_inches()[0], inches, places=4)
                vt.rate_bars(ax, [("Target", 42, 50), ("Base", 28, 50)], accent="Target")
                _, findings = vt.check(
                    fig,
                    out / f"fig_{preset}",
                    {
                        "claim": "Target solves 84% vs 56% baseline",
                        "mark_means": "One bar is solve rate",
                        "source": "bench.csv",
                        "candidates": ["sorted-bars", "dot-plot"],
                    },
                    pdf=True,
                )
                self.assertEqual([f for f in findings if f["level"] == "error"], [], f"{preset} failed: {findings}")
                self.assertTrue((out / f"fig_{preset}.pdf").exists())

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
        fake_cards["record"] = {"mode": "explorer", "width": "phone", "claim": "c", "mark_means": "m", "source": "s"}
        ov_errs = {f.get("code") for f in render.evaluate_dom_report(fake_cards, "exp.html", 390) if f["level"] == "error"}
        self.assertIn("horizontal_overflow", ov_errs)

        fake_cards["width"] = 390
        exp_errs = [f for f in render.evaluate_dom_report(fake_cards, "exp.html", 390) if f["level"] == "error"]
        self.assertEqual(exp_errs, [])

        # Missing #figure-record blocks HTML delivery, and valid A4 11.3 px notes pass under a4 floor (10.7 px).
        no_rec = dict(fake_cards, card_boxes=[], record=None)
        self.assertIn("missing_record", {f.get("code") for f in render.evaluate_dom_report(no_rec, "x.html", 720) if f["level"] == "error"})
        a4_rep = {
            "width": 605,
            "height": 300,
            "console_errors": [],
            "font_issues": [],
            "texts": [{"kind": "html", "s": "Footnote", "size": 11.3, "bold": False, "fg": "#1A1A1A", "bg": "#FFFFFF", "l": 10, "t": 10, "r": 90, "b": 24, "bl": 0, "bt": 0, "br": 605, "bb": 300}],
            "card_boxes": [],
            "fills": [],
            "pattern_count": 0,
            "mark_count": 0,
            "record": {"mode": "paper", "width": "a4", "claim": "c", "mark_means": "m", "source": "s"},
        }
        self.assertEqual([f for f in render.evaluate_dom_report(a4_rep, "a4.html", 605) if f["level"] == "error"], [])

    def test_figkit_record_script_and_dark_mode_helpers(self) -> None:
        html_doc = figkit.page(
            figkit.svg(figkit.rect(20, 20, 100, 20, figkit.entity_color("blue", mode="dark")), 80, mode="dark"),
            mode="dark",
            record={"mode": "dark", "claim": "A", "mark_means": "bar", "colors": {"A": figkit.entity_color("blue", mode="dark")}},
        )
        self.assertIn('id="figure-record"', html_doc)
        self.assertIn("#141413", html_doc)
        self.assertEqual(figkit.entity_color("blue", mode="dark"), "#6496DC")
        self.assertEqual(figkit.accent_color("mark", mode="dark"), "#E58258")
        self.assertNotIn("ACCENT_FACE", dir(figkit))

    def test_marker_only_plot_uses_marker_colors_and_unicode_minus_works(self) -> None:
        import viz_theme as vt

        vt.use(mode="editorial", width="notion", colors={"System A": "blue"}, hangul=False)
        fig, ax = vt.figure(height_px=180)
        # No `color=` passed; linestyle="none" should audit mfc/mec instead of default tab10 stroke color.
        ax.plot([1, 2, 3], [0, 0, 0], linestyle="none", marker="o", mfc=vt.color("System A"), mec="#FAF9F5")
        ax.text(2, 0.2, "System A (\u221267%)", ha="center")
        ax.set_ylim(-0.5, 0.6)
        findings = audit_figure.live(
            fig,
            mode="editorial",
            width="notion",
            record={"colors": vt.color_map(), "candidates": ["dot-strip", "bars"]},
        )
        errs = [f for f in findings if f["level"] == "error"]
        self.assertEqual(errs, [], f"unexpected errors on marker-only plot: {errs}")

    def test_tabular_nums_note_triggers_on_unaligned_numeric_cells(self) -> None:
        rep = {
            "width": 720,
            "height": 240,
            "console_errors": [],
            "font_issues": [],
            "texts": [],
            "card_boxes": [],
            "fills": [],
            "pattern_count": 0,
            "mark_count": 0,
            "non_tabular_numeric": 4,
            "record": {"mode": "editorial", "candidates": ["a", "b"]},
        }
        notes = {f.get("code") for f in render.evaluate_dom_report(rep, "t.html", 720) if f["level"] == "note"}
        self.assertIn("missing_tabular_nums", notes)

    def test_golden_starters_build_and_pass_deliver_with_pdf(self) -> None:
        import starters

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            results = starters.build_all(out)
            self.assertEqual(len(results), 5)
            rec_paths = [p for p, _ in results]
            for rec_path, findings in results:
                errs = [f for f in findings if f["level"] == "error"]
                self.assertEqual(errs, [], f"{rec_path.name} failed live audit: {errs}")
                self.assertTrue(rec_path.with_name(rec_path.name.replace(".figure.json", ".png")).exists())
                self.assertTrue(rec_path.with_name(rec_path.name.replace(".figure.json", ".svg")).exists())
            # Starter 5 exports a vector PDF in paper mode.
            self.assertTrue((out / "05_paper_delta_quantile.pdf").exists())
            # Entire mixed editorial + dark + paper batch passes cross-figure deliver().
            deliver_errs = audit_figure.deliver(rec_paths)
            self.assertEqual(deliver_errs, [], f"deliver failed across starters: {deliver_errs}")

    def test_quantile_dotplot_run_dots_dark_heatmap_and_schema_regressions(self) -> None:
        import viz_theme as vt

        # 1. Quantile dotplot: exact breach counts (12/20 on Starter #5, 2/20 on [0]+[4.99]*8+[10]) and zero clipping on 20 identical points.
        vt.use(mode="paper", width="notion", colors={"A": "green"}, hangul=False)
        fig, ax = vt.figure(height_px=220)
        vt.quantile_dotplot(ax, [("A", [2.4, 2.8, 3.1, 3.5, 3.9, 4.1, 4.4, 4.8, 5.2, 5.7, 6.1, 6.8])], n_dots=20, threshold=4.0, threshold_label="4s SLA")
        breach_dots = [ln for ln in ax.lines if ln.get_marker() == "o" and ln.get_color() == vt._STATE["accent"]]
        non_breach_dots = [ln for ln in ax.lines if ln.get_marker() == "o" and ln.get_color() != vt._STATE["accent"]]
        self.assertEqual(len(breach_dots), 12)
        self.assertEqual(len(non_breach_dots), 8)
        vt.plt.close(fig)

        fig, ax = vt.figure(height_px=220)
        vt.quantile_dotplot(ax, [("A", [0.0] + [4.99] * 8 + [10.0])], n_dots=20, threshold=5.0, threshold_label="5s")
        breach_dots = [ln for ln in ax.lines if ln.get_marker() == "o" and ln.get_color() == vt._STATE["accent"]]
        self.assertEqual(len(breach_dots), 2)
        vt.plt.close(fig)

        fig, ax = vt.figure(height_px=220)
        vt.quantile_dotplot(ax, [("A", [3.0] * 20)], n_dots=20, threshold=4.0, threshold_label="4s")
        dot_ys = [float(ln.get_ydata()[0]) for ln in ax.lines if ln.get_marker() == "o"]
        self.assertEqual(len(dot_ys), 20)
        self.assertTrue(all(-0.45 <= y <= 0.45 for y in dot_ys), f"dots clipped outside row bounds: {dot_ys}")
        vt.plt.close(fig)

        # 2. run_dots with 12 repeats stays strictly inside row bounds.
        fig, ax = vt.figure(height_px=200)
        vt.run_dots(ax, [("A", [1.0 + i * 0.1 for i in range(12)])], log=False)
        run_ys = [float(ln.get_ydata()[0]) for ln in ax.lines if ln.get_marker() == "o"]
        self.assertEqual(len(run_ys), 12)
        self.assertTrue(all(-0.45 <= y <= 0.45 for y in run_ys), f"run_dots clipped: {run_ys}")
        vt.plt.close(fig)

        # 3. Dark-mode count_grid chooses high-contrast dark ink on pale cells and passes live audit cleanly.
        vt.use(mode="dark", width="notion", hangul=False)
        fig, ax = vt.figure(height_px=220)
        vt.count_grid(ax, [[0, 5], [10, 20]], ["R1", "R2"], ["C1", "C2"], vmax=20)
        with tempfile.TemporaryDirectory() as tmp:
            _, findings = vt.check(
                fig,
                Path(tmp) / "dark_heat",
                {"claim": "Cell counts rise bottom-right.", "mark_means": "One cell is count.", "source": "s.csv", "route": "lookup"},
            )
            self.assertEqual([f for f in findings if f["level"] == "error"], [], f"dark count_grid failed: {findings}")

        # 4. Empty stub record, contradictory Wilson independent=True, top-level JSON array, and multi-slot failed render all fail deliver().
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            stub = t / "stub.figure.json"
            stub.write_text(json.dumps({"look": {k: "x" for k in audit_figure.LOOK_FIELDS}}), encoding="utf-8")
            stub_codes = {e.get("code") for e in audit_figure.deliver(stub)}
            self.assertIn("missing_claim", stub_codes)
            self.assertIn("missing_source", stub_codes)

            arr = t / "arr.figure.json"
            arr.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                audit_figure.deliver(arr)

            contra = t / "contra.figure.json"
            contra.write_text(
                json.dumps(
                    {
                        "mode": "editorial",
                        "width": "notion",
                        "claim": "c",
                        "mark_means": "m",
                        "source": "s",
                        "interval": {"method": "Wilson 95%", "sampling_unit": "3 repeated runs on shared items", "independent": True, "decision": "rank"},
                        "look": {k: "x" for k in audit_figure.LOOK_FIELDS},
                    }
                ),
                encoding="utf-8",
            )
            self.assertIn("invalid_wilson", {e.get("code") for e in audit_figure.deliver(contra)})

            multislot = t / "multi.figure.json"
            multislot.write_text(
                json.dumps(
                    {
                        "mode": "explorer",
                        "width": "phone",
                        "claim": "c",
                        "mark_means": "m",
                        "source": "s",
                        "findings": [],
                        "renders": {
                            "390w:#trace": {"findings": [{"level": "error", "where": "x", "what": "overflow", "code": "horizontal_overflow"}]},
                            "720w:#time": {"findings": []},
                        },
                        "look": {k: "x" for k in audit_figure.LOOK_FIELDS},
                    }
                ),
                encoding="utf-8",
            )
            self.assertIn("horizontal_overflow", {e.get("code") for e in audit_figure.deliver(multislot)})


if __name__ == "__main__":
    unittest.main()
