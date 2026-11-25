# Chapter 19: Memory Management

In the examples so far, the programs have only had as much memory available as has been declared for the variables at compile time. This is referred to as static allocation. If any additional memory is needed at runtime it becomes necessary to use dynamic allocation. The C standard library provides several functions for managing dynamically allocated memory, including: `malloc`, `free`, and `realloc`. These functions are found in the `stdlib.h` header file.

<!-- toc -->

## Malloc

The `malloc` function takes a size in bytes and returns a pointer to a block of free memory of that size. This dynamically allocated memory is uninitialized and can only be accessed through pointers.

```c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    /* Dynamic memory allocation */
    char* ptr = malloc(sizeof(char) * 5);
}
```

The `sizeof` operator is used to get the number of bytes for the given data type on the current system. This number is here multiplied by five to allocate a block large enough to contain exactly five chars, provided that the system has that much free memory available. If it does not, `malloc` returns null to signal that it has failed to allocate the memory, in which case the function may need to signal to its caller that it too has failed.

```c
char* ptr = malloc(sizeof(char) * 5);
if (ptr == NULL) {
    /* No memory allocated, exit function */
    return -1;
}
```

By convention, functions that return a pointer, such as `malloc`, uses the value `NULL` to indicate failure. This is different from functions that return a value, which traditionally use 0 to indicate success and -1 to signal failure. Additional return values can be used to give the user of the function more detailed information about the return state.

## Free

```admonish danger title="You must free it yourself"
Dynamically allocated memory will not be released when the pointer goes out of scope, as with local variables. Instead, the memory has to be manually released with the function `free`, which releases the memory block at the specified address.
```

```c
free(ptr); /* release allocated memory */
```

This allows you to control the lifetime of a dynamically allocated object, but it also means that you are responsible for freeing that memory once it is no longer needed. Forgetting to free dynamic memory will give the program unwanted memory leaks, because that memory will stay allocated until the program shuts down.

As mentioned before, the pointer to the released memory should be set to `NULL` immediately to show that it is no longer set to a valid reference. This is especially important for pointers that are repeatedly allocated and freed within a program.

```c
ptr = NULL; /* null pointer */
```

It is interesting to note that the function `free` only accepts one argument, the starting address for the memory block. The actual size of the block does not need to be provided. This is because the implementation of `malloc` and `free` keeps track of the size of each block as it is allocated, typically by storing it next to the block.

## Realloc

An allocated memory block can be resized with the `realloc` function. This function takes two arguments: the pointer to a previously allocated memory block and the new total size requested. If the pointer passed to `realloc` is `NULL` then the function behaves as `malloc`.

```c
/* Increase size of memory block */
char* new_ptr = realloc(ptr, sizeof(char) * 10);
```

The return value is here stored in a new pointer, in case `realloc` fails to allocate the extra memory and returns `NULL`. This prevents the only reference to the previously allocated memory block from being lost, which would lead to a memory leak.

```c
/* On failure, free memory and exit */
if (new_ptr == NULL) {
    free(ptr);
    return -1;
}
/* On success, update pointer */
else {
    ptr = new_ptr;
}
```

## Void Pointer

It is sometimes necessary to use pointers without regard to the type they reference. This is achieved by specifying the pointer type as `void*`, known as a void pointer. A void pointer can store the address of any type of variable and can be cast to any pointer type, making them useful as a universal pointer. This type is what allows the `free` function to accept any pointer argument, and how `malloc` returns a pointer that can be cast to any pointer type. The following example illustrates how the void pointer can be used to change the values of two variables of different types.

```c
int i;
char c;
void *vptr = &i;
*((int*)vptr) = 1;
vptr = &c;
*((char*)vptr) = 'a';
```

```admonish warning
A void pointer may not be dereferenced without first casting it to the appropriate pointer type. The compiler is unable to check that this type cast is valid, which is why void pointers should be used with care.
```
