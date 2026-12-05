# Day 3 -- Software Job Preparation Notes

**Date:** 5 December 2026\
**Focus:** Aptitude, DSA, Python interview preparation, OOP practical,
and communication practice

## 1. Aptitude Practice

**Score: 9/10 (90%)**

    No. Topic               Question summary                           Correct answer
  ----- ------------------- ---------------------------------------- ----------------
      1 Profit percentage   CP ₹800, SP ₹1,000                                    25%
      2 Percentage          360 out of 450                                        80%
      3 Average             Average of 5 numbers is 24; find sum                  120
      4 Loss percentage     CP ₹600, SP ₹540                                      10%
      5 Time and work       Job completed in 12 days; one-day work              8.33%
      6 Ratio               Boys:girls = 3:2; total 45                       18 girls
      7 Speed               150 km in 3 hours                                 50 km/h
      8 Number series       5, 10, 20, 40, 80, ...                                160
      9 Simple interest     ₹5,000 at 10% for 2 years                          ₹1,000
     10 Discount            15% discount on ₹2,000                             ₹1,700

### Formulas to revise

-   Profit = Selling Price − Cost Price
-   Profit % = (Profit ÷ Cost Price) × 100
-   Loss = Cost Price − Selling Price
-   Loss % = (Loss ÷ Cost Price) × 100
-   Percentage = (Part ÷ Total) × 100
-   Average = Sum of values ÷ Number of values
-   Sum = Average × Number of values
-   One-day work = 100% ÷ Number of days
-   Speed = Distance ÷ Time
-   Simple Interest = (Principal × Rate × Time) ÷ 100
-   Discount amount = (Marked Price × Discount %) ÷ 100
-   Selling Price after discount = Marked Price − Discount amount

**Revision point:** Simple Interest was the one incorrect aptitude
answer. For ₹5,000 at 10% for 2 years, the interest is ₹1,000.

## 2. DSA Practice

### Problem 1: Reverse a String Using Two Pointers

Strings are immutable in Python, so convert the string into a list
before swapping characters.

``` python
text = "python"
chars = list(text)

i = 0
j = len(chars) - 1

while i < j:
    chars[i], chars[j] = chars[j], chars[i]
    i += 1
    j -= 1

result = "".join(chars)
print("Reversed string:", result)
```

Output: `nohtyp`

**Key concepts:** `list(text)` creates a mutable list; two pointers swap
characters from opposite ends; `"".join(chars)` converts the list back
into a string.

### Problem 2: Check Whether a String Is a Palindrome

``` python
text = "madam"
chars = list(text)

leftIndex = 0
rightIndex = len(chars) - 1
result = True

while leftIndex < rightIndex:
    if chars[leftIndex] != chars[rightIndex]:
        result = False
        break

    leftIndex += 1
    rightIndex -= 1

if result:
    print("Palindrome")
else:
    print("Not a palindrome")
```

Output: `Palindrome`

Compare characters from both ends. If any pair differs, set
`result = False` and stop the loop with `break`.

### Problem 3: Character Frequency Using a Dictionary

``` python
text = "programming"
frequency = {}

for item in text:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

for item, count in frequency.items():
    print(item, "appears", count, "times")
```

Output:

``` text
p appears 1 times
r appears 2 times
o appears 1 times
g appears 2 times
a appears 1 times
m appears 2 times
i appears 1 times
n appears 1 times
```

**Key concepts:** - A dictionary stores key-value pairs. - Each
character is a key and its frequency is the value. - `.items()` returns
both keys and values.

### DSA Concepts to Remember

  Concept       Meaning
  ------------- ---------------------------------------------------
  Mutable       Can be changed after creation
  Immutable     Cannot be changed after creation
  `break`       Stops the loop immediately
  `continue`    Skips the current iteration and moves to the next
  `return`      Exits a function and sends a value back
  `.keys()`     Returns dictionary keys
  `.values()`   Returns dictionary values
  `.items()`    Returns key-value pairs

## 3. Python Interview Preparation

### Q1. What is a function?

A function is a reusable block of code that performs a specific task.

**Why use functions?** 1. Code reusability 2. Avoid code repetition 3.
Better readability and maintenance

``` python
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)
print(result)
```

Output: `30`

### Q2. Difference between `return` and `print()`

