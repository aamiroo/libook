# Chapter 22: Standard Library

The C standard library provides headers with commonly used functions, types, and macros. This chapter highlights a few frequently used headers.

<!-- toc -->

## stdio.h

Provides input/output functions such as `printf`, `scanf`, `fopen`, `fclose`, `fread`, and `fwrite`.

```c
#include <stdio.h>

FILE* f = fopen("data.txt", "w");
if (f != NULL) {
    fprintf(f, "Hello\n");
    fclose(f);
}
```

## stdlib.h

Provides general utilities including memory allocation (`malloc`, `free`), program control (`exit`), conversions (`atoi`, `strtol`), and random numbers (`rand`, `srand`).

```c
#include <stdlib.h>

int n = atoi("42");
int* p = malloc(sizeof(int));
free(p);
```

## string.h

Provides string and memory routines such as `strlen`, `strcpy`, `strcmp`, `memcpy`, and `memset`.

```c
#include <string.h>

size_t len = strlen("Hello");
```

## math.h

Provides common math functions. On some systems you may need to link the math library (for example, `-lm`).

```c
#include <math.h>

double r = sqrt(9.0);   /* 3.0 */
double p = pow(2.0, 8); /* 256.0 */
```

## ctype.h

Provides character classification and conversion functions.

```c
#include <ctype.h>

int a = isalpha('A'); /* nonzero */
int d = isdigit('7'); /* nonzero */
int u = toupper('c'); /* 'C' */
```

## time.h

Provides time and date utilities.

```c
#include <time.h>

time_t now = time(NULL);
clock_t ticks = clock();
```

## assert.h

Provides the `assert` macro for runtime checks during development. Assertions can be disabled by defining `NDEBUG`.

```c
#include <assert.h>

assert(ptr != NULL);
```
