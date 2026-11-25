# Chapter 8: Conditionals

Conditional statements are used to execute different code blocks based on different conditions.

<!-- toc -->

## If Statement

The if statement will only execute if the expression inside the parentheses is evaluated to true. In C, this does not have to be a Boolean expression. It can be any expression that evaluates to a number, in which case zero is false and all other numbers are true.

```c
if (x < 1) {
    printf("x < 1");
}
```

To test for other conditions, the if statement can be extended by any number of else/if clauses.

```c
else if (x > 1) {
    printf("x > 1");
}
```

The if statement can have one else clause at the end, which will execute if all previous conditions are false.

```c
else {
    printf("x == 1");
}
```

As for the curly brackets, they can be left out if only a single statement needs to be executed conditionally. However, it is considered good practice to always include them since they improve readability.

```c
if (x < 1)
    printf("x < 1");
else if (x > 1)
    printf("x > 1");
else
    printf("x == 1");
```

## Switch Statement

The switch statement checks for equality between an integer and a series of case labels, and then passes execution to the matching case. It may contain any number of case clauses, and it can end with a default label for handling all other cases.

```c
switch (x) {
    case 0: printf("x is 0"); break;
    case 1: printf("x is 1"); break;
    default: printf("x is not 0 or 1"); break;
}
```

Note that the statements after each case label end with the `break` keyword to skip the rest of the switch. If the break is left out, execution will fall through to the next case, which can be useful if several cases need to be evaluated in the same way.

## Ternary Operator

In addition to the if and switch statements there is the ternary operator (`?:`) that can replace a single if/else clause. This operator takes three expressions. If the first one is true then the second expression is evaluated and returned; and if it is false, the third one is evaluated and returned.

```c
x = (x < 0.5) ? 0 : 1; /* ternary operator (?:) */
```