-   `return` sends a value back to the caller of a function.
-   `print()` displays output on the screen.
-   A function without an explicit return value returns `None`.

``` python
def add_with_return(a, b):
    return a + b

def add_with_print(a, b):
    print(a + b)

result = add_with_return(10, 20)
print(result)  # 30

result2 = add_with_print(10, 20)  # Displays 30
print(result2)  # None
```

### Q3. What is exception handling?

Exception handling is used to handle runtime errors so a program can
respond to errors instead of stopping unexpectedly.

-   `try`: Contains code that might cause an exception.
-   `except`: Handles a matching exception.

``` python
a = 10
b = 0

try:
    result = a / b
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output: `Cannot divide by zero`

### Q4. Difference between `try`, `except`, `else`, and `finally`

-   `try`: Runs code that might cause an exception.
-   `except`: Runs if a matching exception occurs.
-   `else`: Runs if no exception occurs in the `try` block.
-   `finally`: Runs whether an exception occurs or not.

``` python
try:
    num = int("10")
except ValueError:
    print("Invalid input")
else:
    print("Conversion successful")
finally:
    print("Program completed")
```

Output:

``` text
Conversion successful
Program completed
```

### Q5. What is file handling?

File handling is used to create, read, write, append to, and manage
files. The built-in `open()` function opens a file for the requested
operation.

  Mode   Meaning
  ------ -----------------------------------------------
  `r`    Read
  `w`    Write; overwrites existing content
  `a`    Append; adds content at the end
  `x`    Create a new file; fails if it already exists
  `r+`   Read and write

``` python
# Write to a file
with open("test.txt", "w") as file:
    file.write("Hello Python")

# Read from a file
with open("test.txt", "r") as file:
    content = file.read()
    print(content)
```

Output: `Hello Python`

### Q6. Why use `with open()`?

The `with` statement manages the file context and automatically closes
the file when the block finishes, including when an exception occurs.

``` python
with open("test.txt", "r") as file:
    content = file.read()
    print(content)
```

## 4. OOP Practical: Class and Object

### Employee class

``` python
class Employee:
    def __init__(self, Name, ID, Salary):
        self.name = Name
        self.id = ID
        self.salary = Salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.id)
        print("Salary:", self.salary)


emp = Employee("Rahul", 101, 30000)
emp.display_details()
```

Output:

``` text
Employee Name: Rahul
Employee ID: 101
Salary: 30000
```

### Two objects have separate instance attributes

``` python
emp1 = Employee("Rahul", 101, 30000)
emp2 = Employee("Priya", 102, 40000)

print(emp1.name)  # Rahul
print(emp2.name)  # Priya
```

Each object has its own `name`, `id`, and `salary` values.

### Important OOP terms

  Term                 Meaning
  -------------------- -------------------------------------------------
  Class                Blueprint for creating objects
  Object               Instance of a class
  `__init__()`         Initializer that runs when an object is created
  `self`               Refers to the current object
  Method               Function defined inside a class
  Instance attribute   Data belonging to an individual object


## 6. Day 3 Completion Checklist

-   [x] Complete 10 aptitude questions
-   [x] Practice reversing a string using two pointers
-   [x] Practice palindrome checking
-   [x] Practice character frequency using a dictionary
-   [x] Review list vs dictionary
-   [x] Explain functions
-   [x] Explain `return` vs `print()`
-   [x] Learn exception handling
-   [x] Learn `try`, `except`, `else`, and `finally`
-   [x] Learn file handling and file modes
-   [x] Understand the `with` statement
-   [x] Create an Employee class and objects
-   [x] Practice explaining the Employee Management System project
-   [x] Complete the planned mock interview questions
-   [x] Review suitable job openings and track applications

## 7. Topics to Revise

1.  Simple Interest formula and calculations.
2.  Difference between `return` and `print()`.
3.  `try`, `except`, `else`, and `finally`.
4.  File modes: `r`, `w`, `a`, and `x`.
5.  Dictionary methods: `.keys()`, `.values()`, and `.items()`.
6.  Two-pointer logic for string reversal and palindrome checking.
7.  Class, object, `self`, and instance attributes.

------------------------------------------------------------------------

**Day 3 takeaway:** You completed the aptitude set with 90% accuracy,
practiced three core string/dictionary DSA problems, reviewed Python
functions, exception handling and file handling, and implemented an
Employee class with a display method.
