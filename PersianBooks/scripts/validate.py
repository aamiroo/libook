#!/usr/bin/env python3
"""Validate source links, book builds, RTL config, catalog data and TOCs."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
LINK = re.compile(r"^\s*(\s*)-\s+\[([^\]]+)\]\(([^)]+)\)\s*$")
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)")
MD_IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
HTML_SRC = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)", re.I)
IMAGE_MAGIC = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff", b"GIF87a", b"GIF89a")

errors: list[str] = []
checks: list[str] = []


def ok(message: str) -> None:
    checks.append(message)


def fail(message: str) -> None:
    errors.append(message)


def check_book(book: dict) -> None:
    bid = book["id"]
    base = ROOT / book["path"]
    src = base / "src"
    built = base / book.get("output", "book")
    toml = base / "book.toml"
    if not toml.exists():
        fail(f"[{bid}] missing book.toml")
        return
    cfg = toml.read_text(encoding="utf-8")
    if 'language = "fa"' not in cfg or 'text-direction = "rtl"' not in cfg:
        fail(f"[{bid}] book.toml must set language=fa and text-direction=rtl")
    else:
        ok(f"[{bid}] mdBook RTL configuration")
    summary = src / "SUMMARY.md"
    if not summary.exists():
        fail(f"[{bid}] missing src/SUMMARY.md")
        return

    toc_entries: list[tuple[str, str]] = []
    for line in summary.read_text(encoding="utf-8").splitlines():
        m = LINK.match(line)
        if not m:
            continue
        target, title = m.group(3).strip(), m.group(2).strip()
        if target.startswith(("http://", "https://", "#")):
            continue
        md = src / target
        if not md.exists():
            fail(f"[{bid}] SUMMARY link missing: {target}")
        else:
            toc_entries.append((title, target))
    ok(f"[{bid}] SUMMARY links: {len(toc_entries)} resolved")

    images = 0
    links = 0
    for md in src.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        if md.name not in {"SUMMARY.md", "92-source-attribution.md"}:
            if re.search(r"^> منبع:", text, re.M):
                fail(f"[{bid}] inline source attribution remains in reading chapter: {md.name}")
            if "chapter-grid" in text or "book-hero" in text:
                fail(f"[{bid}] legacy source aggregator markup remains: {md.name}")
        for target in MD_IMG.findall(text) + HTML_SRC.findall(text):
            if target.startswith(("http://", "https://", "//", "data:")):
                continue
            images += 1
            if not (md.parent / target.lstrip("/")).exists():
                fail(f"[{bid}] broken image in {md.relative_to(src)}: {target}")
        for target in MD_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "irc:", "#")):
                continue
            links += 1
            clean = target.split("#", 1)[0]
            if clean and not (md.parent / clean).exists():
                fail(f"[{bid}] broken link in {md.relative_to(src)}: {target}")
    ok(f"[{bid}] local links: {links} checked; images: {images} checked")

    if not (built / "index.html").exists():
        fail(f"[{bid}] build output missing: {(built / 'index.html').relative_to(ROOT)}")
    else:
        html = (built / "index.html").read_text(encoding="utf-8", errors="replace")
        if 'dir="rtl"' not in html and "direction: rtl" not in html:
            fail(f"[{bid}] built HTML has no RTL marker")
        else:
            ok(f"[{bid}] built HTML has RTL marker")
        search_indexes = list(built.glob("searchindex*.js")) + list(built.glob("searchindex*.json"))
        if not search_indexes:
            fail(f"[{bid}] search index missing")
        else:
            ok(f"[{bid}] search index present: {search_indexes[0].name}")
        built_images = 0
        for page in built.rglob("*.html"):
            for src in HTML_SRC.findall(page.read_text(encoding="utf-8", errors="replace")):
                if src.startswith(("http://", "https://", "//", "data:")):
                    continue
                built_images += 1
                image = page.parent / src.lstrip("/")
                if not image.exists():
                    fail(f"[{bid}] broken built image in {page.name}: {src}")
                    continue
                head = image.read_bytes()[:512]
                if not (head.startswith(IMAGE_MAGIC) or b"<svg" in head.lower()):
                    fail(f"[{bid}] invalid built image in {page.name}: {src}")
        ok(f"[{bid}] built images: {built_images} checked")

    toc_file = ROOT / "frontend" / "catalog" / "toc" / f"{bid}.json"
    if not toc_file.exists():
        fail(f"[{bid}] catalog TOC missing")
    else:
        entries = json.loads(toc_file.read_text(encoding="utf-8"))

        def walk(nodes: list[dict]) -> int:
            count = 0
            for node in nodes:
                count += 1
                html_file = built / node["file"]
                if not html_file.exists():
                    fail(f"[{bid}] TOC target missing: {node['file']}")
                count += walk(node.get("children", []))
            return count

        ok(f"[{bid}] catalog TOC: {walk(entries)} entries checked")


def main() -> int:
    data = json.loads((ROOT / "library" / "books.json").read_text(encoding="utf-8"))
    ok(f"registry: {len(data['books'])} book(s)")
    for book in data["books"]:
        check_book(book)

    books_js = ROOT / "frontend" / "catalog" / "books.js"
    toc_js = ROOT / "frontend" / "reader" / "toc.js"
    if not books_js.exists() or not toc_js.exists():
        fail("generated catalog JS files missing; run scripts/prepare_catalog.py")
    else:
        ok("catalog and reader static data present")
    for page in ("frontend/catalog/index.html", "frontend/reader/index.html", "index.html"):
        if not (ROOT / page).exists():
            fail(f"missing page: {page}")
    ok("catalog, reader and library landing pages present")

    lines = ["# Validation results", "", "Status: " + ("PASS" if not errors else "FAIL"), "",
             "## Checks", ""]
    lines += [f"- {c}" for c in checks]
    if errors:
        lines += ["", "## Failures", ""] + [f"- {e}" for e in errors]
    report = WORKSPACE / "analysis" / "VALIDATION.md"
    report.parent.mkdir(exist_ok=True)
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"validation {'PASS' if not errors else 'FAIL'}: {len(checks)} checks, {len(errors)} errors")
    print(f"report: {report}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
