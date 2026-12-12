"""Compare the contents and executable bits of two skill packages, read-only."""

from __future__ import annotations

import argparse
import hashlib
import stat
import sys
from pathlib import Path


def inventory(package: Path) -> dict[str, tuple[str, int]]:
    root = package.resolve(strict=True)
    if not (root / "SKILL.md").is_file():
        raise ValueError(f"missing SKILL.md in {package}")
    entries = {}
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root).as_posix()
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode):
            if not path.resolve(strict=True).is_relative_to(root):
                raise ValueError(f"link outside package: {name}")
            entries[name] = ("link:" + str(path.readlink()), 0)
        elif stat.S_ISREG(mode):
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            entries[name] = (digest, mode & 0o111)
        elif not stat.S_ISDIR(mode):
            raise ValueError(f"unexpected file type: {name}")
    return entries


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviewed", type=Path)
    parser.add_argument("installed", type=Path)
    args = parser.parse_args()
    try:
        expected = inventory(args.reviewed)
        actual = inventory(args.installed)
    except (OSError, ValueError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 2
    for name in sorted(expected.keys() | actual.keys()):
        if name not in actual:
            print("missing", name)
        elif name not in expected:
            print("extra", name)
        else:
            if expected[name][0] != actual[name][0]:
                print("content or link", name)
            if expected[name][1] != actual[name][1]:
                print("executable bits", name)
    if expected != actual:
        return 1
    print(f"matched {len(expected)} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
