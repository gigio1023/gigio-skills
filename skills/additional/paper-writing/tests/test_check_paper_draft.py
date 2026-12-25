"""Stdlib unit tests for paper-writing/scripts/check_paper_draft.py."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_paper_draft as cpd  # noqa: E402


class CheckPaperDraftTests(unittest.TestCase):
    def _run(self, filename: str, content: str) -> tuple[int, list[cpd.Finding]]:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / filename
            p.write_text(content, encoding="utf-8")
            findings = cpd.check_file(p)
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = cpd.main([str(p)])
            return rc, findings

    def test_errors_catch_workflow_leaks_overclaims_cliches_although_but_and_intro_paragraph(self) -> None:
        tex = r"""
\begin{abstract}
\paragraph{Overview.} In the realm of safety, this proves our filter completely solves jailbreaks.
\end{abstract}
\section{Introduction}
[intro.move1] Large models has attracted increasing attention recently.
Based on the supplied results, we delve into a myriad of simple yet effective ideas.
Although our method reduces latency, but memory increases slightly.
As requested, our system truly understands user intent and is provably secure.
Extensive experiments demonstrate the effectiveness of our design.
\paragraph{Contributions.} We list them here.
\section{Method}
\paragraph{Sampling step.} A run-in paragraph in Method is allowed.
"""
        rc, findings = self._run("draft.tex", tex)
        self.assertEqual(rc, 1)
        errors = [f for f in findings if f.severity == "ERROR"]
        codes = {f.code for f in errors}
        self.assertIn("workflow_leak", codes)
        self.assertIn("suitcase_overclaim", codes)
        self.assertIn("boilerplate_cliche", codes)
        self.assertIn("although_but", codes)
        self.assertIn("runin_paragraph_intro", codes)
        # Only Abstract and Introduction \paragraph{} should trigger; Method's \paragraph{} must not.
        para_errors = [f for f in errors if f.code == "runin_paragraph_intro"]
        self.assertEqual(len(para_errors), 2)
        self.assertTrue(all("Method" not in f.message for f in para_errors))

    def test_warnings_and_exit_zero_for_prose_drag_and_research_theater(self) -> None:
        md = """
# Evaluation

Table 1 shows accuracy across five datasets.
Moreover, our guardrail blocks static jailbreaks on AdvBench, thereby achieving 94% precision.
Furthermore, our filter lowers attack success rate on GCG prompts, demonstrating strong filtering.
Additionally, we score outputs using an LLM-as-a-judge pipeline, highlighting clear gains.
We evaluate three baselines—each using matched budgets—and observe steady gains: latency stays low.
Another sentence—with an em-dash—keeps structure explicit: variance remains small.
"""
        rc, findings = self._run("eval.md", md)
        self.assertEqual(rc, 0, f"warnings must not exit 1: {findings}")
        warn_codes = {f.code for f in findings if f.severity == "WARNING"}
        self.assertIn("table_as_subject", warn_codes)
        self.assertIn("participial_tails", warn_codes)
        self.assertIn("connector_density", warn_codes)
        self.assertIn("colon_dash_density", warn_codes)
        self.assertIn("missing_adaptive_attack", warn_codes)
        self.assertIn("missing_judge_human_agreement", warn_codes)

    def test_defense_with_adaptive_attack_and_judge_with_human_agreement_do_not_warn(self) -> None:
        md = """
# Evaluation

Our guardrail reduces static GCG attack success rate from 64% to 6% on AdvBench (n=200).
Under an adaptive attack tailored to the detector gradient, attack success rises to 28%.
An LLM-as-a-judge scores 500 pairs; human agreement on a 100-item audit reaches Cohen's kappa 0.81.
Latency overhead stays below 12 ms per request under matched GPU hardware.
"""
        rc, findings = self._run("clean_eval.md", md)
        self.assertEqual(rc, 0)
        warn_codes = {f.code for f in findings if f.severity == "WARNING"}
        self.assertNotIn("missing_adaptive_attack", warn_codes)
        self.assertNotIn("missing_judge_human_agreement", warn_codes)

    def test_notes_for_markers_and_audit_triggers_exit_zero(self) -> None:
        tex = r"""
\newcommand{\FigPlan}[1]{}
\section{Method}
We propose the first novel mechanism that significantly reduces tail latency.
% TODO inside a comment should be ignored
We leave calibration details as TODO and insert \FigPlan{Latency scaling plot}.
"""
        rc, findings = self._run("method.tex", tex)
        self.assertEqual(rc, 0)
        notes = [f for f in findings if f.severity == "NOTE"]
        note_codes = {f.code for f in notes}
        self.assertIn("open_marker", note_codes)
        self.assertIn("claim_audit_trigger", note_codes)
        # Macro definition line must not count as an open marker.
        marker_locs = [f.location for f in notes if f.code == "open_marker"]
        self.assertFalse(any(loc.endswith(":2") for loc in marker_locs))
        self.assertFalse(any(loc.endswith(":5") for loc in marker_locs))

    def test_legitimate_scope_qualifiers_and_em_dashes_never_exit_one(self) -> None:
        md = """
# Limitations and Scope

Under our black-box threat model—limited to 1,000 queries per target—the filter cuts static bypasses by 41% in one run (n=300).
We do not evaluate multi-turn agentic sessions, and performance drops by 3.2 points on out-of-domain code prompts.
These bounds reflect the tested English benchmark—generalization to non-English inputs remains untested.
Where deterministic parsing fails, the harness rejects the payload rather than the language model.
"""
        rc, findings = self._run("scope.md", md)
        self.assertEqual(rc, 0, f"legitimate scope qualifiers and em-dashes must exit 0: {findings}")
        self.assertEqual([f for f in findings if f.severity == "ERROR"], [])

    def test_markdown_code_fences_are_ignored(self) -> None:
        md = """
# Draft Notes

```
as requested, this proves we delve into a myriad of simple yet effective ideas.
```

Our ablation isolates the routing gate under a matched 8-GPU training budget.
"""
        rc, findings = self._run("fenced.md", md)
        self.assertEqual(rc, 0)
        self.assertEqual([f for f in findings if f.severity == "ERROR"], [])


if __name__ == "__main__":
    unittest.main()
