#!/usr/bin/env python3
"""Validate mdBook sources, generated library pages and built output."""
from __future__ import annotations

import json
import re
import sys
import tomllib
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
    built = ROOT / "public" / "books" / bid
    toml = base / "book.toml"
    if not toml.exists():
        fail(f"[{bid}] missing book.toml")
        return
    cfg = tomllib.loads(toml.read_text(encoding="utf-8"))
    book_cfg = cfg.get("book", {})
    html_cfg = cfg.get("output", {}).get("html", {})
    language = book_cfg.get("language")
    direction = book_cfg.get("text-direction", "ltr")
    if not language or direction not in {"ltr", "rtl"}:
        fail(f"[{bid}] book.toml must define a language and a valid text-direction")
    else:
        ok(f"[{bid}] mdBook language/direction: {language}/{direction}")
    additional_css = html_cfg.get("additional-css", [])
    if "theme/custom.css" not in additional_css:
        fail(f"[{bid}] does not use the shared reader theme")
    else:
        ok(f"[{bid}] shared reader theme configured")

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
                fail(f"[{bid}] inline source attribution remains: {md.name}")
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

    built_index = built / "index.html"
    if not built_index.exists():
        fail(f"[{bid}] build output missing: {built_index.relative_to(ROOT)}")
    else:
        html = built_index.read_text(encoding="utf-8", errors="replace")
        direction_marker = f'dir="{direction}"'
        if direction_marker not in html and f"direction: {direction}" not in html:
            fail(f"[{bid}] built HTML does not match configured direction ({direction})")
        else:
            ok(f"[{bid}] built HTML direction matches {direction}")
        search_indexes = list(built.glob("searchindex*.js")) + list(built.glob("searchindex*.json"))
        if not search_indexes:
            fail(f"[{bid}] search index missing")
        else:
            ok(f"[{bid}] search index present")
        built_images = 0
        for page in built.rglob("*.html"):
            for image_src in HTML_SRC.findall(page.read_text(encoding="utf-8", errors="replace")):
                if image_src.startswith(("http://", "https://", "//", "data:")):
                    continue
                built_images += 1
                image = page.parent / image_src.lstrip("/")
                if not image.exists():
                    fail(f"[{bid}] broken built image in {page.name}: {image_src}")
                    continue
                head = image.read_bytes()[:512]
                if not (head.startswith(IMAGE_MAGIC) or b"<svg" in head.lower()):
                    fail(f"[{bid}] invalid built image in {page.name}: {image_src}")
        ok(f"[{bid}] built images: {built_images} checked")


def main() -> int:
    data = json.loads((ROOT / "library" / "books.json").read_text(encoding="utf-8"))
    books = data.get("books", [])
    if len(books) < 1:
        fail("registry: at least one book is required")
    else:
        ok(f"registry: {len(books)} book(s)")
    for book in books:
        check_book(book)

    catalog_toml = ROOT / "catalog" / "book.toml"
    catalog_summary = ROOT / "catalog" / "src" / "SUMMARY.md"
    catalog_md = ROOT / "catalog" / "src" / "catalog.md"
    home_md = ROOT / "catalog" / "src" / "README.md"
    for path in (catalog_toml, catalog_summary, catalog_md, home_md):
        if not path.exists():
            fail(f"missing mdBook library file: {path.relative_to(ROOT)}")
    if all(path.exists() for path in (catalog_toml, catalog_summary, catalog_md, home_md)):
        ok("library home and catalog are mdBook sources")
        summary_text = catalog_summary.read_text(encoding="utf-8")
        catalog_text = catalog_md.read_text(encoding="utf-8")
        for book in books:
            bid = book["id"]
            detail = ROOT / "catalog" / "src" / "books" / f"{bid}.md"
            if not detail.exists():
                fail(f"catalog detail page missing: books/{bid}.md")
            if f"books/{bid}.html" not in catalog_text:
                fail(f"catalog card missing for {bid}")
            if f"books/{bid}.md" not in summary_text:
                fail(f"catalog navigation missing detail page for {bid}")
        ok(f"catalog cards and detail pages: {len(books)} checked")

    catalog_output = ROOT / "public" / "index.html"
    if not catalog_output.exists():
        fail("mdBook library output missing: public/index.html")
    else:
        page = catalog_output.read_text(encoding="utf-8", errors="replace")
        if 'dir="rtl"' not in page and "direction: rtl" not in page:
            fail("library output has no RTL marker")
        else:
            ok("library output has RTL marker")
        for book in books:
            detail_output = ROOT / "public" / "books" / f"{book['id']}.html"
            reader_output = ROOT / "public" / "books" / book["id"] / "index.html"
            if not detail_output.exists():
                fail(f"built catalog detail missing: {detail_output.relative_to(ROOT)}")
            if not reader_output.exists():
                fail(f"built reader missing: {reader_output.relative_to(ROOT)}")
        ok("built catalog detail and reader routes checked")

        reader_roots = { (ROOT / "public" / "books" / book["id"]).resolve() for book in books }
        catalog_images = 0
        for html_page in (ROOT / "public").rglob("*.html"):
            resolved = html_page.resolve()
            if any(root == resolved or root in resolved.parents for root in reader_roots):
                continue
            for image_src in HTML_SRC.findall(html_page.read_text(encoding="utf-8", errors="replace")):
                if image_src.startswith(("http://", "https://", "//", "data:")):
                    continue
                catalog_images += 1
                image = html_page.parent / image_src.lstrip("/")
                if not image.exists():
                    fail(f"broken catalog image in {html_page.relative_to(ROOT)}: {image_src}")
                    continue
                head = image.read_bytes()[:512]
                if not (head.startswith(IMAGE_MAGIC) or b"<svg" in head.lower()):
                    fail(f"invalid catalog image in {html_page.relative_to(ROOT)}: {image_src}")
        ok(f"catalog built images: {catalog_images} checked")

    lines = ["# Validation results", "", "Status: " + ("PASS" if not errors else "FAIL"), "", "## Checks", ""]
    lines += [f"- {item}" for item in checks]
    if errors:
        lines += ["", "## Failures", ""] + [f"- {item}" for item in errors]
    report = ROOT / "public" / "VALIDATION.md"
    if report.parent.exists():
        report.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"report: {report}")
    print(f"validation {'PASS' if not errors else 'FAIL'}: {len(checks)} checks, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
