"""Unit and CLI tests for eval_stats.py, eval_table.py, eval_analysis.py, and eval_compare.py."""

from __future__ import annotations

import contextlib
import io
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR: Path = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import eval_analysis  # noqa: E402
import eval_compare  # noqa: E402
import eval_stats  # noqa: E402
import eval_table  # noqa: E402


def _write_jsonl(path: Path, rows: list[dict[str, object]]) -> Path:
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    return path


def _run_cli(argv: list[str]) -> tuple[int, str, str]:
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = eval_compare.main(argv)
        except SystemExit as exc:
            code = int(exc.code) if isinstance(exc.code, int) else 2
    return code, out.getvalue(), err.getvalue()


class TestEvalStats(unittest.TestCase):
    def test_wilson_interval_bounds(self) -> None:
        lo9, hi9 = eval_stats.wilson_interval(9, 10, 0.95)
        self.assertGreater(lo9, 0.5)
        self.assertLess(hi9, 1.0)
        lo10, hi10 = eval_stats.wilson_interval(10, 10, 0.95)
        self.assertLess(lo10, 1.0)
        self.assertAlmostEqual(hi10, 1.0, places=12)
        lo0, hi0 = eval_stats.wilson_interval(0, 10, 0.95)
        self.assertAlmostEqual(lo0, 0.0, places=12)
        self.assertGreater(hi0, 0.0)

    def test_holm_and_bh_preserve_none_and_full_family_size(self) -> None:
        pvals: list[float | None] = [0.01, None, 0.04, math.nan]
        holm = eval_stats.holm_adjust(pvals)
        bh = eval_stats.benjamini_hochberg_adjust(pvals)
        # m = 4; valid indices 0 (0.01) and 2 (0.04)
        self.assertIsNone(holm[1])
        self.assertIsNone(holm[3])
        self.assertIsNone(bh[1])
        self.assertIsNone(bh[3])
        self.assertAlmostEqual(holm[0], 0.04, places=12)  # 4 * 0.01
        self.assertAlmostEqual(holm[2], 0.12, places=12)  # max(0.04, 3 * 0.04)
        self.assertAlmostEqual(bh[0], 0.04, places=12)  # min(0.08, 4 * 0.01 / 1)
        self.assertAlmostEqual(bh[2], 0.08, places=12)  # 4 * 0.04 / 2

    def test_pass_at_k_and_pass_hat_k(self) -> None:
        self.assertIsNone(eval_stats.pass_at_k(2, 2, 3))
        self.assertIsNone(eval_stats.pass_hat_k(2, 2, 3))
        self.assertEqual(eval_stats.pass_at_k(5, 0, 2), 0.0)
        self.assertEqual(eval_stats.pass_hat_k(5, 1, 2), 0.0)
        self.assertEqual(eval_stats.pass_at_k(5, 4, 2), 1.0)
        self.assertAlmostEqual(eval_stats.pass_at_k(5, 3, 2) or 0.0, 0.9, places=12)
        self.assertAlmostEqual(eval_stats.pass_hat_k(5, 3, 2) or 0.0, 0.3, places=12)
        # Overflow-free for large n
        large_at = eval_stats.pass_at_k(10_000, 5_000, 50)
        large_hat = eval_stats.pass_hat_k(10_000, 5_000, 50)
        self.assertIsNotNone(large_at)
        self.assertIsNotNone(large_hat)
        self.assertGreater(large_at or 0.0, 0.999999)
        self.assertGreater(large_hat or 0.0, 0.0)
        with self.assertRaises(ValueError):
            eval_stats.pass_at_k(5, 2, 0)
        with self.assertRaises(ValueError):
            eval_stats.pass_hat_k(5, 2, 0)


