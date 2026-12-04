Test-Path .\Day1\.git
Test-Path .\Day2\.git
# Day 2 -- Software Job Preparation

**Date:** 3 December 2026

## 1. Daily Progress

  Activity                             Result Status
  --------------------------- --------------- -----------
  Aptitude                              10/10 Completed
  DSA                              3 problems Practiced
  Python interview quiz                  9/10 Completed
  OOP quiz                               9/10 Completed
  Self-introduction                 Practiced Completed
  Mock interview                  3 questions Practiced
  Job search / applications     Not confirmed Pending

## 2. Aptitude Practice -- Questions, Answers, and Explanations

**Score: 10/10**

### Question 1: Ratio and proportion

The ratio of boys to girls in a class is 3:2. If there are 30 boys, how
many girls are there?

**Answer: 20 girls**

**Explanation:**

-   Boys : Girls = 3 : 2
-   3 parts = 30 boys
-   1 part = 30 ÷ 3 = 10
-   Girls = 2 × 10 = **20**

### Question 2: Profit percentage

A shopkeeper buys an item for ₹500 and sells it for ₹600. Find the
profit percentage.

**Answer: 20%**

**Explanation:**

-   Cost Price (CP) = ₹500
-   Selling Price (SP) = ₹600
-   Profit = SP − CP = 600 − 500 = ₹100
-   Profit percentage = (Profit ÷ CP) × 100
-   = (100 ÷ 500) × 100 = **20%**

### Question 3: Time and work

A person completes a job in 10 days. What fraction of the work is
completed in one day, assuming the same amount of work is done each day?

**Answer: 1/10 of the work, or 10%**

**Explanation:**

-   Total work = 1
-   Time taken = 10 days
-   One day's work = 1 ÷ 10 = **1/10**
-   As a percentage: (1 ÷ 10) × 100 = **10%**

### Question 4: Average

The average of five numbers is 20. What is their total sum?

**Answer: 100**

**Explanation:**

-   Average = Sum ÷ Number of values
-   Therefore, Sum = Average × Number of values
-   Sum = 20 × 5 = **100**

### Question 5: Simple interest

Find the simple interest on ₹2,000 at 5% per annum for 2 years.

**Answer: ₹200**

**Explanation:**

Formula:

`SI = (P × R × T) ÷ 100`

Where: - P = Principal = ₹2,000 - R = Rate = 5% - T = Time = 2 years

Calculation:

`SI = (2000 × 5 × 2) ÷ 100 = ₹200`

### Question 6: Percentage

A student scores 360 marks out of 450. Find the percentage.

**Answer: 80%**

**Explanation:**

Formula:

`Percentage = (Obtained marks ÷ Total marks) × 100`

Calculation:

`(360 ÷ 450) × 100 = 80%`

### Question 7: Speed, distance, and time

A car travels 120 km in 2 hours. Find its average speed.

**Answer: 60 km/h**

**Explanation:**

Formula:

`Speed = Distance ÷ Time`

Calculation:

`120 ÷ 2 = 60 km/h`

### Question 8: Number series

Find the next number in the series:

`2, 6, 12, 20, 30, ?`

**Answer: 42**

**Explanation:**

Look at the differences between consecutive numbers:

-   6 − 2 = 4
-   12 − 6 = 6
-   20 − 12 = 8
-   30 − 20 = 10

The differences increase by 2 each time. The next difference is 12.

`30 + 12 = 42`

### Question 9: Ratio with a given total

Two numbers are in the ratio 4:5. Their sum is 45. Find the smaller
number.

**Answer: 20**

**Explanation:**

-   Total parts = 4 + 5 = 9
-   One part = 45 ÷ 9 = 5
-   Smaller number = 4 × 5 = **20**

### Question 10: Loss percentage

An item is purchased for ₹8,000 and sold for ₹7,200. Find the loss
percentage.

**Answer: 10% loss**

**Explanation:**

