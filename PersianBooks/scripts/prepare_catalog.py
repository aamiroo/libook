#!/usr/bin/env python3
"""Generate static JS catalog data and per-book TOCs from books.json.

Static JS files keep the catalog usable from a plain file:// open, no server.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"^\s*(\s*)-\s+\[([^\]]+)\]\(([^)]+)\)\s*$")


def parse_toc(summary: Path) -> list[dict]:
    if not summary.exists():
        return []
    roots: list[dict] = []
    stack: list[tuple[int, list[dict]]] = [(-1, roots)]
    for line in summary.read_text(encoding="utf-8").splitlines():
        m = LINK.match(line)
        if not m:
            continue
        indent = len(m.group(1).replace("\t", "    ")) // 2
        title, file = m.group(2).strip(), m.group(3).strip()
        if file.startswith(("http://", "https://", "#")):
            continue
        file = re.sub(r"\.md$", ".html", file)
        while stack and stack[-1][0] >= indent:
            stack.pop()
        siblings = stack[-1][1] if stack else roots
        entry = {"title": title, "file": file, "children": []}
        siblings.append(entry)
        stack.append((indent, entry["children"]))
    return roots


def main() -> None:
    data = json.loads((ROOT / "library" / "books.json").read_text(encoding="utf-8"))
    catalog = {"library": data["library"], "books": data["books"]}
    (ROOT / "frontend" / "catalog").mkdir(parents=True, exist_ok=True)
    (ROOT / "frontend" / "catalog" / "books.js").write_text(
        "window.PERSIAN_BOOKS = " + json.dumps(catalog, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    tocs = {}
    for book in data["books"]:
        toc = parse_toc(ROOT / book["path"] / "src" / "SUMMARY.md")
        tocs[book["id"]] = toc
        target = ROOT / "frontend" / "catalog" / "toc" / f"{book['id']}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(toc, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "frontend" / "reader").mkdir(parents=True, exist_ok=True)
    (ROOT / "frontend" / "reader" / "toc.js").write_text(
        "window.PERSIAN_TOC = " + json.dumps(tocs, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(f"catalog data for {len(data['books'])} book(s) written")


if __name__ == "__main__":
    main()
