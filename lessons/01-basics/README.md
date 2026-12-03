# 01 — Python Basics

## Learning objectives

Create variables, distinguish common data types, perform arithmetic, convert values, accept input, and format output.

## Variables and types

Python assigns names to values using the assignment operator (=).

```python
username = "analyst"
failed_logins = 3
risk_score = 0.75
is_blocked = False
```

| Type | Example | Purpose |
|---|---|---|
| str | "analyst" | Text |
| int | 3 | Whole numbers |
| float | 0.75 | Floating-point numbers |
| bool | False | Boolean values |

Use type(value) to inspect a value's type. Python is dynamically typed.

## Operators

| Operator | Meaning |
|---|---|
| +, -, *, / | Addition, subtraction, multiplication, division |
| // | Floor division |
| % | Remainder |
| ** | Exponentiation |
| ==, != | Equality and inequality |
| >, >=, <, <= | Comparisons |

Assignment (=) is different from equality comparison (==).

## Input, conversion and output

```python
attempts = int(input("Failed logins: "))
print(f"Failed logins: {attempts}")
```

input() returns a string. int() and float() convert compatible values; invalid input raises ValueError. Error handling will be covered later.

## Security example

A server recorded 12 failed logins out of 80 total attempts. The failure percentage is 12 / 80 * 100. This is a descriptive metric, not proof of an attack.

## Practice

Run examples.py first, then implement the tasks in exercises.py. Use only the concepts covered in this lesson. Assume valid inputs and positive totals where required. Solutions will be added after review.

## Completion criteria

Explain the four common types, distinguish assignment from comparison, convert numeric input, and calculate and display a percentage without assistance.
