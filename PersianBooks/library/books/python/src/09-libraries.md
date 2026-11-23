# فصل ۹: کتابخانه‌ها و ماژول‌های استاندارد

کتابخانه‌ها قابلیت‌های آماده‌ای در اختیار برنامه قرار می‌دهند. کتابخانهٔ استاندارد همراه پایتون ارائه می‌شود؛ برای بسته‌های بیرونی معمولاً از `pip` و محیط مجازی استفاده می‌شود.

## واردکردن ماژول

```python
import math
from pathlib import Path
import datetime as dt

print(math.sqrt(81))
```

واردکردن انتخابی یا نام مستعار می‌تواند کد را کوتاه کند؛ `from module import *` معمولاً خوانایی را کاهش می‌دهد.

## ماژول‌های پرکاربرد

- رشته و الگو: `string`، `re` و `io`.
- تاریخ و محاسبات: `datetime`، `decimal`، `math` و `random`.
- نمایش داده: `pprint`.
- فایل و مسیر: `pathlib`، `os` و `shutil`.
- قالب داده: `csv` و `json`.
- پایگاه داده و ماندگاری: `sqlite3` و `pickle`.
- فشرده‌سازی: `gzip`، `bz2`، `zlib` و `zipfile`.
- سیستم و خط فرمان: `sys`، `argparse` و `logging`.
- هم‌زمانی و شبکه: `threading`، `multiprocessing`، `socket`، `ssl` و `subprocess`.
- تست و عیب‌یابی: `unittest`، `pdb` و `timeit`.

نمونهٔ کار با مسیر:

```python
from pathlib import Path

path = Path("data") / "records.txt"
if path.exists():
    print(path.read_text(encoding="utf-8"))
```

`sqlite3` یک پایگاه دادهٔ رابطه‌ای سبک و مبتنی بر فایل فراهم می‌کند. `pickle` برای سریال‌سازی شیءهای پایتون است؛ دادهٔ pickle ناشناس را بارگذاری نکنید. `random` برای کاربردهای امنیتی مناسب نیست.

## یادداشت تاریخی دربارهٔ فهرست کتاب اصلی

منبع اصلی ماژول‌های قدیمی مانند `anydbm`، `popen2`، `urllib2`، `htmllib`، `cgi`، `audioop`، `hotshot`، `md5`، `sha` و `2to3` را نیز فهرست می‌کند. این نام‌ها را نباید بدون بررسی به‌عنوان توصیهٔ امروزی تلقی کرد؛ برخی حذف شده‌اند یا جایگزین‌های جدیدتری دارند.
