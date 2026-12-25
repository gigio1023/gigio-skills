#!/usr/bin/env python3
"""Mechanical pre-release checks for a LaTeX paper.

Follows \\input and \\include from the root file, strips comments, checks float/label
integrity, template spacing overrides, optional build logs, bibliography files,
anonymity/forbid patterns, and optional PDF metadata/fonts via pdfinfo/pdffonts.

Reports findings as ``severity<TAB>file:line<TAB>message``.
Exit code 1 when any error was found, 0 otherwise, 2 on bad usage.
Python 3.10+, standard library only.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

CONFLICT = re.compile(r"^(<<<<<<<|=======|>>>>>>>)")
TODO = re.compile(r"\b(TODO|FIXME|XXX)\b")
TODO_MACRO = re.compile(r"\\(todo|fixme)\b")
# The macro name being defined, e.g. \renewcommand{\todo}[1]{} (the disabled form) or \def\todo#1{}.
TODO_DEFINITION = re.compile(r"\\(?:(?:(?:re)?new|provide)command\*?\s*\{?\s*|def\s*)\\(?:todo|fixme)\b")
PLACEHOLDER_DEFINITION = re.compile(
    r"\\(?:(?:(?:re)?new|provide)command\*?\s*\{?\s*|def\s*)\\(?:figplaceholder|FigPlan)\b"
)
PLACEHOLDER_MACRO = re.compile(r"\\(figplaceholder|FigPlan)\b")
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")
INPUT = re.compile(r"\\(?:input|include)\{([^}]+)\}")
TITLE = re.compile(r"\\title(?:\[[^\]]*\])?\{(.*?)\}", re.S)
ABSTRACT = re.compile(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", re.S)
DOUBLE_DOT = re.compile(r"(?<!\.)\.\.(?!\.)")

# LaTeX log forms: "! ..." errors, "file:line: ..." errors under -file-line-error,
# "LaTeX/Package/Class ... Warning:" and "pdfTeX warning" lines, "Missing character:" font notices.
LOG_ERROR = re.compile(r"^!\s|^\S+\.\w+:\d+:\s")
LOG_WARNING = re.compile(r"\b(?:LaTeX|Package|Class)\b[^:]{0,40} Warning:|\bpdfTeX warning\b|^Missing character:")
LOG_UNDEFINED_REF = re.compile(r"\b(?:Reference|Citation)\b.*\bundefined\b|\bundefined (?:references|citations)\b", re.I)
LOG_BANNER = re.compile(r"^(?:Package|File|Document Class):\s")
ACK = re.compile(r"acknowledg", re.I)

# Float, label, graphics, and template hygiene patterns
FLOAT_BEGIN = re.compile(r"\\begin\{(figure\*?|table\*?)\}")
FLOAT_END = re.compile(r"\\end\{(figure\*?|table\*?)\}")
CAPTION_RE = re.compile(r"\\caption(?:of\{(?:figure|table)\}|\*)?(?:\[[^\]]*\])?\{")
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:[Cc]?ref|autoref|pageref|eqref|nameref|vref|figref|tabref|fref|tref)\*?\{([^}]+)\}")
INCLUDEGRAPHICS_RE = re.compile(r"\\includegraphics\*?(?:\[([^\]]*)\])?\{([^}]+)\}")
ABS_DIM_RE = re.compile(r"\b(?:width|height)\s*=\s*\d+(?:\.\d+)?\s*(?:cm|mm|in|pt|bp|pc|dd|cc)\b")
PLOT_LIKE_STEM_RE = re.compile(
    r"(?:plot|chart|fig|graph|curve|hist|bar|scatter|roc|auc|ablation|loss|acc|"
    r"latency|bench|result|eval|heatmap|scaling|tradeoff|distribution|matrix|diagram)",
    re.I,
)
RASTER_EXTS = frozenset({".png", ".jpg", ".jpeg"})

NEG_VSPACE_RE = re.compile(r"\\vspace\*?\s*\{\s*-")
BASELINESTRETCH_RE = re.compile(
    r"\\(?:re)?(?:new|provide)command\*?\s*\{?\s*\\baselinestretch\b|\\def\s*\\baselinestretch\b|\\linespread\s*\{\s*0?\.\d+"
)

# Blind-mode leak patterns
BLIND_REPO_URL_RE = re.compile(r"\b(?:github\.com|gitlab\.com|huggingface\.co)/", re.I)
BLIND_LOCAL_PATH_RE = re.compile(r"(?:/Users/|/home/|/tmp/|[A-Za-z]:\\)")
BLIND_ACTIVE_ACK_RE = re.compile(
    r"\\(?:acks|acknowledgments?|thanks)\b|\\begin\{acks\}|\\section\*?\s*(?:\[[^\]]*\])?\{[^}]*acknowledg",
    re.I,
)
BLIND_GRANT_RE = re.compile(
    r"\b(?:funded\s+by|grant\s+(?:no\.?|number|#)|"
    r"supported\s+by\b[^.\n]{0,60}\b(?:nsf|darpa|erc|nih|grant|award|funding|foundation))\b",
    re.I,
)

# Bibliography patterns
CITE_RE = re.compile(
    r"\\(?:[Cc]ite[a-z]*|autocite|textcite|parencite|footcite|fullcite|nocite)\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}"
)
BIB_ENTRY_HEAD_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,")
BIB_FIELD_RE = re.compile(
    r"\b(journal|booktitle|eprint|archiveprefix|howpublished)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\")",
    re.I | re.S,
)
ARXIV_HINT_RE = re.compile(r"\b(?:arxiv|corr)\b", re.I)
SKIP_BIB_TYPES = frozenset({"comment", "preamble", "string"})


def strip_comment(line: str) -> str:
    out = []
    escaped = False
    for ch in line:
        if ch == "%" and not escaped:
            break
        out.append(ch)
        escaped = ch == "\\" and not escaped
    return "".join(out)


def collect_files(root: Path) -> list[Path]:
    seen: list[Path] = []
    stack = [root.resolve()]
    while stack:
        p = stack.pop()
        if p in seen or not p.is_file():
            continue
        seen.append(p)
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in INPUT.finditer(text):
            target = m.group(1).strip()
            cand = p.parent / target
            if cand.suffix == "":
                cand = cand.with_suffix(".tex")
            if not cand.exists():
                alt = root.parent / target
                cand = alt.with_suffix(".tex") if alt.suffix == "" else alt
            if cand.exists():
                stack.append(cand.resolve())
    return seen


def parse_bib_files(bib_paths: list[Path]) -> tuple[dict[str, tuple[str, int, str, str]], list[tuple[str, str, str]]]:
    """Parse BibTeX files into entries keyed by lowercase key and return any duplicate/arXiv findings."""
    entries: dict[str, tuple[str, int, str, str]] = {}
    findings: list[tuple[str, str, str]] = []

    for bib_path in bib_paths:
        text = bib_path.read_text(encoding="utf-8", errors="replace")
        pos = 0
        length = len(text)
        while pos < length:
            m = BIB_ENTRY_HEAD_RE.search(text, pos)
            if not m:
                break
            entry_type = m.group(1).lower()
            raw_key = m.group(2).strip()
            line_no = text.count("\n", 0, m.start()) + 1
            # Walk balanced braces starting at the '{' of '@type{'
            brace_open = text.find("{", m.start())
            depth = 0
            end_pos = brace_open
            while end_pos < length:
                ch = text[end_pos]
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        break
                end_pos += 1
            body = text[m.end() : end_pos]
            pos = end_pos + 1

            if entry_type in SKIP_BIB_TYPES:
                continue

            norm_key = raw_key.lower()
            if norm_key in entries:
                prev_file, prev_line, _, _ = entries[norm_key]
                findings.append(
                    (
                        "error",
                        f"{bib_path}:{line_no}",
                        f"duplicate bib key '{raw_key}' (first defined at {prev_file}:{prev_line})",
                    )
                )
            else:
                entries[norm_key] = (str(bib_path), line_no, raw_key, body)
                if _is_arxiv_only_entry(body):
                    findings.append(
                        (
                            "info",
                            f"{bib_path}:{line_no}",
                            f"arXiv-only bib entry '{raw_key}'; verify whether a canonical published venue version exists",
                        )
                    )
    return entries, findings


def _is_arxiv_only_entry(body: str) -> bool:
    fields: dict[str, str] = {}
    for fm in BIB_FIELD_RE.finditer(body):
        fname = fm.group(1).lower()
        fval = (fm.group(2) if fm.group(2) is not None else fm.group(3) or "").strip()
        fields[fname] = fval
    has_arxiv_hint = (
        "eprint" in fields
        or "archiveprefix" in fields
        or bool(ARXIV_HINT_RE.search(body))
    )
    if not has_arxiv_hint:
        return False
    booktitle = fields.get("booktitle", "")
    journal = fields.get("journal", "")
    if booktitle and not ARXIV_HINT_RE.search(booktitle):
        return False
    if journal and not ARXIV_HINT_RE.search(journal) and "preprint" not in journal.lower():
        return False
    return True


def check_bib(
    files: list[Path],
    bib_paths: list[Path],
) -> list[tuple[str, str, str]]:
    """Cross-check \\cite keys in TeX files against supplied .bib file(s)."""
    entries, findings = parse_bib_files(bib_paths)
    cited_keys: set[str] = set()
    has_nocite_star = False

    for f in files:
        raw = f.read_text(encoding="utf-8", errors="replace")
        rel = str(f)
        for n, line in enumerate(raw.splitlines(), 1):
            code = strip_comment(line)
            if not code.strip():
                continue
            for m in CITE_RE.finditer(code):
                raw_list = m.group(1)
                for item in raw_list.split(","):
                    key = item.strip()
                    if not key:
                        continue
                    if key == "*":
                        has_nocite_star = True
                        continue
                    norm = key.lower()
                    cited_keys.add(norm)
                    if norm not in entries:
                        findings.append(("error", f"{rel}:{n}", f"cited key missing from .bib: {key}"))

    if not has_nocite_star:
        for norm_key, (bib_file, line_no, raw_key, _) in entries.items():
            if norm_key not in cited_keys:
                findings.append(("warning", f"{bib_file}:{line_no}", f"unused .bib entry: {raw_key}"))
    return findings


def check(
    root: Path,
    blind: bool,
    authors: list[str],
    forbid_patterns: list[tuple[str, re.Pattern[str]]] | None = None,
) -> tuple[list[tuple[str, str, str]], str, str]:
    findings: list[tuple[str, str, str]] = []
    title = ""
    abstract = ""
    seen_labels: dict[str, str] = {}
    float_labels: dict[str, tuple[str, str]] = {}
    referenced_keys: set[str] = set()
    forbids = forbid_patterns or []

    files = collect_files(root)
    if blind and not authors:
        findings.append(
            ("info", str(root), "--blind run without --author; author-name scan skipped (URL/path/ack/grant checks ran)")
        )

    for f in files:
        raw = f.read_text(encoding="utf-8", errors="replace")
        m = TITLE.search(raw)
        if m and not title:
            title = " ".join(m.group(1).split())
        m = ABSTRACT.search(raw)
        if m and not abstract:
            abstract = " ".join(strip_comment(l) for l in m.group(1).splitlines())
            abstract = " ".join(abstract.split())
        rel = str(f)
        float_stack: list[dict[str, object]] = []

        for n, line in enumerate(raw.splitlines(), 1):
            if CONFLICT.match(line):
                findings.append(("error", f"{rel}:{n}", "merge-conflict marker"))
            code = strip_comment(line)
            comment = line[len(code) :]
            if ACK.search(comment) and re.search(r"\\(section\*?|paragraph|begin)", comment):
                findings.append(("warning", f"{rel}:{n}", "acknowledgments section appears commented out"))
            if not code.strip():
                continue

            if TODO.search(code):
                findings.append(("error", f"{rel}:{n}", "TODO/FIXME/XXX text"))
            if TODO_MACRO.search(TODO_DEFINITION.sub("", code)):
                findings.append(("error", f"{rel}:{n}", "author note macro (\\todo)"))
            if PLACEHOLDER_MACRO.search(PLACEHOLDER_DEFINITION.sub("", code)):
                findings.append(("error", f"{rel}:{n}", "leftover figure placeholder macro (\\figplaceholder / \\FigPlan)"))

            words = WORD.findall(code)
            for a, b in zip(words, words[1:]):
                if a.lower() == b.lower() and len(a) > 1:
                    findings.append(("warning", f"{rel}:{n}", f"doubled word: {a} {b}"))
            if DOUBLE_DOT.search(code):
                findings.append(("warning", f"{rel}:{n}", "'..' that is not an ellipsis"))
            if "??" in code:
                findings.append(("warning", f"{rel}:{n}", "'??' (unresolved reference?)"))

            # Template spacing hacks
            if NEG_VSPACE_RE.search(code):
                findings.append(("warning", f"{rel}:{n}", "template hack: negative \\vspace"))
            if BASELINESTRETCH_RE.search(code):
                findings.append(("warning", f"{rel}:{n}", "template hack: \\baselinestretch or \\linespread override"))

            # Float & label integrity
            for fm in FLOAT_BEGIN.finditer(code):
                float_stack.append({"env": fm.group(1), "line": n, "has_caption": False, "labels": []})
            if float_stack and CAPTION_RE.search(code):
                float_stack[-1]["has_caption"] = True
            for lm in LABEL_RE.finditer(code):
                key = lm.group(1).strip()
                if key in seen_labels:
                    findings.append(
                        ("error", f"{rel}:{n}", f"duplicate \\label{{{key}}} (first defined at {seen_labels[key]})")
                    )
                else:
                    seen_labels[key] = f"{rel}:{n}"
                if float_stack:
                    labels_list = float_stack[-1]["labels"]
                    if isinstance(labels_list, list):
                        labels_list.append(key)
                    float_labels.setdefault(key, (str(float_stack[-1]["env"]), f"{rel}:{n}"))
            for rm in REF_RE.finditer(code):
                for item in rm.group(1).split(","):
                    ref_key = item.strip()
                    if ref_key:
                        referenced_keys.add(ref_key)
            for em in FLOAT_END.finditer(code):
                end_env = em.group(1)
                if float_stack and float_stack[-1]["env"] == end_env:
                    blk = float_stack.pop()
                    start_line = blk["line"]
                    if not blk["has_caption"]:
                        findings.append(("warning", f"{rel}:{start_line}", f"{end_env} environment missing \\caption"))
                    if not blk["labels"]:
                        findings.append(("warning", f"{rel}:{start_line}", f"{end_env} environment missing \\label"))

            # Graphics checks
            for gm in INCLUDEGRAPHICS_RE.finditer(code):
                opts = gm.group(1) or ""
                img_target = gm.group(2).strip()
                dim_m = ABS_DIM_RE.search(opts)
                if dim_m:
                    findings.append(
                        (
                            "warning",
                            f"{rel}:{n}",
                            f"absolute \\includegraphics dimension '{dim_m.group(0)}'; prefer \\linewidth or \\textwidth",
                        )
                    )
                img_path = Path(img_target)
                if img_path.suffix.lower() in RASTER_EXTS and PLOT_LIKE_STEM_RE.search(img_path.stem):
                    findings.append(
                        (
                            "warning",
                            f"{rel}:{n}",
                            f"raster plot-like image '{img_target}'; prefer vector PDF/EPS",
                        )
                    )

            # Blind-mode checks
            if blind:
                for name in authors:
                    if name and name.lower() in code.lower():
                        findings.append(("error", f"{rel}:{n}", f"author name present in blind submission: {name}"))
                if BLIND_REPO_URL_RE.search(code):
                    findings.append(("error", f"{rel}:{n}", "non-anonymous repository URL in blind submission"))
                if BLIND_LOCAL_PATH_RE.search(code):
                    findings.append(("error", f"{rel}:{n}", "local filesystem path present in blind submission"))
                if BLIND_ACTIVE_ACK_RE.search(code):
                    findings.append(
                        ("error", f"{rel}:{n}", "active uncommented acknowledgments/\\thanks in blind submission")
                    )
                if BLIND_GRANT_RE.search(code):
                    findings.append(("error", f"{rel}:{n}", "active grant/funding statement in blind submission"))

            # User-supplied forbidden patterns
            for raw_pat, compiled in forbids:
                if compiled.search(code):
                    findings.append(("error", f"{rel}:{n}", f"forbidden pattern matched: {raw_pat}"))

    # Check unreferenced figure/table labels across the whole project
    for key, (env, loc) in float_labels.items():
        if key not in referenced_keys:
            findings.append(("warning", loc, f"unreferenced {env} label: {key}"))

    return findings, title, abstract


def scan_log(log: Path) -> list[tuple[str, str, str]]:
    """Report LaTeX error lines, warning lines, and missing-character notices from a build log.

    Errors and undefined references or citations are errors; other warnings are warnings.
    Package, File, and Document Class banner lines are skipped even when their description
    mentions errors or warnings (for example the infwarerr package banner).
    """
    out: list[tuple[str, str, str]] = []
    for n, line in enumerate(log.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if LOG_BANNER.match(line):
            continue
        if LOG_ERROR.search(line):
            sev = "error"
        elif LOG_WARNING.search(line):
            sev = "error" if LOG_UNDEFINED_REF.search(line) else "warning"
        else:
            continue
        out.append((sev, f"{log}:{n}", f"build log: {line.strip()[:160]}"))
    return out


def parse_pdfinfo_output(stdout: str) -> int | None:
    m = re.search(r"^Pages:\s+(\d+)\b", stdout, re.M)
    return int(m.group(1)) if m else None


def parse_pdffonts_output(stdout: str) -> list[tuple[str, str, str]]:
    """Parse pdffonts table output into (name, font_type, emb) tuples."""
    lines = [line for line in stdout.splitlines() if line.strip()]
    if len(lines) < 2:
        return []
    sep_idx = -1
    for idx, line in enumerate(lines[:4]):
        if re.match(r"^-{3,}\s+-{3,}", line):
            sep_idx = idx
            break
    rows: list[tuple[str, str, str]] = []
    if sep_idx >= 0:
        sep = lines[sep_idx]
        spans = [(m.start(), m.end()) for m in re.finditer(r"-+", sep)]
        if len(spans) >= 4:
            name_span, type_span, _, emb_span = spans[0], spans[1], spans[2], spans[3]
            for row in lines[sep_idx + 1 :]:
                name = row[name_span[0] : name_span[1]].strip()
                ftype = row[type_span[0] : type_span[1]].strip()
                emb = row[emb_span[0] : emb_span[1]].strip().lower()
                if name and ftype and emb in {"yes", "no"}:
                    rows.append((name, ftype, emb))
            return rows

    # Regex fallback if column header dashes are malformed
    row_re = re.compile(
        r"^(?P<name>.+?)\s+(?P<type>(?:CID\s+)?(?:TrueType|Type\s+\d[A-Za-z0-9]*|OpenType))\s+"
        r".+?\s+(?P<emb>yes|no)\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+\s*$"
    )
    for row in lines[2:]:
        m = row_re.match(row)
        if m:
            rows.append((m.group("name").strip(), m.group("type").strip(), m.group("emb").lower()))
    return rows


def check_pdf(pdf_path: Path) -> list[tuple[str, str, str]]:
    """Inspect compiled PDF physical page count and font embedding via pdfinfo/pdffonts."""
    out: list[tuple[str, str, str]] = []
    loc = str(pdf_path)

    pdfinfo_bin = shutil.which("pdfinfo")
    if not pdfinfo_bin:
        out.append(("info", loc, "pdfinfo not found on PATH; physical page count check skipped"))
    else:
        res = subprocess.run([pdfinfo_bin, str(pdf_path)], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            out.append(("warning", loc, f"pdfinfo failed (exit {res.returncode}): {res.stderr.strip()[:120]}"))
        else:
            pages = parse_pdfinfo_output(res.stdout)
            if pages is None:
                out.append(("warning", loc, "pdfinfo succeeded but Pages line was not found"))
            else:
                out.append(("info", loc, f"pdfinfo: {pages} physical page(s)"))

    pdffonts_bin = shutil.which("pdffonts")
    if not pdffonts_bin:
        out.append(("info", loc, "pdffonts not found on PATH; font embedding and Type 3 check skipped"))
    else:
        res = subprocess.run([pdffonts_bin, str(pdf_path)], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            out.append(("warning", loc, f"pdffonts failed (exit {res.returncode}): {res.stderr.strip()[:120]}"))
        else:
            fonts = parse_pdffonts_output(res.stdout)
            font_errors = 0
            for name, ftype, emb in fonts:
                if ftype.lower() == "type 3":
                    out.append(("error", loc, f"PDF contains Type 3 font: {name}"))
                    font_errors += 1
                if emb != "yes":
                    out.append(("error", loc, f"PDF contains unembedded font: {name} ({ftype})"))
                    font_errors += 1
            if fonts and font_errors == 0:
                out.append(("info", loc, f"pdffonts: {len(fonts)} font(s) checked, all embedded, no Type 3 fonts"))
            elif not fonts:
                out.append(("info", loc, "pdffonts: no font entries reported"))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Mechanical pre-release checks for a LaTeX paper.")
    ap.add_argument("root", help="root .tex file")
    ap.add_argument(
        "--blind",
        action="store_true",
        help="enable anonymity checks (author names, repo URLs, local paths, active acks/thanks/grants)",
    )
    ap.add_argument("--author", action="append", default=[], help="author name to search for with --blind (repeatable)")
    ap.add_argument(
        "--forbid",
        action="append",
        default=[],
        help="regex pattern that must not appear in active TeX source (repeatable)",
    )
    ap.add_argument("--log", help="LaTeX build log to scan for error, warning, and missing-character lines")
    ap.add_argument("--bib", action="append", default=[], help="BibTeX .bib file to verify citations against (repeatable)")
    ap.add_argument("--pdf", help="compiled PDF to check physical pages (pdfinfo) and fonts (pdffonts)")
    args = ap.parse_args(argv)

    root = Path(args.root)
    if not root.is_file():
        print(f"usage error: {root} is not a file", file=sys.stderr)
        return 2

    compiled_forbids: list[tuple[str, re.Pattern[str]]] = []
    for pat in args.forbid:
        try:
            compiled_forbids.append((pat, re.compile(pat, re.I)))
        except re.error as exc:
            print(f"usage error: invalid --forbid regex {pat!r}: {exc}", file=sys.stderr)
            return 2

    bib_paths: list[Path] = []
    for raw_bib in args.bib:
        bp = Path(raw_bib)
        if not bp.is_file():
            print(f"usage error: {bp} is not a file", file=sys.stderr)
            return 2
        bib_paths.append(bp)

    pdf_path: Path | None = None
    if args.pdf:
        pdf_path = Path(args.pdf)
        if not pdf_path.is_file():
            print(f"usage error: {pdf_path} is not a file", file=sys.stderr)
            return 2

    findings, title, abstract = check(root, args.blind, args.author, compiled_forbids)
    if args.log:
        log = Path(args.log)
        if not log.is_file():
            print(f"usage error: {log} is not a file", file=sys.stderr)
            return 2
        findings.extend(scan_log(log))
    if bib_paths:
        findings.extend(check_bib(collect_files(root), bib_paths))
    if pdf_path is not None:
        findings.extend(check_pdf(pdf_path))

    # A backslash inside an f-string expression needs Python 3.12; keep it outside.
    shown_title = title or "(no \\title found)"
    print(f"info\t{root}\ttitle: {shown_title}")
    if abstract:
        macros = re.findall(r"\\[A-Za-z]+", abstract)
        sev = "warning" if macros else "info"
        note = f" (macros: {', '.join(sorted(set(macros)))})" if macros else ""
        print(f"{sev}\t{root}\tabstract{note}: {abstract[:300]}")
    for sev, loc, msg in findings:
        print(f"{sev}\t{loc}\t{msg}")
    errors = sum(1 for s, _, _ in findings if s == "error")
    warnings = sum(1 for s, _, _ in findings if s == "warning")
    print(f"summary\t{root}\t{errors} error(s), {warnings} warning(s), {len(collect_files(root))} file(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
