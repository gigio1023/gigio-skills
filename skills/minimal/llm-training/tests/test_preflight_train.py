#!/usr/bin/env python3
"""Contract tests for llm-training/scripts/preflight_train.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "preflight_train.py"


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False)


class PreflightTrainTests(unittest.TestCase):
    def test_clean_data_passes_and_detects_no_overlap(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tr = Path(td) / "train.jsonl"
            ev = Path(td) / "eval.jsonl"
            tr.write_text(
                json.dumps(
                    {
                        "source_id": "doc-a",
                        "messages": [
                            {"role": "user", "content": "Explain how FSDP2 shards model parameters cleanly."},
                            {"role": "assistant", "content": "FSDP2 uses DTensor to shard each parameter per rank."},
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            ev.write_text(
                json.dumps(
                    {
                        "source_id": "doc-b",
                        "messages": [
                            {"role": "user", "content": "How does adaptive attack evaluation test robustness?"},
                            {"role": "assistant", "content": "It optimizes against the exact deployed defense."},
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            res = _run("check-data", "--train", str(tr), "--eval", str(ev), "--group-key", "source_id", "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["overall"], "PASS")

    def test_catches_double_template_zero_assistant_pad_eos_and_overlap(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tr = Path(td) / "train.jsonl"
            ev = Path(td) / "eval.jsonl"
            shared_sentence = "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda"
            tr.write_text(
                "\n".join(
                    [
                        json.dumps({"source_id": "g1", "text": f"<|im_start|><|im_start|> {shared_sentence}", "labels": [-100, -100]}),
                        json.dumps({"source_id": "g2", "text": "clean row", "labels": [-100, 12, 34]}),
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            ev.write_text(json.dumps({"source_id": "g1", "text": shared_sentence}) + "\n", encoding="utf-8")
            res = _run(
                "check-data",
                "--train",
                str(tr),
                "--eval",
                str(ev),
                "--group-key",
                "source_id",
                "--ngram",
                "8",
                "--pad-token-id",
                "2",
                "--eos-token-id",
                "2",
                "--json",
            )
            self.assertEqual(res.returncode, 1)
            checks = {c["name"]: c["status"] for c in json.loads(res.stdout)["checks"]}
            self.assertEqual(checks["double_templating"], "FAIL")
            self.assertEqual(checks["assistant_supervision"], "FAIL")
            self.assertEqual(checks["pad_eos_collision"], "FAIL")
            self.assertEqual(checks["train_eval_decontamination"], "FAIL")
            self.assertEqual(checks["source_group_disjointness"], "FAIL")

    def test_check_node_warns_on_remove_ipc_and_reports_not_run_without_gpu(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            logind = Path(td) / "logind.conf"
            logind.write_text("[Login]\nRemoveIPC=yes\n", encoding="utf-8")
            res = _run("check-node", "--checkpoint-dir", td, "--min-disk-gib", "0.01", "--logind-conf", str(logind), "--json")
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            checks = {c["name"]: c["status"] for c in json.loads(res.stdout)["checks"]}
            self.assertEqual(checks["systemd_remove_ipc"], "WARN")
            self.assertEqual(checks["disk_checkpoint_dir"], "PASS")

    def test_check_gpu_never_returns_pass_without_cuda(self) -> None:
        res = _run("check-gpu", "--json")
        payload = json.loads(res.stdout)
        # On a Mac laptop without CUDA, status must be NOT_RUN (never PASS).
        if payload["checks"][0]["name"] == "gpu_probe":
            self.assertEqual(payload["overall"], "NOT_RUN")
            self.assertEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
