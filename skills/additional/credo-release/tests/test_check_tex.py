"""Stdlib unit tests for credo-release/scripts/check_tex.py."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_tex  # noqa: E402


class CheckTexExistingAndNewTests(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = check_tex.main(argv)
        return rc, buf.getvalue()

    def test_existing_checks_input_traversal_markers_and_log_scan(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "sec.tex").write_text(
                "\n".join(
                    [
                        r"\renewcommand{\todo}[1]{}",
                        r"This is the the doubled word.. and ?? check.",
                        r"% \section*{Acknowledgments}",
                        r"<<<<<<< HEAD",
                        r"Unresolved TODO item and \todo{fix me}.",
                    ]
                ),
                encoding="utf-8",
            )
            (t / "main.tex").write_text(
                "\n".join(
                    [
                        r"\title{Synthetic Release Check}",
                        r"\begin{abstract}Clean \textbf{macro} check.\end{abstract}",
                        r"\input{sec}",
                    ]
                ),
                encoding="utf-8",
            )
            (t / "main.log").write_text(
                "\n".join(
                    [
                        "Package: infwarerr 2019/12/03 Providing info/warning/error messages",
                        "! Undefined control sequence.",
                        "LaTeX Warning: Reference `fig:missing' on page 2 undefined on input line 12.",
                        "LaTeX Warning: Overfull \\hbox (4.2pt too wide) in paragraph at lines 20--22",
                    ]
                ),
                encoding="utf-8",
            )
            rc, out = self._run_cli([str(t / "main.tex"), "--log", str(t / "main.log")])
            self.assertEqual(rc, 1)
            self.assertIn("title: Synthetic Release Check", out)
            self.assertIn("merge-conflict marker", out)
            self.assertIn("TODO/FIXME/XXX text", out)
            self.assertIn("author note macro (\\todo)", out)
            self.assertIn("doubled word: the the", out)
            self.assertIn("'..' that is not an ellipsis", out)
            self.assertIn("'??' (unresolved reference?)", out)
            self.assertIn("acknowledgments section appears commented out", out)
            self.assertIn("abstract (macros: \\textbf)", out)
            self.assertIn("error\t" + str(t / "main.log") + ":2\tbuild log: ! Undefined control sequence.", out)
            self.assertIn("error\t" + str(t / "main.log") + ":3\tbuild log: LaTeX Warning: Reference", out)
            self.assertIn("warning\t" + str(t / "main.log") + ":4\tbuild log: LaTeX Warning: Overfull", out)
            self.assertNotIn("infwarerr", out)

    def test_float_label_graphics_placeholders_and_template_hacks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "helpers.tex").write_text(
                "\n".join(
                    [
                        r"\newcommand{\figplaceholder}[2]{}",
                        r"\newcommand{\FigPlan}[1]{}",
                    ]
                ),
                encoding="utf-8",
            )
            (t / "main.tex").write_text(
                "\n".join(
                    [
                        r"\input{helpers}",
                        r"\renewcommand{\baselinestretch}{0.95}",
                        r"\vspace{-6pt}",
                        r"\vspace{4pt}",
                        r"See Figure~\ref{fig:ok} and Table~\cref{tab:dup}.",
                        r"\begin{figure}",
                        r"\includegraphics[width=\linewidth]{figs/latency_plot.pdf}",
                        r"\caption{Referenced vector plot.}\label{fig:ok}",
                        r"\end{figure}",
                        r"\begin{figure}",
                        r"\includegraphics[width=12cm]{figs/ablation_chart.png}",
                        r"\includegraphics[width=\linewidth]{figs/campus_photo.jpg}",
                        r"\end{figure}",
                        r"\begin{table}",
                        r"\caption{Unreferenced table.}\label{tab:orphan}",
                        r"\end{table}",
                        r"\begin{table}",
                        r"\caption{First duplicate.}\label{tab:dup}",
                        r"\end{table}",
                        r"\begin{table}",
                        r"\caption{Second duplicate.}\label{tab:dup}",
                        r"\end{table}",
                        r"\figplaceholder{\linewidth}{2in}",
                        r"\FigPlan{Draw throughput comparison}",
                    ]
                ),
                encoding="utf-8",
            )
            rc, out = self._run_cli([str(t / "main.tex")])
            self.assertEqual(rc, 1)
            self.assertIn("duplicate \\label{tab:dup}", out)
            self.assertIn("figure environment missing \\caption", out)
            self.assertIn("figure environment missing \\label", out)
            self.assertIn("unreferenced table label: tab:orphan", out)
            self.assertNotIn("unreferenced figure label: fig:ok", out)
            self.assertIn("absolute \\includegraphics dimension 'width=12cm'", out)
            self.assertIn("raster plot-like image 'figs/ablation_chart.png'", out)
            self.assertNotIn("campus_photo.jpg", out)
            self.assertIn("leftover figure placeholder macro", out)
            self.assertIn("template hack: negative \\vspace", out)
            self.assertIn("template hack: \\baselinestretch", out)
            # Macro definitions in helpers.tex must not trigger placeholder error.
            self.assertNotIn("helpers.tex", out)

    def test_bib_checks_missing_duplicate_unused_and_arxiv_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "refs.bib").write_text(
                "\n".join(
                    [
                        "@inproceedings{pub2024,",
                        "  title={Published Paper},",
                        "  booktitle={Proceedings of IEEE S\\&P},",
                        "  year={2024}",
                        "}",
                        "@article{preprint2025,",
                        "  title={Preprint Only},",
                        "  journal={arXiv preprint arXiv:2501.00001},",
                        "  eprint={2501.00001},",
                        "  year={2025}",
                        "}",
                        "@inproceedings{pub2024,",
                        "  title={Duplicate Key},",
                        "  booktitle={CCS},",
                        "  year={2024}",
                        "}",
                        "@article{unused2023,",
                        "  title={Never Cited},",
                        "  journal={JMLR},",
                        "  year={2023}",
                        "}",
                    ]
                ),
                encoding="utf-8",
            )
            (t / "main.tex").write_text(
                r"We build on \citep{pub2024, preprint2025} and compare against \cite{missing2026}.",
                encoding="utf-8",
            )
            rc, out = self._run_cli([str(t / "main.tex"), "--bib", str(t / "refs.bib")])
            self.assertEqual(rc, 1)
            self.assertIn("duplicate bib key 'pub2024'", out)
            self.assertIn("cited key missing from .bib: missing2026", out)
            self.assertIn("unused .bib entry: unused2023", out)
            self.assertIn("arXiv-only bib entry 'preprint2025'", out)
            self.assertNotIn("arXiv-only bib entry 'pub2024'", out)

    def test_hardened_blind_and_forbid_patterns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "main.tex").write_text(
                "\n".join(
                    [
                        r"By Alice Researcher at Synthetic Lab.",
                        r"Code: https://github.com/alice-lab/project and https://huggingface.co/alice-lab/model",
                        r"Mirror: https://gitlab.com/alice-lab/mirror",
                        r"Local trace at /Users/alice/exp/run.json and /home/alice/data and /tmp/out.log",
                        r"\thanks{Funded by Grant No. 98765.}",
                        r"\acks{We thank reviewers.}",
                        r"We evaluate SecretCodename on five benchmarks.",
                    ]
                ),
                encoding="utf-8",
            )
            rc, out = self._run_cli(
                [
                    str(t / "main.tex"),
                    "--blind",
                    "--author",
                    "Alice Researcher",
                    "--forbid",
                    "SecretCodename",
                    "--forbid",
                    "Synthetic Lab",
                ]
            )
            self.assertEqual(rc, 1)
            self.assertIn("author name present in blind submission: Alice Researcher", out)
            self.assertIn("non-anonymous repository URL in blind submission", out)
            self.assertIn("local filesystem path present in blind submission", out)
            self.assertIn("active uncommented acknowledgments/\\thanks in blind submission", out)
            self.assertIn("active grant/funding statement in blind submission", out)
            self.assertIn("forbidden pattern matched: SecretCodename", out)
            self.assertIn("forbidden pattern matched: Synthetic Lab", out)

    def test_pdf_parsers_and_missing_binaries_graceful_info(self) -> None:
        # 1. Pure parser tests (no external binaries required)
        self.assertEqual(check_tex.parse_pdfinfo_output("Title: Paper\nPages:          14\n"), 14)
        sample_bad_fonts = "\n".join(
            [
                "name                                 type              encoding         emb sub uni object ID",
                "------------------------------------ ----------------- ---------------- --- --- --- ---------",
                "ABCDEF+STIXTwoText-Regular           TrueType          WinAnsi          yes yes yes      8  0",
                "[none]                               Type 3            Custom           yes no  no      15  0",
                "Helvetica                            Type 1            Standard         no  no  no      21  0",
            ]
        )
        parsed = check_tex.parse_pdffonts_output(sample_bad_fonts)
        self.assertEqual(len(parsed), 3)
        self.assertEqual(parsed[1], ("[none]", "Type 3", "yes"))
        self.assertEqual(parsed[2], ("Helvetica", "Type 1", "no"))

        # 2. Missing pdfinfo/pdffonts must emit graceful info skip notices and never false PASS.
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "main.tex").write_text(r"\title{Clean Paper}", encoding="utf-8")
            (t / "main.pdf").write_bytes(b"%PDF-1.4\n")
            with mock.patch("check_tex.shutil.which", return_value=None):
                rc, out = self._run_cli([str(t / "main.tex"), "--pdf", str(t / "main.pdf")])
            self.assertEqual(rc, 0)
            self.assertIn("pdfinfo not found on PATH; physical page count check skipped", out)
            self.assertIn("pdffonts not found on PATH; font embedding and Type 3 check skipped", out)

        # 3. Simulated pdffonts Type 3 & unembedded font triggers exit 1.
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "main.tex").write_text(r"\title{Font Check}", encoding="utf-8")
            (t / "main.pdf").write_bytes(b"%PDF-1.4\n")

            def fake_run(cmd: list[str], **_kw: object) -> mock.MagicMock:
                res = mock.MagicMock(returncode=0, stderr="")
                res.stdout = "Pages: 9\n" if "pdfinfo" in cmd[0] else sample_bad_fonts
                return res

            with (
                mock.patch("check_tex.shutil.which", side_effect=lambda name: f"/usr/bin/{name}"),
                mock.patch("check_tex.subprocess.run", side_effect=fake_run),
            ):
                rc, out = self._run_cli([str(t / "main.tex"), "--pdf", str(t / "main.pdf")])
            self.assertEqual(rc, 1)
            self.assertIn("pdfinfo: 9 physical page(s)", out)
            self.assertIn("PDF contains Type 3 font: [none]", out)
            self.assertIn("PDF contains unembedded font: Helvetica (Type 1)", out)

    def test_clean_paper_and_blind_without_author_exit_zero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "refs.bib").write_text(
                "@inproceedings{smith2024,\n  title={Clean Ref},\n  booktitle={NeurIPS},\n  year={2024}\n}\n",
                encoding="utf-8",
            )
            (t / "main.tex").write_text(
                "\n".join(
                    [
                        r"\title{Clean Anonymous Paper}",
                        r"\begin{abstract}Plain abstract without macros.\end{abstract}",
                        r"Prior work~\cite{smith2024} motivates Figure~\ref{fig:main}.",
                        r"\begin{figure}",
                        r"\includegraphics[width=\linewidth]{figs/main_results.pdf}",
                        r"\caption{Main results across seeds.}\label{fig:main}",
                        r"\end{figure}",
                    ]
                ),
                encoding="utf-8",
            )
            rc, out = self._run_cli([str(t / "main.tex"), "--blind", "--bib", str(t / "refs.bib")])
            self.assertEqual(rc, 0, f"clean paper should exit 0:\n{out}")
            self.assertIn("0 error(s), 0 warning(s)", out)
            self.assertIn("--blind run without --author", out)


if __name__ == "__main__":
    unittest.main()
