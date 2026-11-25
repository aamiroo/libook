# Chapter 20: Command Line Arguments

When a C program is executed it can accept arguments that are passed to it from the command line. These command line arguments are useful for controlling the behavior of the program from outside the code. The arguments are passed to the main function, which is then set to accept two parameters as shown here.

```c
int main(int argc, char* argv[]) {}
```

The integer `argc` is the number of arguments passed, and `argv` is a pointer array to the supplied command line arguments. The first argument `argv[0]` is the name of the program, so the argument count in `argc` begins with 1 when no arguments are passed. If the program name is not available on the host environment, the first element will be an empty string instead. A simple program that prints all arguments is given here.

```c
#include <stdio.h>
int main(int argc, char* argv[]) {
    int i;
    for(i=0; i < argc; i++) {
        printf("Argument %d is: %s\n", i, argv[i]);
    }
}
```

When a program is executed from a terminal window, the string arguments are listed after the filename, separated by spaces. If the argument itself contains a space it can be delimited by double quotes. In the following example, the previous program is compiled and executed with two arguments.

```sh
gcc myapp.c -o myapp
./myapp test "Hello World"
Argument 0 is ./myapp
Argument 1 is test
Argument 2 is Hello World
```
