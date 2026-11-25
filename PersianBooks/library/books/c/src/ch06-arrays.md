# Chapter 6: Arrays

An array is a data structure used for storing a collection of values that all have the same data type.

<!-- toc -->

## Array Declaration and Allocation

To declare an array you start as you would a normal variable declaration, but in addition, append a set of square brackets following the array's name. The brackets contain the number of elements in the array. The default values for these elements are the same as for variables – elements in global arrays are initialized to their default values, and elements in local arrays remain uninitialized.

```c
int myArray[3]; /* integer array with 3 elements */
```

## Array Assignment

To assign values to the elements, you can reference them one at a time by placing the element's index inside the square brackets, starting with zero.

```c
myArray[0] = 1;
myArray[1] = 2;
myArray[2] = 3;
```

Alternatively, you can assign values at the same time as the array is declared by enclosing them in curly brackets. The specified array length may optionally be left out to let the array size be decided by the number of values assigned.

```c
int myArray[3] = { 1, 2, 3 };
int myArray[] = { 1, 2, 3 }; /* alternative */
```

Once the array elements are initialized, they can be accessed by referencing the index of the element you want.

```c
printf("%d", myArray[0]); /* 1 */
```

## Multi-Dimensional Arrays

Arrays can be made multi-dimensional by adding more sets of square brackets. As with single-dimensional arrays, they can either be filled in one at a time or all at once during the declaration.

```c
int mArray[2][2] = { { 0, 1 }, { 2, 3 } };
mArray[0][0] = 0;
mArray[0][1] = 1;
```

The extra curly brackets are optional, but including them is good practice since it makes the code easier to understand.

```c
int mArray[2][2] = { 0, 1, 2, 3 }; /* alternative */
```

## Arrays and Pointers

In most expression contexts, an array name decays to a pointer to its first element. This allows array elements to be referenced with pointer arithmetic. By incrementing the pointer by one, you move to the next element in the array, because changes to a pointer's address are implicitly multiplied by the size of the pointer's data type.

```c
*(myArray+1) = 10; /* myArray[1] = 10; */
```

Pointer arithmetic is an advanced feature that should be used with care. The four arithmetic operators that can be used with pointers include: `+`, `-`, `++`, and `--`.

```c
int* ptr = myArray; /* array decays to int* */
printf("Address of myArray[0]: %p \n", ptr); /* ex. 0028FF14 */
ptr++;
printf("Address of myArray[1]: %p", ptr); /* ex. 0028FF18 */
```

## Array Size

```admonish danger title="Out-of-bounds access"
Just as with any other pointer it is possible to exceed the valid range of an array and thereby rewrite some adjacent memory. This should always be avoided since it can lead to unexpected results or crash the program.
```

```c
int myArray[2] = { 1, 2 };
myArray[2] = 3; /* out of bounds */
```

To determine the length of a regular (statically allocated) array, the `sizeof` operator can be used.

```c
int length = sizeof(myArray) / sizeof(int); /* 2 */
```
