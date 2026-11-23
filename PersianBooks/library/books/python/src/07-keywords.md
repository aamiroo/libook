# فصل ۷: واژه‌های کلیدی و نویسه‌های گریز

واژه‌های کلیدی بخشی از دستور زبان پایتون‌اند و نمی‌توان از آن‌ها به‌عنوان شناسه استفاده کرد. فهرست دقیق به نسخهٔ پایتون وابسته است:

```python
import keyword
print(keyword.kwlist)
```

## دسته‌بندی آموزشی

| گروه | واژه‌ها و کاربرد |
|---|---|
| شرط و حلقه | `if`، `elif`، `else`، `for`، `while`، `break`، `continue` |
| تعریف و بازگشت | `def`، `return`، `yield`، `lambda` |
| کلاس و شیء | `class`، `del`، `pass` |
| استثناها | `try`، `except`، `finally`، `raise`، `assert` |
| واردکردن | `import`، `from`، `as` |
| منطق و عضویت | `and`، `or`، `not`، `in`، `is` |
| دامنهٔ نام | `global`، `nonlocal` |
| مدیریت منبع | `with` |
| مقدارهای ویژه | `True`، `False`، `None` |
| ناهمگام | `async`، `await` |

## چند واژه در عمل

```python
try:
    value = int("42")
except ValueError:
    print("ورودی عددی نیست")
else:
    print(value)
finally:
    print("پایان عملیات")
```

`with` برای مدیریت منابعی مانند فایل مناسب است:

```python
with open("notes.txt", encoding="utf-8") as file:
    content = file.read()
```

## نویسه‌های گریز

| دنباله | معنا |
|---|---|
| `\n` | رفتن به خط بعد |
| `\t` | تب |
| `\\` | بک‌اسلش |
| `\'` و `\"` | کوتیشن |
| `\r` | بازگشت مکان‌نما |
| `\b` | پس‌رفت |

برای مسیرها یا الگوهای دارای بک‌اسلش می‌توان از رشتهٔ خام استفاده کرد:

```python
path = r"C:\Users\Public\notes"
```
