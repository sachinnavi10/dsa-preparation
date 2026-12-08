# Day 5 - Software Job Preparation Notes

**Date:** 8 December 2026

## Day 5 Overview

Day 5 covered logical reasoning, stacks, queues, recursion, Python interview
basics, dictionaries, REST APIs, FastAPI, and practical API testing.

---

## 1. Aptitude - Logical Reasoning

**Quiz score:** 18/20 (90%)

| # | Question | Answer | Explanation |
|---:|---|---|---|
| 1 | Next number: `2, 6, 12, 20, 30, ?` | **42** | Differences are `4, 6, 8, 10, 12`, so `30 + 12 = 42`. |
| 2 | Next number: `3, 9, 27, 81, ?` | **243** | Each number is multiplied by 3: `81 x 3 = 243`. |
| 3 | Next number: `5, 10, 17, 26, 37, ?` | **50** | Differences are `5, 7, 9, 11, 13`, so `37 + 13 = 50`. |
| 4 | A is taller than B, and B is taller than C. Who is shortest? | **C** | The order is `A > B > C`, so C is shortest. |
| 5 | Odd one out: `16, 25, 36, 48` | **48** | `16 = 4^2`, `25 = 5^2`, and `36 = 6^2`; 48 is not a perfect square. |
| 6 | `MONDAY` is coded as `NPOEBZ`. How is `FRIDAY` coded? | **GSJEBZ** | Move every letter one position forward: `F G`, `R S`, `I J`, `D E`, `A B`, `Y Z`. |
| 7 | Next number: `2, 5, 10, 17, 26, ?` | **37** | Differences are `3, 5, 7, 9, 11`, so `26 + 11 = 37`. |
| 8 | Facing north, turn right. Which direction are you facing? | **East** | A right turn from north points east. |
| 9 | Today is Wednesday. What day will it be after 10 days? | **Saturday** | `10 = 7 + 3`; after 7 days it is Wednesday again, then 3 more days gives Saturday. |
| 10 | Rahul is ahead of Amit, and Amit is ahead of Kiran. Who is behind Rahul? | **Amit and Kiran** | The order is `Rahul, Amit, Kiran`. |
| 11 | Ravi is Priya's father, and Priya is Rahul's mother. How is Ravi related to Rahul? | **Grandfather** | Ravi is the father of Rahul's mother. |
| 12 | Next number: `1, 4, 9, 16, 25, ?` | **36** | These are consecutive squares: `1^2, 2^2, 3^2, 4^2, 5^2, 6^2 = 36`. |
| 13 | All roses are flowers. Some flowers fade. Can we conclude that some roses fade? | **No** | The statements do not establish that any rose belongs to the fading group. |
| 14 | Next number: `100, 90, 81, 73, 66, ?` | **60** | Subtractions are `10, 9, 8, 7, 6`, so `66 - 6 = 60`. |
| 15 | If `A = 1, B = 2, ..., Z = 26`, what is the value of `DOG`? | **26** | `D + O + G = 4 + 15 + 7 = 26`. |
| 16 | What is the angle between the clock hands at 3:00? | **90 degrees** | The hands point to 12 and 3, representing one quarter of 360 degrees. |
| 17 | Next number: `2, 3, 5, 8, 13, 21, ?` | **34** | Each term is the sum of the previous two terms: `13 + 21 = 34`. |
| 18 | 5 workers complete a job in 10 days. How long will 10 workers take at the same rate? | **5 days** | Total work is `5 x 10 = 50` worker-days; `50 / 10 = 5` days. |
| 19 | Face east, turn 90 degrees clockwise, then 180 degrees anticlockwise. Which direction are you facing? | **North** | East turns to south by clockwise 90 degrees, then to north by anticlockwise 180 degrees. |
| 20 | Next number: `1, 2, 6, 24, 120, ?` | **720** | These are factorials: `1!, 2!, 3!, 4!, 5!, 6! = 720`. |

### Revision topics

- **Number series:** Compare differences, ratios, squares, cubes, or
  factorial patterns.
- **Alphabet coding:** Use `A = 1` through `Z = 26`, and determine whether
  letters move forward or backward.
- **Direction sense:** Apply each turn in the given order.
- **Syllogisms:** Draw conclusions only when they necessarily follow from
  the statements.
- **Work and time:** For a fixed workload and constant rate,
  `workers x days` remains constant.
- **Clock angles:** An hour mark is `360 / 12 = 30` degrees apart.

