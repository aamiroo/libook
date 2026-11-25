# Chapter 23: Modern C Features

C has continued to evolve after C99. This chapter gives a brief overview of selected features from C11, C17, and C23.

<!-- toc -->

## C11

### Static assertions

`_Static_assert` checks a condition at compile time.

```c
_Static_assert(sizeof(int) >= 4, "int must be at least 32 bits");
```

### Generic selections

`_Generic` selects an expression based on the type of its controlling expression.

```c
#define type_name(x) _Generic((x), \
    int: "int", \
    double: "double", \
    default: "other")
```

### Alignment and atomics

C11 added alignment support (`_Alignas`, `_Alignof`) and optional concurrency features (`_Atomic`, `_Thread_local`, `<threads.h>`, `<stdatomic.h>`). Availability can vary by implementation and platform.

## C17

C17 (also called C18) was mainly a bug-fix revision of C11. It did not add major new language features, but it clarified behavior and fixed defects in the standard.

## C23

C23 is the latest published ISO C standard. It includes features such as:

- `bool`, `true`, and `false` as language keywords (via `<stdbool.h>` behavior integrated into the language)
- `typeof` and `typeof_unqual` for type inference in declarations
- `#embed` for including binary resources
- Improved constant expressions and standard library additions

```admonish note
Compiler support for C23 features varies. Check your compiler documentation and compile with the appropriate standard flag, such as `-std=c23` or `-std=c2x` on older toolchains.
```
