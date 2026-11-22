# اضافه کردن کتاب جدید

کتابخانه از یک فهرست سادهٔ JSON به نام `library/books.json` استفاده میکند. برای اضافه کردن کتاب جدید، کافی است چهار کار انجام دهید. نیازی به تغییر ساختار کلی یا کددنویسی نیست.

## ۱. ساخت دایرکتوری کتاب

```text
library/books/<book-id>/
├── book.toml
└── src/
    ├── SUMMARY.md
    └── ... فصلها و تصاویر
```

`book-id` باید انگلیسی، کوتاه و بدون فاصله باشد؛ مثلاً `python` یا `networking`.

## ۲. تنظیمات mdBook

نمونهٔ `book.toml`:

```toml
[book]
title = "نام کتاب"
authors = ["نویسنده"]
language = "fa"
text-direction = "rtl"
src = "src"

[output.html]
default-theme = "light"
preferred-dark-theme = "navy"
additional-css = ["../../theme/custom.css"]
additional-js = ["../../theme/custom.js"]
git-repository-url = ""

[output.html.search]
enable = true
```

> نکته: فایلهای تم مشترک در `library/theme/` قرار دارند. اگر کتاب جدید تم مخصوص خودش را میخواهد، مسیر همان تم را در `additional-css` بدهید.

## ۳. ساخت فهرست فصلها

در `src/SUMMARY.md` فقط از لینکهای نسبی به فایلهای `.md` داخل همان کتاب استفاده کنید. اسکریپت فهرستساز این فهرست را برای خوانندهٔ کتابخانه هم تولید میکند.

```markdown
# Summary

- [فصل اول](./chapter-1.md)
  - [بخش اول](./section-1.md)
```

## ۴. ثبت کتاب در فهرست

یک شیء به آرایهٔ `books` در `library/books.json` اضافه کنید:

```json
{
  "id": "python",
  "title": "آموزش پایتون",
  "subtitle": "توضیح کوتاه",
  "description": "توضیح کاملتر برای نمایش در کاتالوگ",
  "language": "fa",
  "direction": "rtl",
  "status": "published",
  "topics": ["برنامهنویسی", "پایتون"],
  "sources": [],
  "path": "library/books/python",
  "engine": "mdbook",
  "output": "book"
}
```

## ساخت و اعتبارسنجی

از ریشهٔ `PersianBooks/`:

```bash
./scripts/build-books.sh
```

این اسکریپت:

1. دادهٔ کاتالوگ و فهرستها را بازتولید میکند.
2. تک تک کتابها را با mdBook میسازد.
3. لینکها، تصاویر منبع و ساختهشده، شاخص جستجو، RTL، فهرستها و خروجی ساختهشده را بررسی میکند.
4. نتیجه را در `analysis/VALIDATION.md` مینویسد.

اگر تصویری در منبع وجود ندارد یا معتبر نیست، متن جایگزین آشکار («تصویر منبع … معتبر نیست و درج نشد») درج شود؛ نباید تصویر دیگری ساخت. همهٔ ادعاهای قدیمی یا ناسازگار هم با برچسب «بازبینی لازم» نگه داشته شوند.

برای ساخت فقط یک کتاب:

```bash
cd library/books/<book-id>
mdbook build
cd ../../..
python3 scripts/prepare_catalog.py
python3 scripts/validate.py
```

## قوانین مهم

- هر کتاب مستقل است؛ نباید فصلهای آن وارد کتاب دیگری شوند.
- منابع و تصاویر هر کتاب داخل همان دایرکتوری کتاب نگه داشته شوند.
- فهرست کاتالوگ تنها مرجع ثبت کتاب است؛ از ویرایش دستی `books.js` و `toc.js` خودداری کنید، چون بازتولید میشوند.