---

## 2. DSA - Stack, Queue, and Recursion

**Quiz score:** 13/20 (65%)

### Stack

A stack follows **LIFO**: Last In, First Out.

- `append()` adds an item to the top of a Python list used as a stack.
- `pop()` removes and returns the top item.
- `pop()` on an empty stack raises `IndexError`.
- Peek means viewing the top item without removing it.

``` python
stack = []

stack.append(10)
stack.append(20)

print(stack[-1])  # Peek: 20
print(stack.pop())  # 20
```

### Queue

A queue follows **FIFO**: First In, First Out.

- `append()` adds an item to the right end of a `deque`.
- `popleft()` removes and returns an item from the left end.
- `appendleft()` adds an item to the left end.
- Using `pop(0)` on a Python list is inefficient for large queues.

``` python
from collections import deque

queue = deque()
queue.append("A")
queue.append("B")

print(queue.popleft())  # A
print(queue.popleft())  # B
```

### Recursion

Recursion occurs when a function calls itself.

Every recursive function needs:

1. A base case that stops recursion.
2. A recursive call that moves toward the base case.

``` python
def countdown(number):
    if number == 0:
        print("Done")
        return

    print(number)
    countdown(number - 1)

countdown(3)
```

Output:

``` text
3
2
1
Done
```

Without a suitable base case, recursion can eventually raise
`RecursionError`.

**Revision priorities:** `append()` versus `pop()`, empty-stack behavior,
`collections.deque`, base cases, and recursion output order.

---

## 3. Python Interview Preparation

### Exception handling

| Block | Purpose |
|---|---|
| `try` | Runs code that might raise an exception |
| `except` | Handles a matching exception |
| `else` | Runs when no exception occurs in `try` |
| `finally` | Always runs after the `try`/`except`/`else` process |

``` python
try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ValueError:
    print("Please enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("No exception occurred.")
finally:
    print("Execution completed.")
```

### `return` versus `print()`

- `return` sends a value back to the caller and exits the function.
- `print()` displays output in the console.
- A function with no explicit `return` statement returns `None`.

``` python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)  # 30
```

### `break` versus `continue`

- `break` immediately exits the loop.
- `continue` skips the rest of the current iteration.

``` python
for i in range(1, 5):
    if i == 2:
        continue
    print(i)
```

Output:

``` text
1
3
4
```

### Check even or odd

``` python
def even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

print(even_odd(2))   # Even
print(even_odd(17))  # Odd
```

### Find the largest of three numbers

``` python
def largest(a, b, c):
    largest_number = a

    for number in (b, c):
        if number > largest_number:
            largest_number = number

    return largest_number

print(largest(10, 25, 15))  # 25
```

The first value is the initial largest value. The loop updates it whenever
a larger value is found.

---

## 4. Python Lists

### `append()` versus `extend()`

- `append()` adds its argument as one element.
- `extend()` adds each element from an iterable separately.

``` python
a = [1, 2, 3]
a.append([4, 5])
print(a)  # [1, 2, 3, [4, 5]]

b = [1, 2, 3]
b.extend([4, 5])
print(b)  # [1, 2, 3, 4, 5]
```

Remember:

- `append()` adds one item, even if the item is a list.
- `extend()` adds the iterable's items individually.

---

## 5. Python Dictionaries

### Accessing and updating values

``` python
student = {"name": "Rahul", "age": 22}

print(student["name"])  # Rahul

student["age"] = 23
print(student)  # {"name": "Rahul", "age": 23}
```

### Using `.get()`

- `student[key]` raises `KeyError` if the key is missing.
- `student.get(key)` returns `None` if the key is missing.
- `student.get(key, default)` returns `default` if the key is missing.

``` python
student = {"name": "Rahul", "age": 22}

print(student.get("city"))               # None
print(student.get("city", "Not Found"))  # Not Found
```

---

## 6. DSA Practice Problems

### A. Character frequency

Count how many times each character appears in `"banana"`.

``` python
word = "banana"
frequency = {}

for character in word:
    if character in frequency:
        frequency[character] += 1
    else:
        frequency[character] = 1

print(frequency)
```

Output:

``` text
{'b': 1, 'a': 3, 'n': 2}
```

**Time complexity:** `O(n)`, where `n` is the string length.

### B. First non-repeating character

Find the first character that appears exactly once in `"swiss"`.

