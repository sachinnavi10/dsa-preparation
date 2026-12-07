# Day 4 -- Software Job Preparation Notes

**Date:** 7 December 2026

## Day 4 Overview

Today's preparation covered aptitude (ratios and mixtures), DSA (lists,
dictionaries, sets, hashing), SQL/database interview questions, REST
APIs, FastAPI fundamentals, and a small FastAPI practical exercise.

## 1. Aptitude -- Ratios, Proportions, and Mixtures

**Score: 8/10 (80%)**

  Question                       Working           Answer
  ------------------------------ ----------------- --------------
  Boys:girls = 4:3; 40 boys      40 ÷ 4 × 3        30 girls
  Ratio 5:7; sum 60              60 ÷ 12 × 5       25 (smaller)
  Milk:water = 3:2; total 25 L   25 ÷ 5 × 3        15 L milk
  Ratio 2:5; smaller = 18        18 ÷ 2 × 5        45 (larger)
  ₹800 divided 3:5               800 ÷ 8 × 5       ₹500 (Amit)
  Boys:girls = 5:4; total 36     36 ÷ 9 × 5        20 boys
  Ratio 7:9; difference 10       10 ÷ 2 × 7        35 (smaller)
  Milk:water = 4:1; milk 20 L    20 ÷ 4 × 1        5 L water
  Father:son = 5:2; father 40    40 ÷ 5 × 2        16 years
  Milk 10 L, water 5 L           10:5 simplified   2:1

**Key formulas** - Total parts = sum of ratio parts. - One part = total
quantity ÷ total parts. - Required share = one part × the required ratio
part. - For difference questions, difference in parts = larger ratio
part − smaller ratio part. - Simplify ratios by dividing both terms by
their highest common factor.

**Revision:** Pay special attention to mixture questions and identify
whose/component's share is being asked.

## 2. DSA -- Lists, Dictionaries, Sets, and Hashing

### Problem 1: Remove duplicates without `set()`

``` python
numbers = [1, 2, 2, 3, 4, 4, 5]
unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

print(unique)
```

Output: `[1, 2, 3, 4, 5]`

-   `unique` stores values already encountered.
-   `if i not in unique` prevents duplicates.
-   `append()` adds a value to a list.
-   Use `print()` in standalone code; use `return` inside a function.
-   Worst-case time complexity: **O(n²)** because list membership
    checking can take O(n) for each of n elements.

### Problem 2: Count frequency using a dictionary

``` python
numbers = [1, 2, 2, 3, 3, 3, 4]
d = {}

for i in numbers:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print(d)
```

Output: `{1: 1, 2: 2, 3: 3, 4: 1}`

-   If the key exists, increase its count.
-   Otherwise, initialize its count to 1.
-   `d.items()` returns key-value pairs.

### Problem 3: Find duplicates using sets

``` python
numbers = [10, 20, 30, 20, 40, 10, 50]
seen = set()
duplicates = set()

for i in numbers:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)

print(duplicates)
```

Output: `{10, 20}` (set order is not guaranteed).

-   `seen` stores numbers already visited.
-   `duplicates` stores numbers encountered again.
-   Use `add()` to add an element to a set.

### Problem 4: First non-repeating element

``` python
numbers = [4, 5, 1, 2, 0, 4, 1, 2]
d = {}

for i in numbers:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in numbers:
    if d[i] == 1:
        print(i)
        break
```

Output: `5`

Important: Loop through the original list in the second pass to preserve
its order and find the **first** non-repeating element.

### Problem 5: Two Sum using a dictionary

``` python
numbers = [2, 7, 11, 15]
target = 9
seen = {}

for i in range(len(numbers)):
    complement = target - numbers[i]

    if complement in seen:
        print([seen[complement], i])
        break

    seen[numbers[i]] = i
```

Output: `[0, 1]`

Another practice example:

``` python
numbers = [3, 2, 4]
target = 6
seen = {}

for num in range(len(numbers)):
    complement = target - numbers[num]

    if complement in seen:
        print([seen[complement], num])
        break

    seen[numbers[num]] = num
```

Output: `[1, 2]`

**How it works** - `complement = target - numbers[i]` calculates the
number needed to reach the target. - `seen[numbers[i]] = i` stores the
number as the dictionary key and its index as the value. - Example:
`seen[2] = 0` means number 2 is at index 0. - Check whether the
complement is already in `seen` before storing the current number.

## 3. SQL and Database Interview Preparation

### Primary Key vs Foreign Key

**Primary Key** - Uniquely identifies each record in a table. - Cannot
contain duplicate or NULL values. - A table has one primary key
constraint; it can consist of multiple columns.

**Foreign Key** - Establishes a relationship between tables. -
References a candidate key in another table, commonly its primary key. -
Can contain duplicate values. - Can contain NULL values unless a
`NOT NULL` constraint is applied.

Example: `employee_id` can be the primary key in an Employees table.
`department_id` can be a foreign key referencing the Departments table.

### SQL JOIN types

  -----------------------------------------------------------------------
  JOIN                                Meaning
  ----------------------------------- -----------------------------------
  INNER JOIN                          Returns rows with matching values
                                      in both tables.

  LEFT JOIN                           Returns all rows from the left
                                      table and matching rows from the
                                      right table.

  RIGHT JOIN                          Returns all rows from the right
                                      table and matching rows from the
                                      left table.

  FULL OUTER JOIN                     Returns matching and non-matching
                                      rows from both tables.
  -----------------------------------------------------------------------

When there is no matching row, columns from the other table are returned
as `NULL`.

