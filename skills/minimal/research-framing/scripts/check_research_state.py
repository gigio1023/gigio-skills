#!/usr/bin/env python3
"""Deterministic pre-flight linter for Living STATE.md cards and research drafts.

Modes:
1. Default (STATE.md mode): verifies a 1-screen Living State Card (<= 60 lines)
   contains explicit Mode, Hypothesis/Rival, Verified belief, Highest-VOI test,
   Kill criteria, and Ready-to-Resume pointer.
2. --draft mode: flags Research Theater signals, Lipton/Steinhardt suitcase words
   without nearby operationalization, uncalibrated LLM-as-a-judge claims, and
   non-adaptive security defense claims in a paper or report draft.

Exit 0 on clean pass, 1 on findings, 2 on usage/IO error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MAX_STATE_LINES = 60

STATE_REQUIRED: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("mode (Explore/Speed-1/Speed-2/Confirm)", re.compile(r"\b(mode|모드)\b.*(explore|speed-?1|speed-?2|confirm|harden|de-?risk|filing|share)", re.I)),
    ("hypothesis or rival", re.compile(r"(hypothesis|hypotheses|rival|가설|경쟁\s*가설)", re.I)),
    ("verified belief", re.compile(r"(verified|현재\s*검증된\s*믿음|검증된\s*믿음|current\s*belief)", re.I)),
    ("highest-VOI next test", re.compile(r"(voi|cheapest.*test|next.*test|판별\s*실험|다음.*실험)", re.I)),
    ("kill or pivot criteria", re.compile(r"(kill|pivot|stop\s*(rule|criteria)|중단\s*기준|기각\s*기준)", re.I)),
    ("ready-to-resume pointer", re.compile(r"(ready-to-resume|resume|재개\s*포인터)", re.I)),
)

SUITCASE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("overclaim 'provably secure'", re.compile(r"\bprovably\s+secure\b", re.I)),
    ("overclaim 'solves <problem>'", re.compile(r"\b(completely|fully)?\s*solves\s+(prompt\s+injection|jailbreak|alignment|hallucination|security)\b", re.I)),
    ("anthropomorphic suitcase claim", re.compile(r"\btruly\s+(understands|reasons|thinks)\b", re.I)),
)

THEATER_CHECKS: tuple[tuple[str, re.Pattern[str], re.Pattern[str]], ...] = (
    (
        "LLM-as-a-judge mentioned without human agreement/calibration or null-model check",
        re.compile(r"\bllm[- ]as[- ]a[- ]judge\b", re.I),
        re.compile(r"(human\s+(agreement|label|annotation|validation)|kappa|cohen|false\s+pass|null\s+model|calibrat|인간\s*(일치|검증|라벨))", re.I),
    ),
    (
        "security/jailbreak defense evaluated on static benchmark without adaptive attack",
        re.compile(r"\b(advbench|harmbench|jailbreakbench|gcg|autodan)\b.*\b(defense|robust|protect|mitigat|guardrail)\b|\b(defense|robust|protect|mitigat|guardrail)\b.*\b(advbench|harmbench|jailbreakbench|gcg|autodan)\b", re.I),
        re.compile(r"\b(adaptive\s+attack|adaptive\s+adversar|bpda|eot|attack\s+unit\s+test|적응형\s*공격)\b", re.I),
    ),
    (
        "paper draft cites 100+ surveyed papers with zero empirical runs/data",
        re.compile(r"((?:2\d\d|3\d\d|[4-9]\d\d)\s*(?:편|papers?).*(?:0\s*건|0\s*회|zero\s+experiments?))|((?:0\s*건|0\s*회|zero\s+experiments?).*(?:2\d\d|3\d\d|[4-9]\d\d)\s*(?:편|papers?))", re.I | re.S),
        re.compile(r"__NEVER_MATCH__"),
    ),
)


def check_state_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    findings: list[str] = []
    if len(lines) > MAX_STATE_LINES:
        findings.append(f"{path.name}: {len(lines)} lines exceeds 1-screen cap ({MAX_STATE_LINES} lines); archive old entries to docs/decisions.md")
    for label, pattern in STATE_REQUIRED:
        if not pattern.search(text):
            findings.append(f"{path.name}: missing required Living State field: {label}")
    if re.search(r"\b(Arm\s*[AB12]|c[1-9]\b|B[1-9]\b)", text):
        findings.append(f"{path.name}: opaque internal alias detected; name concrete conditions instead")
    return findings


def check_draft_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    findings: list[str] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for label, pattern in SUITCASE_PATTERNS:
            if pattern.search(line):
                findings.append(f"{path.name}:{line_no}: {label}: {line.strip()[:90]}")
    for label, trigger_re, guard_re in THEATER_CHECKS:
        if trigger_re.search(text) and not guard_re.search(text):
            findings.append(f"{path.name}: {label}")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a Living STATE.md card or research draft for research-theater defects.")
    parser.add_argument("path", type=Path, help="Path to STATE.md or draft Markdown file.")
    parser.add_argument("--draft", action="store_true", help="Run draft audit (suitcase words, uncalibrated judge, non-adaptive defense, theater signals).")
    args = parser.parse_args(argv)

    if not args.path.is_file():
        print(f"ERROR: file not found: {args.path}", file=sys.stderr)
        return 2

    findings = check_draft_file(args.path) if args.draft else check_state_file(args.path)
    if findings:
        for item in findings:
            print(f"FINDING: {item}", file=sys.stderr)
        return 1
    mode = "draft" if args.draft else "state"
    print(f"OK: {args.path.name} passed {mode} check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
