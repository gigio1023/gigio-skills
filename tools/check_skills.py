#!/usr/bin/env python3
"""Repository-level consistency checks for gigio-skills packages.

Checks:
1. SKILL.md frontmatter name matches folder name and description <= 1,024 chars.
2. Line-count caps for high-frequency minimal skills (clear-writing <= 70, gigio-figures <= 75).
3. Reachability of every references/*.md file in clear-writing and gigio-figures.
4. Exact parity between shared reference copies (evaluation-design & ml-experiment run-gate.md).
5. Absence of private/internal leak patterns across skills/.

Exit 0 on pass, 1 on any violation.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

LINE_CAPS: dict[str, int] = {
    "skills/minimal/clear-writing/SKILL.md": 70,
    "skills/minimal/gigio-figures/SKILL.md": 75,
    "skills/minimal/research-framing/SKILL.md": 75,
    "skills/minimal/literature-research/SKILL.md": 70,
    "skills/minimal/llm-training/SKILL.md": 110,
}

MINIMAL_AUT_DESC_CAP = 380
MINIMAL_AUT_TOTAL_CAP = 4600

PARITY_PAIRS: tuple[tuple[str, str], ...] = (
    (
        "skills/minimal/evaluation-design/references/run-gate.md",
        "skills/minimal/ml-experiment/references/run-gate.md",
    ),
)

REACHABILITY_SKILLS: tuple[str, ...] = (
    "skills/minimal/clear-writing",
    "skills/minimal/gigio-figures",
    "skills/minimal/research-framing",
    "skills/minimal/literature-research",
    "skills/minimal/bug-diagnosis",
    "skills/minimal/llm-training",
    "skills/additional/evaluation-analysis",
    "skills/additional/evaluation-audit",
    "skills/additional/credo-paper-plan",
    "skills/additional/paper-writing",
    "skills/additional/credo-release",
    "skills/additional/reframe-task",
    "skills/additional/gigio-decks",
    "skills/additional/gigio-slack",
    "skills/additional/move-agent-work",
)

LEAK_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("internal channel", re.compile(r"(?:^|\s)#(?:internal|private|confidential)-[a-z0-9-]+", re.IGNORECASE)),
    ("experiment arm alias", re.compile(r"\bArm\s*\d+\+?\b")),
    ("Korean option alias", re.compile(r"\([A-Z1-9]안\)")),
    ("internal model codename", re.compile(r"\bGemini\s+(?:Carbon|Neon|Helium|Hydrogen)\b", re.IGNORECASE)),
    ("macOS personal home path", re.compile(r"/Users/(?!<|alice|bob|user|example|your)[a-z0-9._-]+/", re.IGNORECASE)),
    ("Linux personal home path", re.compile(r"/home/(?!<|alice|bob|user|example|your)[a-z0-9._-]+/", re.IGNORECASE)),
)

# Linter files that legitimately define regexes matching leak patterns.
LINTER_REGEX_FILES: frozenset[str] = frozenset(
    {
        "skills/minimal/clear-writing/scripts/check_draft.py",
        "tools/check_skills.py",
    }
)
SCAN_SUFFIXES: frozenset[str] = frozenset(
    {".md", ".py", ".sh", ".json", ".yaml", ".yml", ".mplstyle", ".html", ".css", ".js", ".mjs", ".toml", ".txt"}
)

LINK_RE = re.compile(r"\]\(([^)#\s]+)")


def parse_frontmatter(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return "", ""
    end = text.find("\n---\n", 4)
    if end == -1:
        return "", ""
    fm = text[4:end]
    name_m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
    name = name_m.group(1).strip().strip("\"'") if name_m else ""
    desc_lines: list[str] = []
    in_desc = False
    for line in fm.splitlines():
        if line.startswith("description:"):
            in_desc = True
            rest = line.split(":", 1)[1].strip()
            if rest and rest not in (">", ">-", "|", "|-"):
                desc_lines.append(rest.strip("\"'"))
        elif in_desc:
            if line.startswith((" ", "\t")):
                desc_lines.append(line.strip())
            else:
                break
    return name, " ".join(desc_lines)


def check_reachability(skill_rel: str) -> list[str]:
    skill_dir = ROOT / skill_rel
    refs_dir = skill_dir / "references"
    if not refs_dir.exists():
        return []
    visited: set[Path] = set()
    queue: list[Path] = [skill_dir / "SKILL.md"]
    while queue:
        cur = queue.pop().resolve()
        if cur in visited or not cur.is_file():
            continue
        visited.add(cur)
        text = cur.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            cand = (cur.parent / target).resolve()
            if cand.is_file() and cand.suffix == ".md":
                queue.append(cand)
    errors: list[str] = []
    for ref in sorted(refs_dir.rglob("*.md")):
        if ref.resolve() not in visited:
            errors.append(f"unreferenced file: {ref.relative_to(ROOT)}")
    return errors


def _iter_scan_files() -> list[Path]:
    files: list[Path] = []
    for base in (ROOT / "skills", ROOT / "docs", ROOT / "tools"):
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if "__pycache__" in path.parts or not path.is_file():
                continue
            if path.suffix.lower() in SCAN_SUFFIXES:
                files.append(path)
    for top in (ROOT / "README.md", ROOT / "AGENTS.md"):
        if top.is_file():
            files.append(top)
    return files


def _load_extra_terms(path: Path) -> list[tuple[str, re.Pattern[str]]]:
    patterns: list[tuple[str, re.Pattern[str]]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        term = raw.strip()
        if not term or term.startswith("#"):
            continue
        patterns.append((f"private term ({term})", re.compile(re.escape(term), re.IGNORECASE)))
    return patterns


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Repository-level consistency checks for gigio-skills.")
    parser.add_argument(
        "--private-terms-file",
        type=Path,
        default=None,
        help="Optional local file (outside the repo) listing private terms to reject, one per line.",
    )
    args = parser.parse_args(argv)
    errors: list[str] = []

    # 1. Frontmatter name, description limit, L1 budget, and Claude/Codex manual-invocation parity across all skills.
    minimal_aut_total = 0
    for skill_md in sorted(SKILLS_DIR.glob("*/*/SKILL.md")):
        rel = str(skill_md.relative_to(ROOT))
        name, desc = parse_frontmatter(skill_md)
        if name != skill_md.parent.name:
            errors.append(f"{rel}: name {name!r} != folder {skill_md.parent.name!r}")
        if not desc:
            errors.append(f"{rel}: empty description")
        elif len(desc) > 1024:
            errors.append(f"{rel}: description length {len(desc)} > 1024")
        raw_txt = skill_md.read_text(encoding="utf-8")
        fm_end = raw_txt.find("\n---\n", 4) if raw_txt.startswith("---\n") else -1
        fm_txt = raw_txt[4:fm_end] if fm_end != -1 else ""
        claude_manual = bool(re.search(r"^disable-model-invocation:\s*true\s*$", fm_txt, re.MULTILINE | re.IGNORECASE))
        openai_yaml = skill_md.parent / "agents" / "openai.yaml"
        codex_manual = False
        if openai_yaml.is_file():
            ytxt = openai_yaml.read_text(encoding="utf-8")
            codex_manual = bool(re.search(r"allow_implicit_invocation:\s*false\b", ytxt, re.IGNORECASE))
        if claude_manual != codex_manual:
            errors.append(
                f"{rel}: manual-invocation parity mismatch (SKILL.md disable-model-invocation={claude_manual}, "
                f"agents/openai.yaml allow_implicit_invocation=false is {codex_manual})"
            )
        if not claude_manual and skill_md.parent.parent.name == "minimal":
            minimal_aut_total += len(desc)
            if len(desc) > MINIMAL_AUT_DESC_CAP:
                errors.append(f"{rel}: auto-invoked minimal description length {len(desc)} > {MINIMAL_AUT_DESC_CAP}")
    if minimal_aut_total > MINIMAL_AUT_TOTAL_CAP:
        errors.append(f"skills/minimal: total auto-invoked description chars {minimal_aut_total} > {MINIMAL_AUT_TOTAL_CAP}")

    # 2. Line caps.
    for rel, cap in LINE_CAPS.items():
        path = ROOT / rel
        if not path.exists():
            errors.append(f"{rel}: missing file")
            continue
        lines = len(path.read_text(encoding="utf-8").splitlines())
        if lines > cap:
            errors.append(f"{rel}: {lines} lines exceeds cap {cap}")

    # 3. Reference reachability.
    for skill_rel in REACHABILITY_SKILLS:
        errors.extend(check_reachability(skill_rel))

    # 4. Shared reference parity.
    for a_rel, b_rel in PARITY_PAIRS:
        a_path, b_path = ROOT / a_rel, ROOT / b_rel
        if not a_path.exists() or not b_path.exists():
            errors.append(f"missing parity file: {a_rel} or {b_rel}")
        elif a_path.read_bytes() != b_path.read_bytes():
            errors.append(f"parity mismatch: {a_rel} != {b_rel}")

    # 5. Private/internal leak scan across skills/, docs/, tools/, README.md, and AGENTS.md.
    active_patterns = list(LEAK_PATTERNS)
    if args.private_terms_file is not None:
        active_patterns.extend(_load_extra_terms(args.private_terms_file))

    for path in _iter_scan_files():
        rel = str(path.relative_to(ROOT))
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), start=1):
            if rel in LINTER_REGEX_FILES and ("r\"" in line or "r'" in line or "re.compile(" in line):
                continue
            for label, pattern in active_patterns:
                if pattern.search(line):
                    errors.append(f"{rel}:{line_no}: leaked {label}: {line.strip()[:80]}")

    for err in errors:
        print(f"ERROR: {err}", file=sys.stderr)
    if errors:
        print(f"FAILED: {len(errors)} issue(s) found", file=sys.stderr)
        return 1
    print("OK: check_skills.py passed all checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