-   Cost Price (CP) = ₹8,000
-   Selling Price (SP) = ₹7,200
-   Loss = CP − SP = 8,000 − 7,200 = ₹800
-   Loss percentage = (Loss ÷ CP) × 100
-   = (800 ÷ 8,000) × 100 = **10%**

### Aptitude formulas to remember

  Topic             Formula
  ----------------- ------------------------
  Percentage        (Part ÷ Whole) × 100
  Profit            SP − CP
  Profit %          (Profit ÷ CP) × 100
  Loss              CP − SP
  Loss %            (Loss ÷ CP) × 100
  Average           Sum ÷ Number of values
  Simple Interest   (P × R × T) ÷ 100
  Speed             Distance ÷ Time
  One day's work    1 ÷ Number of days

------------------------------------------------------------------------

## 3. DSA Practice

### Problem 1: Remove duplicates without using `set()`

``` python
numbers = [10, 20, 10, 30, 20, 40, 50, 30]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)
```

**Output:** `[10, 20, 30, 40, 50]`

**Learning:** Check membership with `if num not in unique_numbers`, then
use `.append()` to add a new value.

### Problem 2: Find the second-largest distinct number

``` python
numbers = [10, 30, 20, 50, 40]

largest = float("-inf")
secondLargest = float("-inf")

for num in numbers:
    if num > largest:
        secondLargest = largest
        largest = num
    elif num > secondLargest and num != largest:
        secondLargest = num

print("Second largest:", secondLargest)
```

**Output:** `Second largest: 40`

**Learning:** Update the previous largest value into `secondLargest`.
The `elif` condition excludes duplicates of the largest value.

Example: For `[10, 20, 20, 30, 30]`, the second-largest distinct number
is `20`.

### Problem 3: Count frequency using a dictionary

``` python
numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

for num, count in frequency.items():
    print(num, "appears", count, "times")
```

**Output:**

``` text
10 appears 3 times
20 appears 2 times
30 appears 1 times
40 appears 1 times
```

**Learning:** - A dictionary stores key-value pairs. -
`frequency[num] += 1` increments an existing count. -
`frequency[num] = 1` initializes a new count. - `.items()` returns
key-value pairs.

------------------------------------------------------------------------

## 4. Python Interview Quiz -- 9/10

  ------------------------------------------------------------------------
                           No. Topic                 Key point
  ---------------------------- --------------------- ---------------------
                             1 List vs tuple         List is mutable;
                                                     tuple is immutable.

                             2 `==` vs `is`          `==` checks value
                                                     equality; `is` checks
                                                     object identity.

                             3 `__init__()`          Initializes an
                                                     object's attributes.

                             4 `append()` vs         `append()` adds one
                               `extend()`            item; `extend()` adds
                                                     items from an
                                                     iterable.

                             5 `y = x`               Both names refer to
                                                     the same list object.

                             6 Dictionary            Stores key-value
                                                     pairs.

                             7 Negative indexing     `numbers[-1]`
                                                     accesses the last
                                                     element.

                             8 `break`               Stops the loop
                                                     immediately.
                                                     **Revise: answered
                                                     incorrectly.**

                             9 `[::-1]`              Reverses a sequence.

                            10 `return`              Sends a result back
                                                     to the function
                                                     caller.
  ------------------------------------------------------------------------

### Revise: `break`, `continue`, and `pass`

``` python
# break: terminates the loop
for num in range(1, 5):
    if num == 3:
        break
    print(num)  # 1, 2
```

``` python
# continue: skips the current iteration
for num in range(1, 5):
    if num == 3:
        continue
    print(num)  # 1, 2, 4
```

``` python
# pass: does nothing; acts as a placeholder
for num in range(1, 4):
    if num == 2:
        pass
    print(num)  # 1, 2, 3
```

