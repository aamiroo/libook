# اضافه کردن کتاب جدید

اطلاعات کتابخانه از فایل `library/books.json` خوانده می‌شود. هر کتاب یک mdBook مستقل است؛ صفحهٔ معرفی و کارت آن در فهرست کتاب‌ها به‌صورت خودکار از اطلاعات همین فایل ساخته می‌شود.

## ۱. ساخت پوشهٔ کتاب

```text
library/books/<book-id>/
├── book.toml
└── src/
    ├── SUMMARY.md
    ├── README.md
    └── ... فصل‌ها و تصاویر
```

`book-id` باید یکتا، انگلیسی، کوتاه و بدون فاصله باشد؛ مانند `python` یا `networking`.

## ۲. تنظیم mdBook

نمونهٔ `book.toml`:

```toml
[book]
title = "نام کتاب"
authors = ["نام نویسنده"]
language = "fa"
text-direction = "rtl"
src = "src"

[output.html]
default-theme = "light"
preferred-dark-theme = "navy"
additional-css = ["theme/custom.css"]
additional-js = ["theme/custom.js"]

[output.html.search]
enable = true
```

قالب مرجع مطالعه در `library/theme/` قرار دارد. اسکریپت ساخت، فایل‌های آن را پیش از Build به پوشهٔ `theme/` هر کتاب کپی می‌کند؛ بنابراین مسیرهای داخل `book.toml` در محدودهٔ همان mdBook باقی می‌مانند. در صورت نیاز می‌توان برای یک کتاب CSS یا JavaScript اختصاصی تعریف کرد.

برای کتاب انگلیسی، تنظیم زبان و جهت را متناسب با محتوای همان کتاب قرار دهید:

```toml
[book]
language = "en"
text-direction = "ltr"
```

قالب مشترک مطالعه از جهت تعیین‌شده در `book.toml` پیروی می‌کند؛ بنابراین کتاب‌های فارسی و انگلیسی می‌توانند در یک کتابخانه کنار هم قرار بگیرند.

## ۳. ساخت فهرست فصل‌ها

در `src/SUMMARY.md` لینک نسبی به فایل‌های Markdown همان کتاب قرار دهید:

```markdown
# Summary

- [معرفی کتاب](./README.md)
- [فصل اول](./chapter-1.md)
  - [بخش اول](./section-1.md)
```

## ۴. ثبت در کتابخانه

یک شیء به آرایهٔ `books` در `library/books.json` اضافه کنید:

```json
{
  "id": "python",
  "title": "آموزش پایتون",
  "subtitle": "توضیح کوتاه کتاب",
  "description": "توضیح کامل برای صفحهٔ معرفی و فهرست کتاب‌ها.",
  "authors": ["نام نویسنده"],
  "language": "fa",
  "direction": "rtl",
  "status": "published",
  "topics": ["برنامه‌نویسی", "پایتون"],
  "sources": [],
  "path": "library/books/python"
}
```

فیلدهای `id`، `title`، `description` و `path` ضروری هستند. `subtitle`، `authors` و `topics` برای نمایش اطلاعات تکمیلی استفاده می‌شوند. برای کتاب در حال آماده‌سازی می‌توان `status` را روی `draft` قرار داد.

## ۵. ساخت کل سایت

از ریشهٔ `PersianBooks/` اجرا کنید:

```bash
./scripts/build-books.sh
```

فرایند ساخت:

1. صفحات mdBook کتابخانه و معرفی کتاب‌ها را از `books.json` تولید می‌کند.
2. mdBook مرکزی را برای صفحهٔ اصلی، فهرست و صفحات معرفی می‌سازد.
3. هر کتاب را با mdBook در مسیر مستقل خودش می‌سازد.
4. ساختار، لینک‌ها، تصاویر، خروجی‌ها و تنظیم RTL را اعتبارسنجی می‌کند.

خروجی نهایی در `public/` قرار می‌گیرد. برای اجرای محلی:

```bash
python3 -m http.server 8081 --directory public
```

## نکته‌ها

- از ویرایش دستی فایل‌های تولیدشده در `catalog/src/books/` و `catalog/src/catalog.md` خودداری کنید؛ اسکریپت آن‌ها را از `library/books.json` بازتولید می‌کند.
- محتوای اصلی هر کتاب فقط در پوشهٔ `library/books/<book-id>/src/` نگهداری می‌شود.
- هر کتاب مستقل است و فصل‌هایش نباید به‌صورت خودکار وارد کتاب دیگری شوند.
- پوشهٔ `public/` خروجی ساخت است؛ تغییرات را در فایل‌های منبع اعمال کنید و دوباره Build بگیرید.
