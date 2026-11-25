#!/usr/bin/env python3
"""Generate the mdBook-based library home, catalog and book detail pages."""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_SRC = ROOT / "catalog" / "src"
CATALOG_COVERS = CATALOG_SRC / "covers"


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def cover_source(book: dict) -> Path | None:
    cover = book.get("cover")
    if not cover:
        return None
    cover = str(cover).lstrip("./")
    base = ROOT / book["path"]
    candidates = [base / cover, base / "src" / cover]
    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate
    return None


def cover_catalog_path(book: dict) -> Path | None:
    source = cover_source(book)
    if source is None:
        return None
    safe_id = re.sub(r"[^a-z0-9_-]", "-", str(book.get("id", "book")).lower())
    return CATALOG_COVERS / f"{safe_id}-{source.name}"


def book_cover(book: dict, detail: bool = False) -> str:
    cover = book.get("cover")
    if cover:
        target = cover_catalog_path(book)
        src_name = target.name if target else Path(str(cover)).name
        src = esc(("../" if detail else "") + f"covers/{src_name}")
        return f'<img src="{src}" alt="جلد {esc(book["title"])}">'
    return '<span aria-hidden="true">کتاب</span>'


def render_card(book: dict) -> str:
    bid = esc(book["id"])
    title = esc(book["title"])
    subtitle = esc(book.get("subtitle", ""))
    description = esc(book.get("description", ""))
    topics = "".join(f'<span class="book-topic">{esc(topic)}</span>' for topic in book.get("topics", []))
    status = "<span class=\"book-topic\">در دست انتشار</span>" if book.get("status") == "draft" else ""
    return f'''<article class="book-card" data-book-card>
  <a class="book-card__cover" href="books/{bid}.html" aria-label="مشاهدهٔ {title}">{book_cover(book)}</a>
  <h2><a href="books/{bid}.html">{title}</a></h2>
  {f'<p class="book-card__subtitle">{subtitle}</p>' if subtitle else ''}
  <p class="book-card__description">{description}</p>
  <div class="book-card__topics">{topics}{status}</div>
  <a class="book-card__action" href="books/{bid}.html">مشاهدهٔ کتاب <span aria-hidden="true">←</span></a>
</article>'''


def render_detail(book: dict) -> str:
    bid = esc(book["id"])
    title = esc(book["title"])
    subtitle = esc(book.get("subtitle", ""))
    description = esc(book.get("description", ""))
    authors = "، ".join(book.get("authors", [])) or "ثبت نشده"
    language = esc(book.get("language", "fa"))
    topics = "".join(f'<span class="book-topic">{esc(topic)}</span>' for topic in book.get("topics", []))
    status = "در دست انتشار" if book.get("status") == "draft" else "منتشرشده"
    return f'''<div class="book-detail">
  <div class="book-detail__cover">{book_cover(book, detail=True)}</div>
  <div>
    {f'<p class="book-card__subtitle">{subtitle}</p>' if subtitle else ''}
    <p>{description}</p>
    <p class="book-detail__meta">نویسنده: {esc(authors)} · زبان: {language} · وضعیت: {status}</p>
    <div class="book-detail__topics">{topics}</div>
    <div class="book-detail__actions">
      <a class="library-primary-link" href="{bid}/index.html">شروع مطالعه <span aria-hidden="true">←</span></a>
      <a class="library-secondary-link" href="../catalog.html">بازگشت به فهرست کتاب‌ها</a>
    </div>
  </div>
</div>

## دربارهٔ کتاب

{description}

## ساختار کتاب

فهرست فصل‌ها و بخش‌های این کتاب در محیط مطالعهٔ آن در دسترس است. با انتخاب «شروع مطالعه» وارد نسخهٔ ساخته‌شده با mdBook می‌شوید.
'''


def main() -> None:
    data = json.loads((ROOT / "library" / "books.json").read_text(encoding="utf-8"))
    books = data.get("books", [])
    CATALOG_SRC.mkdir(parents=True, exist_ok=True)
    books_dir = CATALOG_SRC / "books"
    books_dir.mkdir(parents=True, exist_ok=True)
    CATALOG_COVERS.mkdir(parents=True, exist_ok=True)

    expected_ids = {book.get("id") for book in books if isinstance(book.get("id"), str)}
    for stale in books_dir.glob("*.md"):
        if stale.stem not in expected_ids:
            stale.unlink()

    expected_covers: set[Path] = set()
    summary = ["# Summary", "", "- [صفحهٔ اصلی](README.md)", "- [فهرست کتاب‌ها](catalog.md)"]
    for book in books:
        bid = book["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", bid):
            raise SystemExit(f"invalid book id: {bid!r}; use lowercase ASCII letters, digits, _ or -")
        if book.get("cover"):
            source = cover_source(book)
            target = cover_catalog_path(book)
            if source is None or target is None:
                raise SystemExit(f"cover not found for book {bid}: {book.get('cover')}")
            shutil.copy2(source, target)
            expected_covers.add(target)
        summary.append(f"  - [{book['title']}] (books/{bid}.md)".replace("] (", "]("))
        (books_dir / f"{bid}.md").write_text(
            f"# {book['title']}\n\n" + render_detail(book), encoding="utf-8"
        )
    for stale in CATALOG_COVERS.iterdir():
        if stale.is_file() and stale not in expected_covers:
            stale.unlink()
    (CATALOG_SRC / "SUMMARY.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    cards = "\n".join(render_card(book) for book in books)
    catalog = f'''# فهرست کتاب‌ها

<p class="catalog-intro">کتاب موردنظرت را جست‌وجو کن یا شیوهٔ نمایش فهرست را تغییر بده.</p>

<div class="catalog-toolbar">
  <input class="catalog-search" type="search" placeholder="جست‌وجو در عنوان، توضیحات و موضوع‌ها…" aria-label="جست‌وجو در کتاب‌ها" data-catalog-search>
  <div class="catalog-view-toggle" role="group" aria-label="شیوهٔ نمایش کتاب‌ها">
    <button type="button" data-view-mode="grid" aria-pressed="true">نمای شبکه‌ای</button>
    <button type="button" data-view-mode="list" aria-pressed="false">نمای فهرستی</button>
  </div>
  <span class="catalog-count" data-catalog-count role="status" aria-live="polite">{len(books)} کتاب</span>
</div>

<div class="book-grid" data-book-grid>
{cards}
</div>
<p class="catalog-empty" data-catalog-empty role="status" aria-live="polite" hidden></p>
'''
    (CATALOG_SRC / "catalog.md").write_text(catalog, encoding="utf-8")
    print(f"generated mdBook catalog for {len(books)} book(s)")


if __name__ == "__main__":
    main()
