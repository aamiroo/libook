# Chapter 7: String

A string consists of an array of characters and is delimited by double quotes. There is no string type for storing strings in C. Instead, strings are commonly assigned to a character array as shown here.

```c
char myString[] = "Hi";
```

Strings in C are terminated with a null character `\0`, which is used to know where the string ends. The null character is added automatically by the compiler for quoted strings, as in the previous example. The same statement can also be written using regular array initialization syntax, in which case the null character needs to be explicitly included.

```c
char myString[3] = { 'H', 'i', '\0' };
```

Both statements produce the same result: a char array with three elements. Note that individual characters are delimited by single quotes and not double quotes. To print a string the format specifier `%s` is used with the `printf` function, which outputs the literals of the string until the null character is encountered.

```c
printf("%s", myString); /* "Hi" */
```

As an alternative to the character array, a char pointer may be set to point to a string. The string is then automatically stored in the compiled file, giving the pointer a location to point to. In most compilers this location is a read-only block, so unlike the char array the characters in this string cannot be changed.

```c
char* ptr = "Hi";
printf("%s", ptr); /* "Hi" */
```

## Escape Characters

To add new lines into a string the escape character `\n` is used for representing a line break.

```c
printf("First line\nSecond line");
```

This backslash notation is used to write special characters that are difficult or impossible to type on a regular keyboard. In addition to the new line and null characters, there are several other such characters as seen in the following table.

| Character | Meaning | Character | Meaning |
|---|---|---|---|
| \n | newline | \f | form feed |
| \t | horizontal tab | \a | alert sound |
| \v | vertical tab | \' | single quote |
| \b | backspace | \" | double quote |
| \r | carriage return | \\\\ | backslash |
| \0 | null character | \? | question mark |
| \000 | octal number (1-3 digits) | \xhh | hexadecimal number |

Any one of the 128 ASCII characters can be expressed by writing a backslash followed by the ASCII code for that character, represented as either an octal or hexadecimal number. This is illustrated below where the new line character is represented in three different ways.

```c
char line = '\n';   /* escape code */
line = '\012';        /* octal notation */
line = '\x0A';        /* hexadecimal notation */
```

## String Functions

Because strings in C are arrays, the only way to make changes to them is to change each element in the array. To simplify common string operations the standard header `string.h` includes a collection of functions for manipulating null terminated strings. Consider the code below that will be used as the template for the following string examples.

```c
#include <stdio.h>
#include <string.h>
int main(void) {
    char s1[12] = "Hello";
    char s2[12] = "World";
    int cmp;
    size_t len;
}
```

The string function `strcat` (string concatenation) appends the second string onto the first string. For this to work, it is important that the destination is large enough to hold the entire string.

```c
/* Append s2 to s1 */
strcat(s1, s2); /* s1 = "HelloWorld" */
```

Another string function is `strcpy`, which copies the characters in the second string into the first string. The function stops when the terminating null character for the second argument is reached.

```c
/* Copy s1 into s2 */
strcpy(s2, s1); /* s2 = "HelloWorld" */
```

A string can be compared with another string using the `strcmp` function. If all characters match, the function returns zero.

```c
/* Compare s1 and s2 */
cmp = strcmp(s1, s2); /* 0 (equal) */
```

When manipulating strings it is important to take their lengths into account to avoid overwriting any adjacent memory. The length of a string stored in a char array can be found with the `strlen` function, which returns a `size_t`. With regular (statically allocated) strings the allocated size can also be retrieved using the `sizeof` operator.

```c
/* Length of s1 (excluding null char) */
len = strlen(s1); /* 10 */

/* Allocated size for s1 */
len = sizeof(s1); /* 12 */
```
