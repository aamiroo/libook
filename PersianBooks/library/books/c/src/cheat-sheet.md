# Cheat Sheet

A single-page, dense syntax reference. Use this for quick lookups; see the chapters for explanations.

<!-- toc -->

## Data Types

| Type | Typical Size | Range |
|---|---|---|
| `char` | 1 byte | -128 to 127 |
| `short` | 2 bytes | -32768 to 32767 |
| `int` | 4 bytes | -2^31 to 2^31-1 |
| `long` | 4 or 8 bytes | -2^31 to 2^31-1 (min) |
| `long long` | 8 bytes | -2^63 to 2^63-1 |
| `float` | 4 bytes | ~7 digits precision |
| `double` | 8 bytes | ~15 digits precision |
| `long double` | 8 or 16 bytes | ≥ double precision |
| `_Bool` / `bool` | 1 byte | 0 or 1 (`stdbool.h`) |

Prefix `unsigned` doubles the positive range; `signed` is default and explicit. Sized alternatives: `int8_t`, `int16_t`, `int32_t`, `int64_t`, and unsigned variants (`stdint.h`).

## printf / scanf Format Specifiers

| Specifier | Type |
|---|---|
| `%d` / `%i` | int |
| `%c` | char |
| `%s` | string |
| `%f` | float / double |
| `%Lf` | long double |
| `%ld` | long int |
| `%lld` | long long int |
| `%u` | unsigned int |
| `%lu` | unsigned long |
| `%llu` | unsigned long long |
| `%p` | pointer |
| `%zu` | size_t (C99) |
| `%x` / `%o` | hex / octal |

## Operators

**Arithmetic:** `+` `-` `*` `/` `%`
**Assignment:** `=` `+=` `-=` `*=` `/=` `%=` `&=` `|=` `^=` `<<=` `>>=`
**Increment/Decrement:** `++` `--` (pre and post)
**Comparison:** `==` `!=` `>` `<` `>=` `<=`
**Logical:** `&&` `||` `!`
**Bitwise:** `&` `|` `^` `<<` `>>` `~`
**Ternary:** `cond ? a : b`

### Precedence (highest → lowest)

```text
() [] . -> x++ x--
! ~ ++x --x (type) sizeof * &
* / %
+ -
<< >>
< <= > >=
== !=
&
^
|
&&
||
= op=
,
```

## Control Flow

```c
if (cond) { } else if (cond) { } else { }

switch (x) {
    case 0: /* ... */ break;
    default: /* ... */ break;
}

x = cond ? a : b; // ternary

while (cond) { }
do { } while (cond);
for (init; cond; incr) { }

break;    // exit loop/switch
continue; // next iteration
goto label; label:
```

## Pointers & Arrays

```c
int* p;          // pointer declaration
p = &i;           // address-of
*p = 5;            // dereference
int** pp = &p;     // pointer to pointer

int arr[3] = {1,2,3};
int arr2[2][2] = {{0,1},{2,3}};
int len = sizeof(arr) / sizeof(arr[0]);
```

## Strings

```c
char s[] = "Hi";           // char array, includes '\0'
char* p = "Hi";             // read-only string literal

strcat(dst, src);   // concatenate
strcpy(dst, src);   // copy
strcmp(a, b);        // compare (0 = equal)
strlen(s);           // length excluding '\0'
```

| Escape | Meaning | Escape | Meaning |
|---|---|---|---|
| `\n` | newline | `\f` | form feed |
| `\t` | tab | `\a` | alert |
| `\v` | vertical tab | `\'` | single quote |
| `\b` | backspace | `\"` | double quote |
| `\r` | carriage return | `\\` | backslash |
| `\0` | null char | `\?` | question mark |

## Functions

```c
int getSum(int a, int b) { return a + b; }   // return by value
int* byAdr(int* i) { (*i)++; return i; }     // return by address
void set(int* i) { *i = 1; }                 // pass by address
inline int inc(int a) { return ++a; }        // inline hint (C99)

// variadic
#include <stdarg.h>
int sum(int num, ...) {
    va_list args; va_start(args, num);
    int total = 0;
    for (int i = 0; i < num; i++) total += va_arg(args, int);
    va_end(args);
    return total;
}
```

## typedef / enum / struct / union

```c
typedef unsigned char BYTE;

enum color { RED, GREEN, BLUE };            // 0,1,2 by default

struct point { int x, y; };
struct point p = { 1, 2 };
struct point* r = &p; r->x = 1;             // -> dereferences + accesses

union mix { char c; short s; int i; };      // all fields share memory
```

## Type Conversion

```c
int i = (int)10.5;   // explicit cast
long l = 5;            // implicit promotion
```

## Storage Classes & Qualifiers

| Keyword | Meaning |
|---|---|
| `auto` | default local storage (rarely written explicitly) |
| `register` | hint to keep in CPU register (deprecated) |
| `extern` | refers to entity defined elsewhere |
| `static` | restricts scope to compilation unit / preserves local value |
| `volatile` | value may change externally; always reread from memory |
| `const` | read-only; must initialize at declaration |

```c
const int x = 5;
int* const p = &x;        // constant pointer
const int* q = &x;         // constant pointee
const int* const r = &x;   // both constant
```

## Preprocessor

```c
#include <stdio.h>      // library header
#include "myfile.h"      // local header

#define PI 3.14
#undef PI

#ifdef DEBUG
    /* ... */
#endif

#if DEBUG_LEVEL > 2
#elif DEBUG_LEVEL == 2
#else
#endif

#error "message"
#warning "message"
#pragma message "text"
```

| Macro | Meaning |
|---|---|
| `__FILE__` | current file name |
| `__LINE__` | current line number |
| `__DATE__` / `__TIME__` | compile date/time |
| `__func__` | current function name (C99) |
| `__STDC__` | 1 if ANSI C compliant |

## Memory Management

```c
#include <stdlib.h>
char* p = malloc(sizeof(char) * 5);
if (p == NULL) { /* handle failure */ }

char* p2 = realloc(p, sizeof(char) * 10);
free(p2);
p2 = NULL;
```

## Command Line Arguments

```c
int main(int argc, char* argv[]) {
    for (int i = 0; i < argc; i++) printf("%s\n", argv[i]);
}
```

## Include Guard

```c
#ifndef APP_H
#define APP_H
/* ... */
#endif
```
