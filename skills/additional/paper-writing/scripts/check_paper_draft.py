#!/usr/bin/env python3
"""Mechanical draft linter for academic papers (.tex and .md).

Checks a manuscript or section draft for workflow residue, suitcase overclaims,
boilerplate clichés, structural drag, and research-theater signals without
imposing arbitrary dash bans or penalizing legitimate scope qualifiers.

Output format: ``SEVERITY<TAB>file:line<TAB>code<TAB>message`` plus a summary line.
Exit codes: 1 if any ERROR was found, 0 otherwise, 2 on invalid usage.
Python 3.10+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SKIP_TEX_ENVS = frozenset(
    {
        "verbatim",
        "lstlisting",
        "minted",
        "equation",
        "equation*",
        "align",
        "align*",
        "gather",
        "gather*",
        "multline",
        "multline*",
        "tabular",
        "tabular*",
        "tabularx",
        "tikzpicture",
        "algorithm",
        "algorithmic",
        "thebibliography",
    }
)

# --- ERROR patterns ---
WORKFLOW_LEAK_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bsupplied results\b", re.I), "workflow residue: 'supplied results'"),
    (re.compile(r"\bas requested\b", re.I), "workflow residue: 'as requested'"),
    (re.compile(r"\bbased on the provided\b", re.I), "workflow residue: 'based on the provided'"),
    (re.compile(r"\bin this updated draft\b", re.I), "workflow residue: 'in this updated draft'"),
    (
        re.compile(r"\[(?:intro|abstract|related|method|eval|experiments|threat|conclusion)\.[A-Za-z0-9_.-]+\]", re.I),
        "workflow move tag left in prose",
    ),
]

SUITCASE_OVERCLAIM_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bthis proves\b", re.I), "suitcase overclaim: 'this proves' (use earned evidence verb)"),
    (re.compile(r"\bprovably secure\b", re.I), "suitcase overclaim: 'provably secure' (state exact assumption/model)"),
    (re.compile(r"\bcompletely solves?\b", re.I), "suitcase overclaim: 'completely solves'"),
    (re.compile(r"\btruly understands?\b", re.I), "suitcase overclaim: 'truly understands'"),
]

BOILERPLATE_CLICHE_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\b(?:has|have)\s+attracted\s+increasing\s+attention\b", re.I), "boilerplate cliché: 'has attracted increasing attention'"),
    (re.compile(r"\bdelv(?:e|es|ing)\s+into\b", re.I), "boilerplate cliché: 'delve into'"),
    (re.compile(r"\bin\s+the\s+realm\s+of\b", re.I), "boilerplate cliché: 'in the realm of'"),
    (re.compile(r"\ba\s+myriad\s+of\b", re.I), "boilerplate cliché: 'a myriad of'"),
    (re.compile(r"\bsimple\s+yet\s+effective\b", re.I), "boilerplate cliché: 'simple yet effective'"),
    (
        re.compile(r"\bextensive\s+experiments\s+(?:demonstrate|show)\s+the\s+effectiveness\b", re.I),
        "boilerplate cliché: 'extensive experiments demonstrate the effectiveness'",
    ),
]

ALTHOUGH_BUT_RE = re.compile(r"\balthough\b[^.!?;]{1,220}\bbut\b", re.I)
TEX_PARAGRAPH_RE = re.compile(r"\\paragraph\*?\s*\{")

# --- WARNING patterns ---
TABLE_SUBJECT_RE = re.compile(
    r"^(?:Table|Tables|Figure|Figures|Fig\.?|Figs\.?)\s+(?:~?\\(?:[Cc]?ref|autoref|eqref)\{[^}]+\}|\d+[A-Za-z]?)\s+"
    r"(?:shows?|reports?|presents?|displays?|illustrates?|summarizes?)\b"
)

PARTICIPIAL_TAIL_RE = re.compile(
    r",\s+(?:thereby\s+|thus\s+|effectively\s+)?(?:demonstrating|showing|achieving|highlighting|"
    r"enabling|improving|leading|resulting|suggesting|revealing|confirming|yielding|ensuring|"
    r"allowing|providing|offering|making|underscoring|validating)\b[^.!?]*[.!?]?$",
    re.I,
)

CONNECTOR_START_RE = re.compile(
    r"^(?:Moreover|Furthermore|Additionally|In addition|Besides|Notably|Importantly|Significantly),\s+"
)

# Prose colons (exclude LaTeX labels like tab:x, URLs, times, numeric ratios) and prose dashes (em/en/spaced).
PROSE_DASH_RE = re.compile(r"—|---|(?<=\s)--(?=\s)|(?<=\s)-(?=\s)|(?<=[A-Za-z])--(?=[A-Za-z])")
PROSE_COLON_RE = re.compile(r"(?<!\d):(?=\s|$)")

# Research-theater document signals
DEFENSE_SIGNAL_RE = re.compile(
    r"\b(?:defense|defend(?:ing|s)?|guardrail|mitigation|safety\s+filter|detector|firewall|shield)\b", re.I
)
STATIC_ATTACK_SIGNAL_RE = re.compile(
    r"\b(?:jailbreak(?:s|ing)?|advbench|harmbench|gcg|static\s+attack|adversarial\s+prompt(?:s)?|"
    r"attack\s+success\s+rate|\basr\b)\b",
    re.I,
)
ADAPTIVE_ATTACK_SIGNAL_RE = re.compile(
    r"\b(?:adaptive\s+attack(?:s|er)?|adaptive\s+adversar(?:y|ies)|adaptive\s+eval(?:uation)?|"
    r"defense-aware|white-box\s+adaptive|end-to-end\s+adaptive|bpda|eot\b)\b",
    re.I,
)
LLM_JUDGE_SIGNAL_RE = re.compile(
    r"\b(?:llm-as-a-judge|llm\s+judge|gpt-4\s+judge|model(?:-based)?\s+judge|automated\s+judge|llm\s+evaluator)\b",
    re.I,
)
HUMAN_AGREEMENT_SIGNAL_RE = re.compile(
    r"\b(?:human\s+agreement|human\s+validation|human\s+eval(?:uation)?|human\s+annotat(?:or|ion)|"
    r"inter-annotator|inter-rater|cohen(?:'s)?\s+kappa|fleiss|krippendorff|human\s+correlation|human\s+judge)\b",
    re.I,
)

# --- NOTE patterns ---
MARKER_DEFINITION_RE = re.compile(
    r"\\(?:(?:(?:re)?new|provide)command\*?\s*\{?\s*|def\s*)\\(?:todo|fixme|FigPlan|figplaceholder)\b"
)
OPEN_MARKER_RE = re.compile(r"\b(?:TODO|FIXME|XXX)\b|\\(?:todo|fixme|FigPlan|figplaceholder)\b")
AUDIT_TRIGGER_RE = re.compile(
    r"\b(first|novel|sota|state[- ]of[- ]the[- ]art|all|every|guarantee(?:s|d)?|significantly|eliminates?)\b",
    re.I,
)

ABBREV_RE = re.compile(r"\b(?:Fig|Figs|Tab|Tabs|Sec|Secs|Eq|Eqs|Ref|Refs|Prof|Dr|Mr|Ms|vs|cf|etc|al|e\.g|i\.e)\.$")


@dataclass(frozen=True)
class Finding:
    severity: str  # ERROR, WARNING, NOTE
    location: str
    code: str
    message: str


def strip_tex_comment(line: str) -> str:
    out: list[str] = []
    escaped = False
    for ch in line:
        if ch == "%" and not escaped:
            break
        out.append(ch)
        escaped = ch == "\\" and not escaped
    return "".join(out)


def _clean_for_sentences(text: str, is_tex: bool) -> str:
    s = text
    if is_tex:
        # Remove common inline non-prose commands while keeping visible arguments.
        s = re.sub(r"\\(?:label|cite[a-z]*|nocite|includegraphics|vspace\*?|hspace\*?)(?:\[[^\]]*\])?\{[^}]*\}", "", s)
        s = re.sub(r"\\(?:ref|cref|Cref|autoref|eqref)\{([^}]*)\}", r"1", s)
        s = re.sub(r"\\(?:textbf|textit|emph|texttt|text)\{([^}]*)\}", r"\1", s)
        s = re.sub(r"\$[^$]*\$", " X ", s)
    else:
        s = re.sub(r"`[^`]+`", " X ", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = re.sub(r"https?://\S+", " URL ", s)
    return " ".join(s.split())


def split_sentences(lines: list[tuple[int, str]], is_tex: bool) -> list[tuple[int, str]]:
    """Group paragraph lines into (start_line, sentence_text) tuples."""
    paragraphs: list[list[tuple[int, str]]] = []
    cur: list[tuple[int, str]] = []
    for lineno, text in lines:
        stripped = text.strip()
        if not stripped:
            if cur:
                paragraphs.append(cur)
                cur = []
            continue
        if is_tex and re.match(r"^\\(?:section|subsection|subsubsection|chapter|title|author|maketitle|begin|end)\b", stripped):
            if cur:
                paragraphs.append(cur)
                cur = []
            continue
        if not is_tex and (stripped.startswith("#") or stripped.startswith("|") or re.match(r"^[-*+]\s+\*\*[^*]+\*\*\s*$", stripped)):
            if cur:
                paragraphs.append(cur)
                cur = []
            continue
        cur.append((lineno, stripped))
    if cur:
        paragraphs.append(cur)

    sentences: list[tuple[int, str]] = []
    for para in paragraphs:
        start_line = para[0][0]
        raw = " ".join(t for _, t in para)
        # Split on sentence-ending punctuation followed by whitespace and uppercase/digit/quote/command.
        parts: list[str] = []
        buf: list[str] = []
        tokens = raw.split()
        for idx, tok in enumerate(tokens):
            buf.append(tok)
            if re.search(r"[.!?][\"')\]}]*$", tok) and not ABBREV_RE.search(tok):
                # Avoid splitting on single initials like "J." or numeric list markers like "1."
                if re.fullmatch(r"(?:[A-Z]|\d+)\.", tok):
                    continue
                next_tok = tokens[idx + 1] if idx + 1 < len(tokens) else ""
                if not next_tok or re.match(r"^[\"'(\[\\A-Z0-9]", next_tok):
                    parts.append(" ".join(buf))
                    buf = []
        if buf:
            parts.append(" ".join(buf))
        for p in parts:
            if len(re.findall(r"[A-Za-z]{2,}", p)) >= 3:
                sentences.append((start_line, p))
    return sentences


def extract_body_lines(path: Path) -> tuple[list[tuple[int, str]], list[tuple[int, str]], bool]:
    """Return (all_active_lines, prose_lines, is_tex).

    all_active_lines strips TeX comments / MD code fences and preamble;
    prose_lines additionally omits math/table/verbatim TeX environments.
    """
    raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    is_tex = path.suffix.lower() in {".tex", ".ltx"}
    active: list[tuple[int, str]] = []
    prose: list[tuple[int, str]] = []

    if is_tex:
        has_begin_doc = any(r"\begin{document}" in strip_tex_comment(l) for l in raw_lines)
        in_doc = not has_begin_doc
        skip_depth = 0
        for lineno, raw in enumerate(raw_lines, 1):
            code = strip_tex_comment(raw)
            if not in_doc:
                if r"\begin{document}" in code:
                    in_doc = True
                continue
            if r"\end{document}" in code:
                break
            active.append((lineno, code))
            for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", code):
                kind, env = m.group(1), m.group(2).strip()
                if env in SKIP_TEX_ENVS:
                    if kind == "begin":
                        skip_depth += 1
                    elif skip_depth > 0:
                        skip_depth -= 1
            if skip_depth == 0:
                prose.append((lineno, code))
    else:
        in_fence = False
        fence_char = ""
        fence_len = 0
        start_idx = 0
        if raw_lines and raw_lines[0].strip() == "---":
            for i in range(1, len(raw_lines)):
                if raw_lines[i].strip() == "---":
                    start_idx = i + 1
                    break
        for lineno in range(start_idx + 1, len(raw_lines) + 1):
            line = raw_lines[lineno - 1]
            m = re.match(r"^\s*(`{3,}|~{3,})", line)
            if m:
                ch, ln = m.group(1)[0], len(m.group(1))
                if not in_fence:
                    in_fence, fence_char, fence_len = True, ch, ln
                elif ch == fence_char and ln >= fence_len:
                    in_fence = False
                continue
            if in_fence:
                continue
            active.append((lineno, line))
            prose.append((lineno, line))

    return active, prose, is_tex


def check_file(path: Path) -> list[Finding]:
    findings: list[Finding] = []
    active, prose, is_tex = extract_body_lines(path)
    rel = str(path)

    # Track Abstract / Introduction section for \paragraph{} ERROR check in TeX.
    in_abstract = False
    in_intro = False

    for lineno, line in active:
        stripped = line.strip()
        if not stripped:
            continue

        if is_tex:
            if re.search(r"\\begin\{abstract\}", line):
                in_abstract = True
            if re.search(r"\\end\{abstract\}", line):
                in_abstract = False
            sec_m = re.search(r"\\section\*?\s*(?:\[[^\]]*\])?\{([^}]*)\}", line)
            if sec_m:
                in_intro = "introduction" in sec_m.group(1).strip().lower()
            if (in_abstract or in_intro) and TEX_PARAGRAPH_RE.search(line):
                zone = "abstract" if in_abstract else "introduction"
                findings.append(
                    Finding(
                        "ERROR",
                        f"{rel}:{lineno}",
                        "runin_paragraph_intro",
                        f"run-in \\paragraph{{}} inside {zone}; keep narrative flow cohesive",
                    )
                )

        # ERROR checks on line text
        for pat, msg in WORKFLOW_LEAK_PATTERNS:
            if pat.search(line):
                findings.append(Finding("ERROR", f"{rel}:{lineno}", "workflow_leak", msg))
        for pat, msg in SUITCASE_OVERCLAIM_PATTERNS:
            if pat.search(line):
                findings.append(Finding("ERROR", f"{rel}:{lineno}", "suitcase_overclaim", msg))
        for pat, msg in BOILERPLATE_CLICHE_PATTERNS:
            if pat.search(line):
                findings.append(Finding("ERROR", f"{rel}:{lineno}", "boilerplate_cliche", msg))

        # NOTE: remaining markers (skip macro definitions)
        marker_line = MARKER_DEFINITION_RE.sub("", line)
        for m in OPEN_MARKER_RE.finditer(marker_line):
            findings.append(
                Finding(
                    "NOTE",
                    f"{rel}:{lineno}",
                    "open_marker",
                    f"unresolved draft marker '{m.group(0)}' remaining",
                )
            )

        # NOTE: strong audit triggers to verify against Claim-Evidence Map
        trigger_hits = sorted({m.group(1).lower() for m in AUDIT_TRIGGER_RE.finditer(line)})
        if trigger_hits:
            findings.append(
                Finding(
                    "NOTE",
                    f"{rel}:{lineno}",
                    "claim_audit_trigger",
                    f"verify strong claim trigger(s) against Claim-Evidence Map: {', '.join(trigger_hits)}",
                )
            )

    # Sentence-level checks on prose
    sentences = split_sentences(prose, is_tex)
    participial_lines: list[int] = []
    connector_lines: list[int] = []
    consecutive_connectors = 0
    max_consecutive_connectors = 0
    colon_dash_lines: list[int] = []

    for lineno, raw_sent in sentences:
        sent_clean = _clean_for_sentences(raw_sent, is_tex)

        # ERROR: although ... but in the same sentence
        if ALTHOUGH_BUT_RE.search(sent_clean):
            findings.append(
                Finding(
                    "ERROR",
                    f"{rel}:{lineno}",
                    "although_but",
                    "redundant 'although ... but' in the same sentence",
                )
            )

        # WARNING: Table/Figure X shows/reports as sentence subject
        if TABLE_SUBJECT_RE.search(raw_sent.strip()):
            findings.append(
                Finding(
                    "WARNING",
                    f"{rel}:{lineno}",
                    "table_as_subject",
                    "lead with the empirical claim and cite the table/figure parenthetically instead of 'Table/Fig X shows'",
                )
            )

        # Track participial tails
        if PARTICIPIAL_TAIL_RE.search(sent_clean):
            participial_lines.append(lineno)

        # Track sentence-initial additive connectors
        if CONNECTOR_START_RE.search(sent_clean):
            connector_lines.append(lineno)
            consecutive_connectors += 1
            max_consecutive_connectors = max(max_consecutive_connectors, consecutive_connectors)
        else:
            consecutive_connectors = 0

        # Track prose colon / dash density (advisory WARNING only — never an ERROR)
        if PROSE_DASH_RE.search(sent_clean) or PROSE_COLON_RE.search(sent_clean):
            colon_dash_lines.append(lineno)

    total_sents = len(sentences)
    if total_sents >= 4:
        part_ratio = len(participial_lines) / total_sents
        if part_ratio > 0.20:
            findings.append(
                Finding(
                    "WARNING",
                    f"{rel}:{participial_lines[0]}",
                    "participial_tails",
                    f"trailing participial tails in {len(participial_lines)}/{total_sents} sentences ({part_ratio:.0%} > 20%)",
                )
            )

        conn_ratio = len(connector_lines) / total_sents
        if conn_ratio > 0.20 or max_consecutive_connectors >= 2:
            findings.append(
                Finding(
                    "WARNING",
                    f"{rel}:{connector_lines[0]}",
                    "connector_density",
                    f"high sentence-initial connector density ({len(connector_lines)}/{total_sents}, {conn_ratio:.0%}; max streak {max_consecutive_connectors})",
                )
            )

        cd_ratio = len(colon_dash_lines) / total_sents
        if cd_ratio > 0.25:
            findings.append(
                Finding(
                    "WARNING",
                    f"{rel}:{colon_dash_lines[0]}",
                    "colon_dash_density",
                    f"colon/dash punctuation in {len(colon_dash_lines)}/{total_sents} sentences ({cd_ratio:.0%} > 25%); advisory check against clear-writing syntax test",
                )
            )
    elif max_consecutive_connectors >= 2:
        findings.append(
            Finding(
                "WARNING",
                f"{rel}:{connector_lines[0]}",
                "connector_density",
                f"consecutive sentence-initial connectors (streak {max_consecutive_connectors})",
            )
        )

    # Document-level security / evaluation research-theater checks (WARNING)
    full_prose = "\n".join(line for _, line in prose)
    if (
        DEFENSE_SIGNAL_RE.search(full_prose)
        and STATIC_ATTACK_SIGNAL_RE.search(full_prose)
        and not ADAPTIVE_ATTACK_SIGNAL_RE.search(full_prose)
    ):
        findings.append(
            Finding(
                "WARNING",
                f"{rel}:1",
                "missing_adaptive_attack",
                "defense evaluated on jailbreaks/static attacks without mention of an adaptive attack evaluation",
            )
        )

    if LLM_JUDGE_SIGNAL_RE.search(full_prose) and not HUMAN_AGREEMENT_SIGNAL_RE.search(full_prose):
        findings.append(
            Finding(
                "WARNING",
                f"{rel}:1",
                "missing_judge_human_agreement",
                "LLM/automated judge mentioned without human-agreement or inter-rater validation check",
            )
        )

    return findings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Lint academic paper drafts (.tex / .md).")
    ap.add_argument("files", nargs="+", help="draft .tex or .md file(s) to check")
    ap.add_argument("--json", action="store_true", dest="as_json", help="emit JSON output")
    args = ap.parse_args(argv)

    paths: list[Path] = []
    for raw in args.files:
        p = Path(raw)
        if not p.is_file():
            print(f"usage error: {p} is not a file", file=sys.stderr)
            return 2
        paths.append(p)

    all_findings: list[Finding] = []
    for p in paths:
        all_findings.extend(check_file(p))

    errors = sum(1 for f in all_findings if f.severity == "ERROR")
    warnings = sum(1 for f in all_findings if f.severity == "WARNING")
    notes = sum(1 for f in all_findings if f.severity == "NOTE")

    if args.as_json:
        payload = {
            "findings": [f.__dict__ for f in all_findings],
            "summary": {"errors": errors, "warnings": warnings, "notes": notes, "files": len(paths)},
        }
        print(json.dumps(payload, indent=2))
    else:
        for f in all_findings:
            print(f"{f.severity}\t{f.location}\t{f.code}\t{f.message}")
        print(f"SUMMARY\t{len(paths)} file(s)\t{errors} ERROR(s), {warnings} WARNING(s), {notes} NOTE(s)")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
