#!/usr/bin/env python3
"""List the labels of a report HTML file, or dump its text, for a terminology check.

Usage: list_labels.py report.html           # labels grouped by kind
       list_labels.py report.html --text    # tag-stripped text, one block per line

Labels are the title, subtitle, section and attachment headings, table and figure captions, figure box headings, column headers,
row labels (td.k) and bold bracketed lead-ins such as "(현황)". The text dump keeps <code> content in backticks
so identifier-aware lints still see it as code. Standard library only.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK_TAGS = {"li", "tr", "h1", "h2", "h3", "div", "p", "td", "th", "table", "ul", "ol", "section"}
SKIP_TAGS = {"style", "script", "title"}


class Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, str]] = []
        self.labels: dict[str, list[str]] = {}
        self.buffers: list[tuple[str, int, list[str]]] = []
        self.text: list[str] = []
        self.line: list[str] = []

    def kind(self, tag: str, classes: str) -> str | None:
        names = classes.split()
        if tag == "h1":
            return "title"
        if tag == "div" and "pre" in names:
            return "subtitle"
        if tag == "h2":
            return "section heading"
        if tag == "h3":
            return "attachment heading"
        if tag == "div" and ("tcap" in names or "cap" in names or "fcap" in names):
            return "caption"
        if tag == "div" and "hd" in names:
            return "figure box heading"
        if tag == "th":
            return "column header"
        if tag == "td" and "k" in names:
            return "row label"
        if tag == "b":
            return "bold"
        return None

    def flush_line(self) -> None:
        line = re.sub(r"\s+", " ", "".join(self.line)).strip()
        if line:
            self.text.append(line)
        self.line = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = dict(attrs).get("class") or ""
        if tag == "br":
            self.line.append(" ")
            for _, _, parts in self.buffers:
                parts.append(" ")
            return
        self.stack.append((tag, classes))
        if tag == "span" and "tx" in classes.split():
            self.line.append(" ")
            for _, _, parts in self.buffers:
                parts.append(" ")
        if tag in BLOCK_TAGS:
            self.flush_line()
        if tag == "code":
            self.line.append("`")
        kind = self.kind(tag, classes)
        if kind:
            self.buffers.append((kind, len(self.stack), []))

    def handle_endtag(self, tag: str) -> None:
        while self.stack:
            depth = len(self.stack)
            popped, _ = self.stack.pop()
            if self.buffers and self.buffers[-1][1] == depth:
                kind, _, parts = self.buffers.pop()
                value = re.sub(r"\s+", " ", "".join(parts)).strip()
                if kind == "bold":
                    if re.fullmatch(r"\(.+\)", value):
                        self.labels.setdefault("bracketed lead-in", []).append(value)
                elif value:
                    self.labels.setdefault(kind, []).append(value)
            if popped == "code":
                self.line.append("`")
            if popped == tag:
                break
        if tag in BLOCK_TAGS:
            self.flush_line()

    def handle_data(self, data: str) -> None:
        if any(tag in SKIP_TAGS for tag, _ in self.stack):
            return
        self.line.append(data)
        for _, _, parts in self.buffers:
            parts.append(data)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):  # Korean output through a pipe on non-Korean Windows
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]
    if len(args) != 1:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    path = Path(args[0])
    if not path.is_file():
        print(f"error: {path} is not a file", file=sys.stderr)
        return 1
    collector = Collector()
    collector.feed(path.read_text(encoding="utf-8"))
    collector.close()
    collector.flush_line()
    if "--text" in sys.argv[1:]:
        print("\n".join(collector.text))
        return 0
    order = ("title", "subtitle", "section heading", "attachment heading", "caption", "figure box heading", "column header", "row label", "bracketed lead-in")
    for kind in order:
        values = collector.labels.get(kind, [])
        if not values:
            continue
        print(f"[{kind}] {len(values)}")
        seen: set[str] = set()
        for value in values:
            if value not in seen:
                seen.add(value)
                print(f"  {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