``` python
word = "swiss"
frequency = {}

for character in word:
    if character in frequency:
        frequency[character] += 1
    else:
        frequency[character] = 1

for character in word:
    if frequency[character] == 1:
        print(character)
        break
```

Output:

``` text
w
```

The first loop counts characters. The second loop preserves the original
string order and returns the first character whose count is 1.

**Time complexity:** `O(n)`.

### C. Two Sum using a dictionary

Given a list of numbers and a target, find the indices of two numbers that
add up to the target.

``` python
numbers = [2, 7, 11, 15]
target = 9
seen = {}

for index, number in enumerate(numbers):
    complement = target - number

    if complement in seen:
        print([seen[complement], index])
        break

    seen[number] = index
```

Output:

``` text
[0, 1]
```

For each number:

1. Calculate `complement = target - number`.
2. Check whether the complement has already been seen.
3. If it has, print both indices.
4. Otherwise, store the current number and its index.

The mapping is:

``` python
seen[number] = index
```

Example:

``` python
numbers = [10, 20, 30]
seen = {}
seen[numbers[1]] = 1

print(seen)  # {20: 1}
```

**Average time complexity:** `O(n)`, assuming average `O(1)` dictionary
lookups and insertions.

---

## 7. REST API and FastAPI Practical

### HTTP methods

| Method | Purpose |
|---|---|
| `GET` | Retrieve data |
| `POST` | Create a resource |
| `PUT` | Replace or update the full resource |
| `PATCH` | Update selected fields |
| `DELETE` | Delete a resource |

- Use `PATCH` to change only an employee's salary.
- Use `PUT` when sending the complete replacement employee representation.

### HTTP status codes

| Status | Meaning |
|---:|---|
| `200` | OK |
| `201` | Created |
| `400` | Bad Request |
| `404` | Not Found |
| `409` | Conflict |
| `500` | Internal Server Error |

A duplicate employee email is a conflict with existing data, so the API
can respond with `409 Conflict`.

### Employee Management API practical

The API was started from the existing `employee_api` folder:

``` bash
python -m uvicorn main:app --reload
```

The existing `POST /employees` endpoint:

- Accepts employee data.
- Validates required fields.
- Calls a database query function to insert the employee.
- Returns the created employee information.
- Uses `409 Conflict` for duplicate email addresses.
- Uses `201 Created` after successful creation.

Database settings were stored in a `.env` file. Swagger UI was available at:

``` text
http://127.0.0.1:8000/docs
```

Practical tests covered:

- Creating an employee with a new email: expected `201 Created`.
- Creating an employee with a duplicate email: expected `409 Conflict`.

**Security reminder:** Never share database passwords or commit `.env`
files. Add `.env` to `.gitignore`.

---

## 8. Communication and Interview Practice

Practice questions:

1. Why use HTTP 409 for a duplicate email?
2. What is the difference between PUT and PATCH?
3. What are `try` and `except`?
4. What does `finally` do?
5. What does the `else` block do in exception handling?
6. What does `return` do?
7. What does a function return without an explicit `return`?
8. What is the difference between `break` and `continue`?
9. What is the difference between `append()` and `extend()`?
10. How does dictionary key-value mapping work?
11. Why calculate the complement in Two Sum?

### Short interview answers

- **409 Conflict:** The request conflicts with existing data, such as a
  previously registered email.
- **PUT versus PATCH:** PUT replaces the full resource; PATCH updates only
  selected fields.
- **try/except:** `try` contains potentially failing code; `except`
  handles matching exceptions.
- **else/finally:** `else` runs if no exception occurs; `finally` runs
  whether or not an exception occurs.
- **return:** It sends a value to the caller and exits the function.
- **break/continue:** `break` exits the loop; `continue` skips the current
  iteration.
- **append/extend:** `append` adds one item; `extend` adds items from an
  iterable individually.
- **Two Sum complement:** It is the value needed to reach the target sum.

---

## 9. Day 5 Review and Next Steps

### Topics to revise

- Stack operations and empty-stack behavior.
- Queue operations using `collections.deque`.
- Recursion and base cases.
- Syllogisms and number-series patterns.
- Dictionary key-value mapping.
- Two Sum and complement lookup.

### Achievements

- Practiced Python functions and conditional logic.
- Solved character-frequency and first-non-repeating-character problems.
- Implemented and reviewed Two Sum using a dictionary.
- Revised REST methods and HTTP status codes.
- Tested employee creation and duplicate-email handling in the existing API.

**End of Day 5 notes.**