## 5. OOP Quiz -- 9/10

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  Class                               A blueprint for creating objects.

  Object                              An instance of a class.

  `self`                              Refers to the current object.

  `__init__()`                        Initializes object attributes.

  Inheritance                         A child class acquires features
                                      from a parent class.

  Encapsulation                       Bundles data and methods and
                                      controls access to data.

  Polymorphism                        The same interface or method can
                                      behave differently.

  `super()`                           Provides access to parent-class
                                      methods.

  Class variable                      A variable defined at class level.

  Four OOP pillars                    Encapsulation, inheritance,
                                      polymorphism, abstraction.
  -----------------------------------------------------------------------

**Incorrect answer to revise:** An object is an instance of a class, not
a blueprint.

Example:

``` python
class Employee:
    company = "Infosys"

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("My name is", self.name)


employee1 = Employee("Sachin")
employee1.introduce()
print(employee1.company)
```

## 6. Communication -- Self-Introduction

### Refined version

> Good evening. Thank you for the opportunity.\
> My name is Sachin Navi. I have completed my Bachelor's degree in
> Computer Science and Engineering from Tontadarya College of
> Engineering.
>
> My core skills include Python, SQL, MySQL, Pandas, NumPy, Power BI,
> Advanced Excel, and REST API testing using Postman.
>
> I have worked on three projects: Employee Management System, Business
> Insight 360, and Hotel Booking Data Analysis.
>
> I am looking for an entry-level Data Analyst role where I can apply my
> skills, learn new technologies, and contribute to meaningful business
> outcomes.
>
> That's all about me. Thank you.

**Practice reminders:** - Say "My core skills include..." rather than
"My core skill include...". - Say "I have worked on three projects..."
rather than "I have work on three projects...". - Pronounce the project
name clearly: "Business Insight 360". - Speak steadily and pause between
sections.

## 7. Mock Interview Practice

### Q1. Explain your Employee Management System project.

Points practiced: - Purpose: Manage employee information in an organized
way. - Technologies: Python, REST APIs, MySQL, and Postman. - Areas
mentioned: Employee details, salary, and leave-related information.

Suggested answer:

> The main purpose of my Employee Management System project is to manage
> employee information in an organized way. It helps handle employee
> details and related information such as salary and leave records. I
> used Python, REST APIs, and MySQL, and I used Postman to test the
> APIs.

Only describe features that you actually implemented.

### Q2. What challenge did you face, and how did you solve it?

Suggested answer:

> One challenge I faced was handling missing fields in the input data
> during API testing. I addressed this by adding validation checks
> before processing requests.

### Q3. Why should we hire you?

Suggested answer:

> You should hire me because I have knowledge of Python, SQL, MySQL,
> REST APIs, Postman, and Power BI. I am a quick learner, adaptable, and
> willing to learn new technologies. I can work well with a team and
> contribute to the organization.

## 8. Revision Checklist

-   [ ] Revise aptitude formulas and redo the 10 questions.
-   [ ] Revise `break`, `continue`, and `pass`.
-   [ ] Practice removing duplicates without `set()`.
-   [ ] Practice finding the second-largest distinct number.
-   [ ] Practice counting element frequency with a dictionary.
-   [ ] Revise class, object, `self`, and `__init__()`.
-   [ ] Revise inheritance, encapsulation, polymorphism, and
    abstraction.
-   [ ] Speak the self-introduction aloud.
-   [ ] Practice explaining the Employee Management System.
-   [ ] Practice the "Why should we hire you?" answer.

## 9. Day 3 Preview

1.  Aptitude: mixed practice questions.
2.  DSA: string problems and basic searching.
3.  Python: functions, exceptions, and file handling.
4.  OOP: write a small class-based program.
5.  Communication: explain one project in 1--2 minutes.
6.  Mock interview: Python fundamentals and project discussion.
7.  Job search: review suitable openings and record applications.

------------------------------------------------------------------------

**Day 2 takeaway:** Good progress in aptitude, DSA fundamentals, Python
concepts, OOP, and speaking practice. Keep revising loop control
statements and practice explaining projects with clear, specific
examples.
