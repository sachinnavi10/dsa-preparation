# Day 1 -- Software Job Preparation

**Date:** 2 December 2026\
**Focus:** Aptitude, Python fundamentals, DSA basics, coding practice,
and interview readiness

------------------------------------------------------------------------

## 1. Aptitude practice

Completed 5 basic percentage questions.

  Topic                                   Result
  ------------------------------------- --------
  20% of 250                                  50
  10% increase on ₹800                      ₹880
  10% discount on ₹500                      ₹450
  72 as a percentage of 90                   80%
  Percentage increase from 100 to 125        25%

**Aptitude score: 5/5**

Useful formulas: - Percentage = `(Part / Whole) * 100` - Percentage
increase = `((New value - Old value) / Old value) * 100` - Value after
increase = `Original value * (1 + Rate/100)` - Value after discount =
`Original value * (1 - Discount/100)`

------------------------------------------------------------------------

## 2. Python interview concepts

### Lists and tuples

-   A **list** is mutable: its elements can be changed.
-   A **tuple** is immutable: its elements cannot be changed after
    creation.
-   Both lists and tuples allow duplicate values.

### `append()` vs `extend()`

``` python
a = [1, 2]
a.append([3, 4])
print(a)  # [1, 2, [3, 4]]
```

`append()` adds its argument as one element.

``` python
a = [1, 2]
a.extend([3, 4])
print(a)  # [1, 2, 3, 4]
```

`extend()` adds each item individually.

### `==` vs `is`

-   `==` compares values.
-   `is` checks whether two references point to the same object.

### Assignment and copying

``` python
a = [1, 2, 3]
b = a
b[0] = 100
print(a)  # [100, 2, 3]
```

`b = a` makes both names refer to the same list.

``` python
a = [1, 2, 3]
b = a.copy()
b[0] = 100
print(a)  # [1, 2, 3]
print(b)  # [100, 2, 3]
```

`copy()` creates a shallow copy.

### `len()` and negative indexing

``` python
numbers = [10, 20, 30, 40, 50]
print(len(numbers))  # 5
print(numbers[-1])   # 50
```

-   `len()` returns the number of elements.
-   `-1` refers to the last element; `-2` refers to the second-last.

### List slicing

General format: `numbers[start:end:step]`

The start index is included; the end index is excluded.

``` python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])   # [20, 30, 40]
print(numbers[-3:])   # [30, 40, 50]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [50, 40, 30, 20, 10]
```

### List comprehension

``` python
numbers = [1, 2, 3, 4, 5]
result = [x * 2 for x in numbers]
print(result)  # [2, 4, 6, 8, 10]
```

With a condition:

``` python
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)  # [2, 4, 6]
```

### Modulus operator `%`

The modulus operator returns the remainder.

``` python
print(10 % 3)  # 1
```

-   `number % 2 == 0` checks for an even number.
-   `number % 2 != 0` checks for an odd number.

### Functions and default arguments

``` python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)  # 30
```

`return` sends a value back to the caller.

``` python
def greet(name="Sachin"):
    print("Hello", name)

greet()         # Hello Sachin
greet("Rahul")  # Hello Rahul
```

If no argument is supplied, the default argument is used.

------------------------------------------------------------------------

## 3. DSA and Python coding practice

### Reverse a list

``` python
numbers = [10, 20, 30, 40, 50]
reversed_numbers = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_numbers.append(numbers[i])

print(reversed_numbers)  # [50, 40, 30, 20, 10]
```

### Find the largest number

``` python
numbers = [12, 45, 7, 89, 23, 56]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)  # 89
```

Use `largest` rather than `max`, because `max()` is a Python built-in
function.

### Find the smallest number

``` python
numbers = [45, 12, 78, 5, 34, 89, 21]
smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number:", smallest)  # 5
```

### Find the second-largest distinct number

``` python
numbers = [10, 30, 20, 50, 40]
largest = float("-inf")
second_largest = float("-inf")

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest:", second_largest)  # 40
```

### Extract even numbers

``` python
numbers = [12, 7, 9, 24, 15, 30, 18]
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)  # [12, 24, 30, 18]
```

### Count even numbers

``` python
numbers = [10, 15, 22, 33, 40, 55, 60]
count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

print(count)  # 4
```

Use `count = 0` when counting. Use an empty list `[]` when collecting
values.

### Count odd numbers

``` python
numbers = [11, 20, 35, 40, 55, 60, 71]
count = 0

for num in numbers:
    if num % 2 != 0:
        count += 1

print(count)  # 4
```

### Sum of even numbers

``` python
numbers = [10, 15, 20, 25, 30, 35]
total = 0

for num in numbers:
    if num % 2 == 0:
        total += num

print(total)  # 60
```

### Sum of odd numbers

``` python
numbers = [11, 20, 35, 40, 55, 60, 71]
total = 0

for num in numbers:
    if num % 2 != 0:
        total += num

print(total)  # 172
```

### Count positive, negative, and zero values

``` python
numbers = [10, -5, 20, -8, 0, 15, -3]

positive_count = 0
negative_count = 0
zero_count = 0

for num in numbers:
    if num > 0:
        positive_count += 1
    elif num < 0:
        negative_count += 1
    else:
        zero_count += 1

print("Positive numbers:", positive_count)  # 3
print("Negative numbers:", negative_count)  # 3
print("Zero:", zero_count)                  # 1
```

------------------------------------------------------------------------

## 4. Common mistakes and lessons

1.  Initialize counters as integers: use `count = 0`, not `count = []`.
2.  Initialize minimum/maximum from the first list element: use
    `numbers[0]`, not `numbers[]`.
3.  Keep variable names consistent. `smallNumber` and `samllNumber` are
    different names.
4.  Check indentation: `if`, `elif`, and `else` blocks must be aligned
    correctly.
5.  Use the input from the current question; don't accidentally reuse an
    earlier list.
6.  Avoid shadowing built-ins: use `largest` rather than `max`.
7.  Remember slice boundaries: the end index is excluded.
8.  Trace variable values step by step while debugging.

------------------------------------------------------------------------

## 5. Progress summary

### Completed

-   Aptitude: 5 percentage questions completed correctly (5/5).
-   Python concepts: lists, tuples, mutability, copying, slicing, list
    comprehension, operators, and functions.
-   DSA practice: list reversal, largest/smallest values, second-largest
    value, even/odd filtering, counting, and summation.
-   Positive/negative/zero counting logic practised.

### Further practice

-   Remove duplicates from a list using a loop and an empty list
    (without `set()`).
-   Repeat list slicing questions.
-   Practise finding the second-largest number without looking at the
    solution.
-   Explain each program aloud in simple English.

### Honest progress record

-   Several coding solutions were correct independently.
-   Some solutions needed syntax, indentation, variable-name, or
    initialization corrections.
-   Study hours, job applications, resume updates, mock interview, and
    group discussion completion were not recorded.

------------------------------------------------------------------------

## 6. Day 1 revision checklist

-   [ ] Revise percentage formulas.
-   [ ] Explain list vs tuple.
-   [ ] Explain `append()` vs `extend()`.
-   [ ] Explain `==` vs `is`.
-   [ ] Practise slicing examples.
-   [ ] Write list comprehension examples.
-   [ ] Solve list reversal without looking at notes.
-   [ ] Find largest, smallest, and second-largest values.
-   [ ] Count and sum even/odd numbers.


------------------------------------------------------------------------

**Day 1 takeaway:** Focus on understanding the logic, writing code
independently, and checking variable values step by step. Correct
mistakes deliberately; don't just memorise the final code.
