# فصل ۵: دستورهای شرطی و جریان کنترل

## شرط if / elif / else

```python
temperature = 24
if temperature >= 30:
    status = "hot"
elif temperature >= 18:
    status = "comfortable"
else:
    status = "cold"
```

شرط‌ها به ترتیب بررسی می‌شوند و نخستین شاخه‌ای که شرطش درست باشد اجرا می‌شود.

## حلقهٔ for

حلقهٔ `for` روی اعضای یک iterable حرکت می‌کند:

```python
for language in ["Python", "Rust", "Go"]:
    print(language)

for number in range(3):
    print(number)  # 0, 1, 2
```

پارامتر پایانی `range` در خروجی وارد نمی‌شود.

## break و continue

`break` حلقهٔ نزدیک‌تر را پایان می‌دهد. `continue` ادامهٔ بدنهٔ فعلی را رد می‌کند و به دور بعد می‌رود:

```python
for number in range(10):
    if number == 5:
        break
    if number % 2 == 0:
        continue
    print(number)
```

## else در حلقه و while

بخش `else` حلقه زمانی اجرا می‌شود که حلقه عادی تمام شود و با `break` قطع نشده باشد:

```python
for number in range(2, 5):
    if number == 10:
        break
else:
    print("مقدار پیدا نشد")
```

تا زمانی که شرط `while` درست باشد، بدنه تکرار می‌شود:

```python
attempts = 0
while attempts < 3:
    print("Trying...")
    attempts += 1
```

شرط و تغییر متغیرهای مرتبط را با دقت طراحی کنید تا حلقهٔ بی‌نهایت ناخواسته ایجاد نشود. `pass` دستور خالی است و برای بدنهٔ موقت استفاده می‌شود؛ برای ردکردن یک دور حلقه از `continue` استفاده کنید.
