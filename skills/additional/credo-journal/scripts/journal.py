#!/usr/bin/env python3
"""Append and read a research journal. Python 3.10+, standard library only.

Existing bytes are never rewritten. Exit 0 on success, 2 on usage errors.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

KINDS = ("idea", "prediction", "hindsight", "review")
HEADING = re.compile(r"^## (\d{4}-\d{2}-\d{2}) (idea|prediction|hindsight|review): (.*)$", re.M)
ID_FIELD = re.compile(r"^- prediction-id: ([0-9a-f]{32})$", re.M)
DEFAULT = Path(os.environ.get("CREDO_JOURNAL", "~/research/journal.md")).expanduser()


@dataclass(frozen=True)
class Entry:
    date: dt.date
    kind: str
    text: str
    prediction_id: str | None


def entries(path: Path) -> list[Entry]:
    text = path.read_text(encoding="utf-8")
    headings = list(HEADING.finditer(text))
    result = []
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        body = text[heading.start():end]
        ids = ID_FIELD.findall(body)
        result.append(Entry(dt.date.fromisoformat(heading[1]), heading[2], body, ids[0] if len(ids) == 1 else None))
    return result


def append(path: Path, kind: str, title: str, fields: list[str], prediction_id: str | None = None) -> int:
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {', '.join(KINDS)}")
    if not title.strip() or title.splitlines() != [title]:
        raise ValueError("title must be one non-empty line")
    if path.exists() and not path.is_file():
        raise ValueError(f"{path} is not a file")
    lines = [f"## {dt.date.today().isoformat()} {kind}: {title.strip()}"]
    if prediction_id is not None:
        if kind != "hindsight":
            raise ValueError("--prediction-id requires a hindsight entry")
        matches = sum(e.kind == "prediction" and e.prediction_id == prediction_id for e in entries(path))
        if matches != 1:
            raise ValueError("--prediction-id must match exactly one prediction")
    elif kind == "prediction":
        prediction_id = uuid4().hex
    if prediction_id:
        lines.append(f"- prediction-id: {prediction_id}")
    for field in fields:
        key, sep, value = field.partition("=")
        if not sep or not key.strip() or field.splitlines() != [field]:
            raise ValueError("--field needs a single key=value line")
        if key.strip() == "prediction-id" or ":" in key:
            raise ValueError("invalid or reserved field name")
        lines.append(f"- {key.strip()}: {value.strip()}")
    path.parent.mkdir(parents=True, exist_ok=True)
    previous = path.read_bytes() if path.exists() else b""
    gap = ""
    if previous and not previous.endswith(b"\n\n"):
        gap = "\n" if previous.endswith(b"\n") else "\n\n"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(gap + "\n".join(lines) + "\n\n")
    print(f"appended\t{path}\t{lines[0]}")
    if prediction_id:
        print(f"prediction-id\t{prediction_id}")
    return 0


def read(path: Path, older_than: int | None, kind: str | None, pending: bool = False) -> int:
    if not path.is_file():
        raise ValueError(f"{path} does not exist")
    if pending and kind not in (None, "prediction"):
        raise ValueError("--pending selects only predictions")
    cutoff = dt.date.today() - dt.timedelta(days=older_than) if older_than is not None else None
    records = entries(path)
    # Resolve links before applying date filters. Recent hindsight can close an older prediction.
    counts = Counter(e.prediction_id for e in records if e.kind == "prediction")
    linked = {e.prediction_id for e in records if e.kind == "hindsight" and e.prediction_id}
    shown = 0
    for entry in records:
        if (cutoff is not None and entry.date > cutoff) or (kind and entry.kind != kind):
            continue
        if pending:
            if entry.kind != "prediction":
                continue
            if entry.prediction_id in linked and counts[entry.prediction_id] == 1:
                continue
        print(entry.text, end="" if entry.text.endswith("\n") else "\n")
        shown += 1
    print(f"summary\t{shown} entr{'y' if shown == 1 else 'ies'} shown", file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Append-only research journal.")
    ap.add_argument("--path", type=Path, default=DEFAULT, help=f"journal file (default {DEFAULT})")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("append", help="append one dated entry")
    a.add_argument("--kind", required=True, help="idea | prediction | hindsight | review")
    a.add_argument("--title", required=True)
    a.add_argument("--field", action="append", default=[], help="key=value (repeatable)")
    a.add_argument("--prediction-id", help="link a hindsight entry to an existing prediction")
    r = sub.add_parser("read", help="print entries")
    r.add_argument("--older-than", type=int, help="only entries dated at least N days ago")
    r.add_argument("--kind", help="only this kind")
    r.add_argument("--pending", action="store_true", help="predictions without explicitly linked hindsight")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "append":
            return append(args.path, args.kind, args.title, args.field, args.prediction_id)
        return read(args.path, args.older_than, args.kind, args.pending)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