### DELETE vs TRUNCATE vs DROP

  -----------------------------------------------------------------------
  Feature           DELETE            TRUNCATE          DROP
  ----------------- ----------------- ----------------- -----------------
  Effect            Removes selected  Removes all rows  Removes the table
                    rows (or all rows                   
                    if no filter)                       

  `WHERE`           Supported         Not supported     Not applicable

  Table structure   Remains           Remains           Removed

  Rollback          Depends on        Depends on        Depends on
                    transaction and   database and      database and
                    database          transaction       transaction
  -----------------------------------------------------------------------

Examples:

``` sql
DELETE FROM employees
WHERE employee_id = 101;

TRUNCATE TABLE employees;

DROP TABLE employees;
```

Remember: - `DELETE` = remove rows. - `TRUNCATE` = remove all rows. -
`DROP` = remove the table structure and its data.

## 4. API and REST API Fundamentals

### What is an API?

API stands for **Application Programming Interface**. It allows two
software applications to communicate.

Restaurant analogy: - Customer = Client - Waiter = API - Chef = Server

The customer gives an order to the waiter, the waiter communicates it to
the chef, and the response is delivered to the customer.

### What is a REST API?

REST stands for **Representational State Transfer**. A REST API follows
REST architectural principles and commonly uses HTTP methods to work
with resources.

  HTTP method   Common purpose
  ------------- -----------------------------
  GET           Retrieve data
  POST          Create a resource
  PUT           Update/replace a resource
  PATCH         Partially update a resource
  DELETE        Delete a resource

**GET vs POST** - GET retrieves data from the server. - POST sends data
to the server to create a resource. - `GET /employees` retrieves
employees. - `POST /employees` creates an employee.

## 5. FastAPI Fundamentals and Practical

### Create a FastAPI application

``` python
from fastapi import FastAPI

app = FastAPI()
```

-   `from fastapi import FastAPI` imports the FastAPI class.
-   `FastAPI()` creates a FastAPI application instance.
-   `app` stores the application instance.
-   Use `app` to define API routes and endpoints.

### Create a GET endpoint

``` python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}
```

-   `@app.get("/")` registers a GET route for `/`.
-   `home()` is the function that runs for that route.
-   `return` sends the response to the client.

### Path parameter example

``` python
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {"employee_id": employee_id}
```

For `/employees/101`, the path parameter value is `101`.

### FastAPI decorators

  Decorator         Common purpose
  ----------------- ---------------------
  `@app.get()`      Retrieve data
  `@app.post()`     Create data
  `@app.put()`      Update/replace data
  `@app.delete()`   Delete data

### What is Uvicorn?

Uvicorn is an ASGI web server used to run a FastAPI application.

Install packages:

``` bash
python -m pip install fastapi uvicorn
```

Run the application from the folder containing `main.py`:

``` bash
python -m uvicorn main:app --reload
```

-   `main` = Python file `main.py`.
-   `app` = FastAPI application object inside that file.
-   `--reload` = restarts the development server when code changes.

Useful local URLs: - Application root: `http://127.0.0.1:8000` -
Interactive API documentation: `http://127.0.0.1:8000/docs`

### Practical work completed

-   Installed FastAPI and Uvicorn.
-   Created `main.py`.
-   Started the server using Uvicorn.
-   Opened the application in the browser and confirmed the JSON welcome
    response.
-   Opened the Swagger UI documentation at `/docs`.

The first terminal attempt, `uvicorn main:app --reload`, returned
`command not found`. Running the server through Python's module
invocation worked:

``` bash
python -m uvicorn main:app --reload
```

## 6. Interview and Learning Review

### Concepts answered or practiced

-   Primary Key and Foreign Key definitions.
-   INNER, LEFT, RIGHT, and FULL OUTER JOINs.
-   Basic differences among DELETE, TRUNCATE, and DROP.
-   API and REST API definitions using the restaurant analogy.
-   GET retrieves data; POST creates data.
-   FastAPI application instance and route basics.
-   Uvicorn runs the FastAPI application.
-   `--reload` restarts the development server after code changes.

### Areas to revise

1.  Remember the difference between GET and POST; these were initially
    swapped in the quiz.
2.  Remember `@app.get()` retrieves and `@app.post()` creates.
3.  Practice dictionary key-value storage in Two Sum.
4.  Use the original list when a question asks for the **first**
    non-repeating element.
5.  Review SQL transaction/rollback behavior because it varies by
    database system and transaction context.

## 7. Day 4 Checklist

-   [x] Practice 10 ratio and mixture aptitude questions.
-   [x] Practice removing duplicates without `set()`.
-   [x] Practice dictionary frequency counting.
-   [x] Practice finding duplicates with sets.
-   [x] Practice first non-repeating element.
-   [x] Practice Two Sum using hashing.
-   [x] Review Primary Key and Foreign Key.
-   [x] Review SQL JOINs.
-   [x] Review DELETE, TRUNCATE, and DROP.
-   [x] Review API, REST API, and HTTP methods.
-   [x] Create and run a basic FastAPI application.
-   [x] Open and test the FastAPI documentation page.

## 8. Quick Revision Questions

1.  What is the time complexity of checking membership in a Python list?
2.  Which set method adds an element?
3.  What does `d.items()` return?
4.  Why do we iterate through the original list to find the first
    non-repeating element?
5.  In Two Sum, what does `seen[numbers[i]] = i` store?
6.  What is the difference between a primary key and a foreign key?
7.  What does an INNER JOIN return?
8.  What is the difference between DELETE, TRUNCATE, and DROP?
9.  Which HTTP method retrieves data?
10. What does `uvicorn main:app --reload` do?

**End of Day 4 -- Keep practicing consistently!**
