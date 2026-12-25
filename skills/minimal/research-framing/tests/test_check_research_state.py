#!/usr/bin/env python3
"""Unit tests for check_research_state.py."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_research_state.py"


class CheckResearchStateTests(unittest.TestCase):
    def _run(self, content: str, extra: list[str] | None = None) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "doc.md"
            p.write_text(content, encoding="utf-8")
            cmd = [sys.executable, str(SCRIPT), *(extra or []), str(p)]
            return subprocess.run(cmd, capture_output=True, text=True, check=False)

    def test_valid_state_card_passes(self) -> None:
        doc = """# Track — Living State
- Mode: Speed-1 (Explore)
- Hypothesis & Rival: H1 cache suffix leaks secret vs H2 zero-input artifact
- Verified Belief: 90.6% recovery on Qwen3-8B synthetic PINs
- Highest-VOI Next Test: test eviction recompute on SGLang
- Kill Criteria: stop if adaptive attack < 5% under 10x budget
- Ready-to-Resume: run scripts/probe.py
"""
        res = self._run(doc)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_bloated_or_incomplete_state_fails(self) -> None:
        doc = "# Track\n" + "\n".join(f"- line {i}" for i in range(65))
        res = self._run(doc)
        self.assertEqual(res.returncode, 1)
        self.assertIn("exceeds 1-screen cap", res.stderr)
        self.assertIn("kill or pivot criteria", res.stderr)

    def test_draft_flags_non_adaptive_and_uncalibrated_judge(self) -> None:
        doc = """# Draft
Our defense is provably secure and solves prompt injection on AdvBench with 99% robustness.
We score responses with LLM-as-a-judge across 200 samples.
"""
        res = self._run(doc, ["--draft"])
        self.assertEqual(res.returncode, 1)
        self.assertIn("provably secure", res.stderr)
        self.assertIn("solves", res.stderr)
        self.assertIn("LLM-as-a-judge", res.stderr)
        self.assertIn("adaptive attack", res.stderr)

    def test_draft_passes_when_calibrated_and_adaptive(self) -> None:
        doc = """# Draft
We evaluate the defense against AdvBench and custom adaptive attacks (BPDA and RL search) under a stated threat model.
We calibrate our LLM-as-a-judge against independent human validation on 200 held-out items and a null model check.
"""
        res = self._run(doc, ["--draft"])
        self.assertEqual(res.returncode, 0, res.stderr)


if __name__ == "__main__":
    unittest.main()
