#!/usr/bin/env python3
"""Generate the mdBook-based library home, catalog and book detail pages."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_SRC = ROOT / "catalog" / "src"


def esc(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def book_cover(book: dict, detail: bool = False) -> str:
    cover = book.get("cover")
    if cover:
        # Cover paths are relative to the book's source directory and copied to the generated catalog.
        src = esc(("../" if detail else "") + str(cover).lstrip("./"))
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
    (CATALOG_SRC / "books").mkdir(parents=True, exist_ok=True)

    summary = ["# Summary", "", "- [صفحهٔ اصلی](README.md)", "- [فهرست کتاب‌ها](catalog.md)"]
    for book in books:
        bid = book["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", bid):
            raise SystemExit(f"invalid book id: {bid!r}; use lowercase ASCII letters, digits, _ or -")
        summary.append(f"  - [{book['title']}] (books/{bid}.md)".replace("] (", "]("))
        (CATALOG_SRC / "books" / f"{bid}.md").write_text(
            f"# {book['title']}\n\n" + render_detail(book), encoding="utf-8"
        )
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
  <span class="catalog-count" data-catalog-count>{len(books)} کتاب</span>
</div>

<div class="book-grid" data-book-grid>
{cards}
</div>
<p class="catalog-empty" data-catalog-empty hidden>کتابی با این عبارت پیدا نشد.</p>
'''
    (CATALOG_SRC / "catalog.md").write_text(catalog, encoding="utf-8")
    print(f"generated mdBook catalog for {len(books)} book(s)")


if __name__ == "__main__":
    main()
