# Chapter 2: Compile and Run

Before a program can be run, the source code has to be translated into an executable format by a compiler. This step transforms the human-readable source code into binary machine code, which is a sequence of instructions that can be executed by a computer.

<!-- toc -->

## Visual Studio Compilation

Continuing from the last chapter, the Hello World program is now complete and ready to be compiled and run. You can do this by going to the Build menu and clicking on Debug ➤ Start Without Debugging (Ctrl+F5). Visual Studio then compiles and runs the application that displays the text in a console window.

If you select Start Debugging (F5) from the Debug menu instead, the console window displaying Hello World will close as soon as the main function is finished. To prevent this, you can add a call to the `getchar` function at the end of main. This function, included with the `stdio.h` header, will read a character from the keyboard and thereby prevent the program from exiting until the return key is pressed.

```c
#include <stdio.h>
int main(void) {
    printf("Hello World");
    getchar();
}
```

## Console Compilation

As an alternative to using an IDE you can also compile source files from a terminal window as long as you have a C compiler. For example, on a Linux machine you can use the GNU C compiler, which is available on virtually all Unix systems, including Linux and the BSD family, as part of the GNU Compiler Collection (GCC). This compiler can also be installed on Windows by downloading MinGW or on Mac as part of the Xcode development environment.

To use the GNU compiler you type its name "gcc" in a terminal window and give it the input and output filenames as arguments. It then produces an executable file, which when run gives the same result as one compiled under Windows in Visual Studio.

```sh
gcc myapp.c -o myapp
./myapp
Hello World
```

## Comments

Comments are used to insert notes into the source code. They have no effect on the end program and are meant only to enhance the readability of the code, both for you and for other developers. The C89 standard featured only one comment notation, a multiline comment delimited by `/*` and `*/`.

```c
/* multi-line
   comment */
```

The C99 standard added the single-line comment, which starts with `//` and extends to the end of the line. This comment was standardized since it was a convenient feature found in many other programming languages, such as C++. Many C compilers also started to support the single-line comment long before the C99 standard was formalized.

```c
// single-line comment
```

```admonish note
Whitespace characters – such as comments, spaces, and tabs – are generally ignored by the compiler. This allows you a lot of freedom in how to format your code.
```
