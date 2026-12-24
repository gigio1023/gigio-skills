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

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

LINE_CAPS: dict[str, int] = {
    "skills/minimal/clear-writing/SKILL.md": 70,
    "skills/minimal/gigio-figures/SKILL.md": 75,
}

PARITY_PAIRS: tuple[tuple[str, str], ...] = (
    (
        "skills/minimal/evaluation-design/references/run-gate.md",
        "skills/minimal/ml-experiment/references/run-gate.md",
    ),
)

REACHABILITY_SKILLS: tuple[str, ...] = (
    "skills/minimal/clear-writing",
    "skills/minimal/gigio-figures",
)

LEAK_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("internal channel", re.compile(r"(?:^|\s)#(?:internal|private|confidential)-[a-z0-9-]+", re.IGNORECASE)),
    ("experiment arm alias", re.compile(r"\bArm\s*\d+\+?\b")),
    ("Korean option alias", re.compile(r"\([A-Z1-9]안\)")),
    ("macOS personal home path", re.compile(r"/Users/(?!<|alice|bob|user|example|your)[a-z0-9._-]+/", re.IGNORECASE)),
    ("Linux personal home path", re.compile(r"/home/(?!<|alice|bob|user|example|your)[a-z0-9._-]+/", re.IGNORECASE)),
)

# Files allowed to mention a regex that detects internal patterns (the linter itself).
LEAK_SKIP_SUFFIXES: tuple[str, ...] = (
    "skills/minimal/clear-writing/scripts/check_draft.py",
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


def main() -> int:
    errors: list[str] = []

    # 1. Frontmatter name & description limit across all skills.
    for skill_md in sorted(SKILLS_DIR.glob("*/*/SKILL.md")):
        rel = str(skill_md.relative_to(ROOT))
        name, desc = parse_frontmatter(skill_md)
        if name != skill_md.parent.name:
            errors.append(f"{rel}: name {name!r} != folder {skill_md.parent.name!r}")
        if not desc:
            errors.append(f"{rel}: empty description")
        elif len(desc) > 1024:
            errors.append(f"{rel}: description length {len(desc)} > 1024")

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

    # 5. Private/internal leak scan across skills/.
    for path in sorted(SKILLS_DIR.rglob("*")):
        if not path.is_file() or path.suffix not in (".md", ".py", ".sh", ".json", ".yaml", ".yml", ".mplstyle"):
            continue
        rel = str(path.relative_to(ROOT))
        if rel in LEAK_SKIP_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for label, pattern in LEAK_PATTERNS:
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