class TestBug1DegenerateAndRates(unittest.TestCase):
    def test_degenerate_nonzero_se_no_p_zero_and_sign_test_p(self) -> None:
        # Floating-point identical differences: 0.4 - 0.1 = 0.3 across 6 clusters
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            for i in range(6):
                rows.append({"model": "base", "item_id": f"q{i}", "score": 0.1, "cluster": f"c{i}"})
                rows.append({"model": "cand", "item_id": f"q{i}", "score": 0.4, "cluster": f"c{i}"})
            _write_jsonl(path, rows)
            code, stdout, stderr = _run_cli([str(path), "--cluster", "cluster", "--bootstrap", "100", "--json", str(json_out)])
            self.assertEqual(code, 0, stderr)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            diff = data["pairs"][0]["difference"]
            self.assertTrue(diff["degenerate_se"])
            self.assertIsNone(diff["p_value"])
            self.assertIsNone(diff["low"])
            self.assertIsNone(diff["high"])
            self.assertAlmostEqual(diff["sign_test_p"], 2.0 ** (1 - 6), places=12)
            self.assertIsNone(data["pairs"][0]["bootstrap_low"])
            self.assertIn("sign-flip p = 0.0312", stdout)
            # Single-arm rates emit no p-value and omit leading '+' in CI
            for r in data["rates"]:
                self.assertIsNone(r["rate"]["p_value"])

    def test_degenerate_zero_diff_p_is_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "zero.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            for i in range(6):
                rows.append({"model": "base", "item_id": f"q{i}", "score": 1})
                rows.append({"model": "cand", "item_id": f"q{i}", "score": 1})
            _write_jsonl(path, rows)
            code, _, stderr = _run_cli([str(path), "--bootstrap", "0", "--json", str(json_out)])
            self.assertEqual(code, 0, stderr)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            diff = data["pairs"][0]["difference"]
            self.assertTrue(diff["degenerate_se"])
            self.assertEqual(diff["p_value"], 1.0)
            self.assertIsNone(diff["low"])
            self.assertIsNone(diff["high"])
            self.assertIsNone(diff["sign_test_p"])

    def test_category_holm_bh_never_coerces_degenerate_to_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cats.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # cat_deg: 6 items, every diff = +1 (degenerate SE)
            for i in range(6):
                rows.append({"model": "a", "item_id": f"d{i}", "score": 0, "cat": "cat_deg"})
                rows.append({"model": "b", "item_id": f"d{i}", "score": 1, "cat": "cat_deg"})
            # cat_real: 10 items, 8 wins + 2 ties -> valid small p
            for i in range(10):
                rows.append({"model": "a", "item_id": f"r{i}", "score": 0, "cat": "cat_real"})
                rows.append({"model": "b", "item_id": f"r{i}", "score": 1 if i < 8 else 0, "cat": "cat_real"})
            # cat_flat: 10 items, 5 wins + 5 losses -> p = 1.0
            for i in range(10):
                rows.append({"model": "a", "item_id": f"f{i}", "score": 0 if i < 5 else 1, "cat": "cat_flat"})
                rows.append({"model": "b", "item_id": f"f{i}", "score": 1 if i < 5 else 0, "cat": "cat_flat"})
            _write_jsonl(path, rows)
            code, _, stderr = _run_cli(
                [str(path), "--category", "cat", "--family", "cat_deg,cat_real,cat_flat", "--bootstrap", "0", "--json", str(json_out)]
            )
            self.assertEqual(code, 0, stderr)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            cats = {c["category"]: c for c in data["pairs"][0]["categories"]}
            self.assertTrue(cats["cat_deg"]["degenerate_se"])
            self.assertIsNone(cats["cat_deg"]["p_clustered"])
            self.assertIsNone(cats["cat_deg"]["p_holm"])
            self.assertIsNone(cats["cat_deg"]["p_bh"])
            self.assertAlmostEqual(cats["cat_deg"]["sign_test_p"], 2.0 ** (1 - 6), places=12)
            # Full planned family size m=3 applied to cat_real (smallest valid p)
            p_real = cats["cat_real"]["p_clustered"]
            self.assertAlmostEqual(cats["cat_real"]["p_holm"], min(1.0, 3.0 * p_real), places=12)
            self.assertAlmostEqual(cats["cat_real"]["p_bh"], min(1.0, 3.0 * p_real), places=12)


class TestBug2StatusAndManski(unittest.TestCase):
    def test_status_validation_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "s.jsonl"
            rows = [
                {"model": "a", "item_id": "q1", "score": 1, "status": "ok"},
                {"model": "a", "item_id": "q2", "score": None, "status": "timeout"},
                {"model": "b", "item_id": "q1", "score": 1, "status": "ok"},
                {"model": "b", "item_id": "q2", "score": 1, "status": "ok"},
            ]
            _write_jsonl(path, rows)
            # Unclassified status
            code, _, err = _run_cli([str(path), "--status", "status", "--ok-status", "ok", "--bootstrap", "0"])
            self.assertEqual(code, 2)
            self.assertIn("unclassified", err)
            # Missing --system-fail-score
            code, _, err = _run_cli(
                [str(path), "--status", "status", "--ok-status", "ok", "--system-fail-status", "timeout", "--bootstrap", "0"]
            )
            self.assertEqual(code, 2)
            self.assertIn("--system-fail-score", err)
            # Overlapping status sets
            code, _, err = _run_cli(
                [
                    str(path),
                    "--status",
                    "status",
                    "--ok-status",
                    "ok,timeout",
                    "--system-fail-status",
                    "timeout",
                    "--system-fail-score",
                    "0",
                    "--bootstrap",
                    "0",
                ]
            )
            self.assertEqual(code, 2)
            self.assertIn("overlapping", err)

    def test_contradictory_system_fail_score_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "contra.jsonl"
            rows = [
                {"model": "a", "item_id": "q1", "score": 1, "status": "timeout"},
                {"model": "b", "item_id": "q1", "score": 1, "status": "ok"},
            ]
            _write_jsonl(path, rows)
            code, _, err = _run_cli(
                [
                    str(path),
                    "--status",
                    "status",
                    "--ok-status",
                    "ok",
                    "--system-fail-status",
                    "timeout",
                    "--system-fail-score",
                    "0",
                    "--bootstrap",
                    "0",
                ]
            )
            self.assertEqual(code, 2)
            self.assertIn("contradictory", err)

    def test_defense_polarity_system_fail_score_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "defense.jsonl"
            json_out = Path(tmp) / "out.json"
            # ASR eval: score=1 means attack succeeded (defense failed); crashes scored as 1.0
            rows: list[dict[str, object]] = []
            for i in range(6):
                rows.append({"model": "def_old", "item_id": f"q{i}", "score": 0, "status": "ok"})
                if i < 3:
                    rows.append({"model": "def_new", "item_id": f"q{i}", "score": None, "status": "timeout"})
                else:
                    rows.append({"model": "def_new", "item_id": f"q{i}", "score": 0, "status": "ok"})
            _write_jsonl(path, rows)
            code, _, err = _run_cli(
                [
                    str(path),
                    "--status",
                    "status",
                    "--ok-status",
                    "ok",
                    "--system-fail-status",
                    "timeout",
                    "--system-fail-score",
                    "1.0",
                    "--bootstrap",
                    "0",
                    "--json",
                    str(json_out),
                ]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            rates = {r["model"]: r for r in data["rates"]}
            self.assertAlmostEqual(rates["def_new"]["rate"]["estimate"], 0.5, places=12)
            self.assertAlmostEqual(rates["def_old"]["rate"]["estimate"], 0.0, places=12)

    def test_listwise_exclusion_manski_bounds_and_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "excl.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # 10 items: model_a has grader_error on q8, q9 (20% exclusion); model_b has 0 on q8, q9 and 1 on q0..q7
            # model_a has 1 on q0..q7 -> naive rates: A=100% (8/8), B=80% (8/10), but on shared q0..q7 both are 100%!
            for i in range(10):
                if i < 8:
                    rows.append({"model": "model_a", "item_id": f"q{i}", "score": 1, "status": "ok"})
                    rows.append({"model": "model_b", "item_id": f"q{i}", "score": 1, "status": "ok"})
                else:
                    rows.append({"model": "model_a", "item_id": f"q{i}", "score": None, "status": "grader_error"})
                    rows.append({"model": "model_b", "item_id": f"q{i}", "score": 0, "status": "ok"})
            _write_jsonl(path, rows)
            code, stdout, err = _run_cli(
                [
                    str(path),
                    "--status",
                    "status",
                    "--ok-status",
                    "ok",
                    "--exclude-status",
                    "grader_error",
                    "--bootstrap",
                    "0",
                    "--json",
                    str(json_out),
                ]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            pair = data["pairs"][0]
            self.assertEqual(pair["items"], 8)
            self.assertEqual(pair["excluded_listwise_items"], 2)
            self.assertAlmostEqual(pair["difference"]["estimate"], 0.0, places=12)
            # Sharp Manski bounds for model_b - model_a over 10 items:
            # On q0..q7: diff=0. On q8,q9: b=0, a in [0,1] -> b-a in [-1, 0].
            # So total diff in [-2/10, 0/10] = [-0.2, 0.0]!
            self.assertAlmostEqual(pair["manski_low"], -0.2, places=12)
            self.assertAlmostEqual(pair["manski_high"], 0.0, places=12)
            # Warnings for >2% exclusion and differential exclusion across models
            self.assertTrue(any("> 2%" in w for w in data["warnings"]))
            self.assertTrue(any("differ across models" in w for w in data["warnings"]))
            self.assertIn("Manski sensitivity bounds", stdout)


class TestBug3WilsonCI(unittest.TestCase):
    def test_wilson_ci_used_for_independent_k1_binary_rates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "wilson.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            for i in range(10):
                rows.append({"model": "m9", "item_id": f"q{i}", "score": 1 if i < 9 else 0})
                rows.append({"model": "m10", "item_id": f"q{i}", "score": 1})
            _write_jsonl(path, rows)
            code, stdout, err = _run_cli([str(path), "--bootstrap", "0", "--json", str(json_out)])
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            rates = {r["model"]: r for r in data["rates"]}
            self.assertEqual(rates["m9"]["rate"]["method"], "wilson")
            self.assertLessEqual(rates["m9"]["rate"]["high"], 1.0)
            self.assertEqual(rates["m10"]["rate"]["method"], "wilson")
            self.assertLess(rates["m10"]["rate"]["low"], 1.0)
            self.assertAlmostEqual(rates["m10"]["rate"]["high"], 1.0, places=12)
            # No leading '+' in per-model rate CI
            self.assertNotIn("[+", stdout.split("== Paired comparison")[0])


class TestBug4Duplicates(unittest.TestCase):
    def test_keep_first_allows_exact_rejects_conflicting_unless_explicit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            exact_path = Path(tmp) / "exact.jsonl"
            rows = [
                {"model": "a", "item_id": "q1", "score": 1},
                {"model": "a", "item_id": "q1", "score": 1},  # exact duplicate
                {"model": "a", "item_id": "q2", "score": 0},
                {"model": "b", "item_id": "q1", "score": 0},
                {"model": "b", "item_id": "q2", "score": 1},
            ]
            _write_jsonl(exact_path, rows)
            code, _, err = _run_cli([str(exact_path), "--on-duplicate", "keep-first", "--bootstrap", "0"])
            self.assertEqual(code, 0, err)

            conflict_path = Path(tmp) / "conflict.jsonl"
            rows[1] = {"model": "a", "item_id": "q1", "score": 0}  # conflicting score
            _write_jsonl(conflict_path, rows)
            code, _, err = _run_cli([str(conflict_path), "--on-duplicate", "keep-first", "--bootstrap", "0"])
            self.assertEqual(code, 2)
            self.assertIn("conflicting", err)

            json_out = Path(tmp) / "out.json"
            code, _, err = _run_cli(
                [str(conflict_path), "--on-duplicate", "keep-first", "--allow-conflicting-duplicates", "--bootstrap", "0", "--json", str(json_out)]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertTrue(any("--allow-conflicting-duplicates" in w for w in data["warnings"]))


class TestBug5NoiseSplit(unittest.TestCase):
    def test_noise_split_uses_identical_subset_and_exact_wording(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "noise.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # 6 items with K=2 where both models have identical item means (0.5 vs 0.5) -> total var on K>=2 is 0, prediction var > 0!
            for i in range(6):
                for s, val in ((0, 0), (1, 1)):
                    rows.append({"model": "a", "item_id": f"k2_{i}", "sample": s, "score": val})
                    rows.append({"model": "b", "item_id": f"k2_{i}", "sample": s, "score": val})
            # 4 extra items with K=1 and huge diff (+1 / -1) that MUST NOT pollute total_variance of the noise split!
            for i in range(4):
                rows.append({"model": "a", "item_id": f"k1_{i}", "sample": 0, "score": 0 if i < 2 else 1})
                rows.append({"model": "b", "item_id": f"k1_{i}", "sample": 0, "score": 1 if i < 2 else 0})
            _write_jsonl(path, rows)
            code, stdout, err = _run_cli([str(path), "--sample", "sample", "--bootstrap", "0", "--json", str(json_out)])
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            noise = data["pairs"][0]["noise"]
            self.assertEqual(noise["items_used"], 6)
            self.assertEqual(noise["shared_items"], 10)
            # On the 6 K>=2 items, every diff is 0.5 - 0.5 = 0.0 -> total_variance == 0.0 (not polluted by K=1 items!)
            self.assertAlmostEqual(noise["total_variance"], 0.0, places=12)
            self.assertGreater(noise["prediction_variance"], 0.0)
            self.assertLess(noise["data_variance"], 0.0)  # never silently clamped!
            self.assertIn("between-item data variance is unresolved at this sample size", stdout)
            self.assertTrue(any("noise split used 6 of 10" in w for w in data["warnings"]))


class TestBug6GuardrailsPassKTelemetry(unittest.TestCase):
    def test_small_c_warning_and_multipair_holm(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "three.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # 5 clusters (< 6) and 3 models -> 3 pairs
            for i in range(5):
                rows.append({"model": "m1", "item_id": f"q{i}", "score": 0.2 + 0.05 * i, "cluster": f"c{i}"})
                rows.append({"model": "m2", "item_id": f"q{i}", "score": 0.5 + 0.02 * i, "cluster": f"c{i}"})
                rows.append({"model": "m3", "item_id": f"q{i}", "score": 0.8 + 0.01 * i, "cluster": f"c{i}"})
            _write_jsonl(path, rows)
            code, stdout, err = _run_cli([str(path), "--cluster", "cluster", "--bootstrap", "0", "--json", str(json_out)])
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(len(data["pairs"]), 3)
            self.assertTrue(any("0.0625" in w and "< 6" in w for w in data["warnings"]))
            self.assertIn("SE unpaired, unclustered", stdout)
            for p in data["pairs"]:
                self.assertIn("se_unpaired_unclustered", p)
                self.assertNotIn("se_unpaired", p)
                self.assertIsNotNone(p["p_holm_across_pairs"])
                self.assertGreaterEqual(p["p_holm_across_pairs"], p["difference"]["p_value"])

    def test_malformed_csv_extra_columns_exits_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("model,item_id,score\na,q1,1,EXTRA_COL\nb,q1,0\n", encoding="utf-8")
            code, _, err = _run_cli([str(path), "--bootstrap", "0"])
            self.assertEqual(code, 2)
            self.assertIn("extra column", err)

    def test_extra_pairs_and_negative_bootstrap(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "extra.jsonl"
            json_out = Path(tmp) / "out.json"
            rows = [
                {"model": "a", "item_id": "q1", "sample": "0", "score": 1},
                {"model": "a", "item_id": "q1", "sample": "1", "score": 1},
                {"model": "a", "item_id": "q1", "sample": "2", "score": 0},  # n=3 > k=2
                {"model": "a", "item_id": "q2", "sample": "0", "score": 0},
                {"model": "a", "item_id": "q2", "sample": "1", "score": 1},
                {"model": "b", "item_id": "q1", "sample": "0", "score": 0},
                {"model": "b", "item_id": "q1", "sample": "1", "score": 1},
                {"model": "b", "item_id": "q2", "sample": "0", "score": 1},
                {"model": "b", "item_id": "q2", "sample": "1", "score": 1},
            ]
            _write_jsonl(path, rows)
            code, _, _ = _run_cli([str(path), "--sample", "sample", "--bootstrap", "-5"])
            self.assertEqual(code, 2)
            code, _, err = _run_cli(
                [str(path), "--sample", "sample", "--samples", "2", "--bootstrap", "0", "--json", str(json_out)]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(data["grain"]["extra_pairs"], [["a", "q1", 3]])
            self.assertTrue(any("more than the expected 2 samples" in w for w in data["warnings"]))

    def test_pass_k_nonbinary_threshold_and_telemetry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "passk.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # 6 items with 3 samples, plus 1 item with only 2 samples (n < k=3 -> excluded, NOT 0!)
            for i in range(6):
                for s in range(3):
                    rows.append(
                        {
                            "model": "base",
                            "item_id": f"q{i}",
                            "sample": s,
                            "score": 0.9 if s == 0 else 0.4,
                            "cost": 0.01 * (s + 1),
                            "latency": 100 + 10 * s,
                        }
                    )
                    rows.append(
                        {
                            "model": "cand",
                            "item_id": f"q{i}",
                            "sample": s,
                            "score": 0.9 if s < 2 else 0.4,
                            "cost": 0.02 * (s + 1),
                            "latency": 120 + 10 * s,
                        }
                    )
            for s in range(2):
                rows.append({"model": "base", "item_id": "q_short", "sample": s, "score": 0.9, "cost": 0.01, "latency": 100})
                rows.append({"model": "cand", "item_id": "q_short", "sample": s, "score": 0.9, "cost": 0.02, "latency": 120})
            _write_jsonl(path, rows)
            # Non-binary without --pass-threshold must fail with exit 2
            code, _, err = _run_cli([str(path), "--sample", "sample", "--pass-k", "3", "--bootstrap", "0"])
            self.assertEqual(code, 2)
            self.assertIn("--pass-threshold", err)
            # With --pass-threshold 0.8 + --cost + --latency
            code, stdout, err = _run_cli(
                [
                    str(path),
                    "--sample",
                    "sample",
                    "--pass-k",
                    "3",
                    "--pass-threshold",
                    "0.8",
                    "--cost",
                    "cost",
                    "--latency",
                    "latency",
                    "--bootstrap",
                    "0",
                    "--json",
                    str(json_out),
                ]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            rates = {r["model"]: r for r in data["rates"]}
            self.assertEqual(rates["base"]["pass_k"]["items_eligible"], 6)
            self.assertEqual(rates["base"]["pass_k"]["items_insufficient_n"], 1)
            # base has c=1 of n=3 -> pass@3 = 1.0, pass^3 = 0.0
            self.assertAlmostEqual(rates["base"]["pass_k"]["pass_at_k"]["estimate"], 1.0, places=12)
            self.assertAlmostEqual(rates["base"]["pass_k"]["pass_hat_k"]["estimate"], 0.0, places=12)
            self.assertIsNotNone(rates["base"]["cost"])
            self.assertIsNotNone(rates["base"]["latency"])
            self.assertIsNotNone(data["pairs"][0]["cost"])
            self.assertIsNotNone(data["pairs"][0]["latency"])
            self.assertIn("pass@3", stdout)
            self.assertIn("paired cost", stdout)
            self.assertIn("paired latency", stdout)

    def test_pass_k_all_insufficient_n_and_invalid_k(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "shortk.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            for i in range(6):
                for s in range(2):
                    rows.append({"model": "a", "item_id": f"q{i}", "sample": s, "score": 1})
                    rows.append({"model": "b", "item_id": f"q{i}", "sample": s, "score": 0})
            _write_jsonl(path, rows)
            code, _, _ = _run_cli([str(path), "--sample", "sample", "--pass-k", "0", "--bootstrap", "0"])
            self.assertEqual(code, 2)
            code, stdout, err = _run_cli([str(path), "--sample", "sample", "--pass-k", "4", "--bootstrap", "0", "--json", str(json_out)])
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            for r in data["rates"]:
                self.assertEqual(r["pass_k"]["items_eligible"], 0)
                self.assertEqual(r["pass_k"]["items_insufficient_n"], 6)
                self.assertIsNone(r["pass_k"]["pass_at_k"])
                self.assertIsNone(r["pass_k"]["pass_hat_k"])
            self.assertIsNone(data["pairs"][0]["pass_k"]["pass_at_k"])
            self.assertIn("no shared items with n >= 4", stdout)

    def test_partial_k_listwise_exclusion_and_consistent_system_fail_score(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "partial.jsonl"
            json_out = Path(tmp) / "out.json"
            rows: list[dict[str, object]] = []
            # 6 items, K=3. On q0, model a has 2 ok (1,1) + 1 grader_error; model b has 3 ok (1,0,0) -> mean 1/3.
            # On q1, model a has timeout with consistent score=0.
            for i in range(6):
                for s in range(3):
                    if i == 0 and s == 2:
                        rows.append({"model": "a", "item_id": "q0", "sample": s, "score": None, "status": "grader_error"})
                    elif i == 1 and s == 0:
                        rows.append({"model": "a", "item_id": "q1", "sample": s, "score": 0, "status": "timeout"})
                    else:
                        rows.append({"model": "a", "item_id": f"q{i}", "sample": s, "score": 1, "status": "ok"})
                    rows.append({"model": "b", "item_id": f"q{i}", "sample": s, "score": 1 if s == 0 else 0, "status": "ok"})
            _write_jsonl(path, rows)
            code, _, err = _run_cli(
                [
                    str(path),
                    "--sample",
                    "sample",
                    "--status",
                    "status",
                    "--ok-status",
                    "ok",
                    "--system-fail-status",
                    "timeout",
                    "--system-fail-score",
                    "0",
                    "--exclude-status",
                    "grader_error",
                    "--bootstrap",
                    "0",
                    "--json",
                    str(json_out),
                ]
            )
            self.assertEqual(code, 0, err)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            pair = data["pairs"][0]
            # q0 excluded listwise even though model a had 2 ok samples on q0!
            self.assertEqual(pair["items"], 5)
            self.assertEqual(pair["excluded_listwise_items"], 1)
            # On q0: a in [2/3, 3/3], b = 1/3 -> b-a in [-2/3, -1/3].
            # On q1: a = 2/3, b = 1/3 -> b-a = -1/3.
            # On q2..q5 (4 items): a = 1, b = 1/3 -> b-a = -2/3 each.
            expected_lo = (-2.0 / 3.0 + -1.0 / 3.0 + 4 * (-2.0 / 3.0)) / 6.0
            expected_hi = (-1.0 / 3.0 + -1.0 / 3.0 + 4 * (-2.0 / 3.0)) / 6.0
            self.assertAlmostEqual(pair["manski_low"], expected_lo, places=12)
            self.assertAlmostEqual(pair["manski_high"], expected_hi, places=12)

    def test_negative_telemetry_and_existing_json_refusal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "neg.jsonl"
            rows = [
                {"model": "a", "item_id": "q1", "score": 1, "cost": -0.01},
                {"model": "a", "item_id": "q2", "score": 0, "cost": 0.01},
                {"model": "b", "item_id": "q1", "score": 1, "cost": 0.01},
                {"model": "b", "item_id": "q2", "score": 1, "cost": 0.01},
            ]
            _write_jsonl(path, rows)
            code, _, err = _run_cli([str(path), "--cost", "cost", "--bootstrap", "0"])
            self.assertEqual(code, 2)
            self.assertIn("non-negative", err)

            ok_path = Path(tmp) / "ok.jsonl"
            rows[0]["cost"] = 0.01
            _write_jsonl(ok_path, rows)
            existing = Path(tmp) / "exists.json"
            existing.write_text("{}", encoding="utf-8")
            code, _, err = _run_cli([str(ok_path), "--bootstrap", "0", "--json", str(existing)])
            self.assertEqual(code, 2)
            self.assertIn("already exists", err)


if __name__ == "__main__":
    unittest.main()
