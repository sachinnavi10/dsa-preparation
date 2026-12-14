# Day 6: Software Job Preparation Notes

**Date:** 10-14 December 2026  
**Topics:** Aptitude, linked lists, SQL, database design, and interview preparation

---

## 1. Aptitude

### Data Interpretation

| Product | Monday | Tuesday |
|---|---:|---:|
| A | 100 | 150 |
| B | 200 | 250 |
| C | 150 | 200 |

**Calculated answers**

| Question | Calculation | Answer |
|---|---:|---:|
| Product A total | 100 + 150 | 250 |
| Monday total | 100 + 200 + 150 | 450 |
| Product B increase | (250 - 200) / 200 x 100 | 25% |
| Tuesday:Monday ratio | 600:450 | 4:3 |
| Product C increase | (200 - 150) / 150 x 100 | 33.33% |
| Product A average | (100 + 150) / 2 | 125 |
| Total increase | 600 - 450 | 150 |
| Product A Tuesday:C Monday | 150:150 | 1:1 |
| Product A + B Tuesday | 150 + 250 | 400 |
| Product B share on Monday | 200 / 450 x 100 | 44.44% |

### Quantitative Practice

1. 40% of 600 are women, so men = 600 - 240 = 360.
2. For a 20% discount, a selling price of ₹1,200 represents 80% of the marked price:
   - Marked price = 1,200 / 0.80 = ₹1,500.
3. Speed = 240 / 4 = 60 km/h.
4. Five numbers have an average of 30, so their sum is 150.
   - Fifth number = 150 - 120 = 30.
5. Profit percentage = (1,000 - 800) / 800 x 100 = 25%.
6. Simple interest = (5,000 x 10 x 3) / 100 = ₹1,500.
7. If savings are 40% of salary and total savings are ₹12,000:
   - Salary = 12,000 / 0.40 = ₹30,000.
8. A and B together take 6 days, while A alone takes 10 days:
   - B's work rate = 1/6 - 1/10 = 1/15.
   - B alone takes 15 days.
9. If 240 is 120% of the original number:
   - Original number = 240 / 1.20 = 200.
10. For CP ₹1,500 and MP ₹2,000:
    - Selling price after a 10% discount = 2,000 x 0.90 = ₹1,800.
    - Profit = 1,800 - 1,500 = ₹300.
    - Profit percentage = 300 / 1,500 x 100 = 20%.

**Aptitude score:** 16/19 valid questions, or 84.2%. One question was excluded because its options were incorrect.

---

## 2. Data Structures and Algorithms

## 2.1 Singly Linked List

A singly linked list stores a sequence of nodes. Each node has:

- `data`: the stored value.
- `next`: a reference to the next node.

The `next` reference of the last node is `None`.

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
```

### Creating and Linking Nodes

```python
first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third
```

The resulting structure is:

```text
10 -> 20 -> 30 -> None
```

### Traversing the List

```python
current = first

while current is not None:
    print(current.data)
    current = current.next
```

Keep the loop condition as `current is not None`, and advance with `current = current.next`.

### Inserting a Node

To insert `15` after `10`:

```python
new_node = Node(15)
new_node.next = first.next
first.next = new_node
```

Connect `new_node.next` before changing `first.next`. Otherwise, the existing link to `20` will be lost.

The new structure is:

```text
10 -> 15 -> 20 -> 30 -> None
```

### Deleting a Node

To delete `20`, update the link of `10`:

```python
first.next = first.next.next
```

Only a node to which another node is linked can be removed cleanly.

### Basic Operations

```python
def find_sum(head):
    total = 0
    current = head

    while current is not None:
        total += current.data
        current = current.next

    return total


def find_largest(head):
    if head is None:
        return None

    largest = head.data
    current = head.next

    while current is not None:
        if current.data > largest:
            largest = current.data
        current = current.next

    return largest


def count_nodes(head):
    total = 0
    current = head

    while current is not None:
        total += 1
        current = current.next

    return total
```

**Complexity:**

- Traversal: O(n)
- Sum: O(n)
- Maximum: O(n)
- Node count: O(n)
- Extra space: O(1)

---

## 3. SQL Fundamentals

Assumed `employees` table:

| id | name | department | salary |
|---:|---|---|---:|
| 1 | Rahul | IT | 30000 |
| 2 | Priya | HR | 35000 |
| 3 | Amit | IT | 40000 |
| 4 | Sneha | Finance | 45000 |

### Filtering and Sorting

```sql
SELECT *
FROM employees
WHERE department = 'IT';

SELECT name, salary
FROM employees
WHERE salary > 30000;

SELECT *
FROM employees
ORDER BY salary DESC;
```

### Aggregation

```sql
SELECT department, COUNT(*)
FROM employees
GROUP BY department;

SELECT department, AVG(salary)
FROM employees
GROUP BY department;
```

Common aggregate functions:

- `COUNT(*)`: counts rows.
- `AVG(column)`: calculates the average.
- `MAX(column)`: finds the maximum value.
- `MIN(column)`: finds the minimum value.

### WHERE vs HAVING

`WHERE` filters rows before grouping.

```sql
SELECT department, COUNT(*)
FROM employees
WHERE salary > 30000
GROUP BY department;
```

`HAVING` filters grouped results after `GROUP BY`.

```sql
SELECT department, COUNT(*)
FROM employees
GROUP BY department
HAVING COUNT(*) > 1;
```

### Updating and Deleting Rows

```sql
UPDATE employees
SET salary = 40000
WHERE id = 1;

DELETE FROM employees
WHERE id = 3;
```

Always include a suitable `WHERE` clause. Without it, an update or delete can affect every row.

### Finding the Second-Highest Distinct Salary

```sql
SELECT MAX(salary)
FROM employees
WHERE salary < (
    SELECT MAX(salary)
    FROM employees
);
```

The inner query finds the highest salary. The outer query finds the maximum salary lower than that value.

### DISTINCT

`DISTINCT` removes duplicate values from a query result. It does not delete data from the table.

```sql
SELECT DISTINCT department
FROM employees;
```

---

## 4. SQL JOINs

| JOIN type | Result |
|---|---|
| `INNER JOIN` | Only matching rows from both tables |
| `LEFT JOIN` | All rows from the left table plus matching right-table rows |
| `RIGHT JOIN` | All rows from the right table plus matching left-table rows |
| `FULL OUTER JOIN` | All rows from both tables, matched where possible |

### INNER JOIN Example

```sql
SELECT e.name, d.department_name
FROM employees AS e
INNER JOIN departments AS d
    ON e.department_id = d.department_id;
```

The `ON` clause identifies the relationship between the tables.

---

## 5. Database Constraints and Design

### Constraints

| Constraint | Purpose |
|---|---|
| `PRIMARY KEY` | Uniquely identifies each row and cannot be `NULL` |
| `FOREIGN KEY` | References a key in another table |
| `UNIQUE` | Prevents duplicate values |
| `NOT NULL` | Prevents a `NULL` value |
| `DEFAULT` | Provides a value when none is supplied |
| `AUTO_INCREMENT` | Automatically generates integer IDs in MySQL |

### Department Table

```sql
CREATE TABLE department (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);
```

Insert IDs explicitly:

```sql
INSERT INTO department (department_id, department_name)
VALUES
    (101, 'IT'),
    (102, 'HR'),
    (103, 'Finance');
```

Or let MySQL generate the IDs:

```sql
INSERT INTO department (department_name)
VALUES
    ('IT'),
    ('HR'),
    ('Finance');
```

### Employee Table

```sql
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department_id INT,
    FOREIGN KEY (department_id)
        REFERENCES department(department_id)
);
```

A foreign key connects an employee to a department. Multiple employees can have the same `department_id`.

### Normalization

- **1NF:** Store atomic values and avoid lists or repeated values in a cell.
- **2NF:** Satisfy 1NF and remove partial dependencies from a composite key.
- **3NF:** Satisfy 2NF and remove transitive dependencies so non-key columns depend only on the primary key.

---

## 6. SQL Interview Revision

Be ready to compare:

1. `DELETE`, `TRUNCATE`, and `DROP`
2. `ORDER BY` and `GROUP BY`
3. `WHERE` and `HAVING`
4. Primary key and foreign key
5. `DISTINCT` and `DELETE`
6. `INNER JOIN`, `LEFT JOIN`, and `RIGHT JOIN`
7. 1NF, 2NF, and 3NF
8. Subqueries and finding the second-highest salary

**Quiz results:**

- Earlier fundamentals quiz: 16/20
- Later review: 15/18

Review missed concepts rather than only memorizing SQL syntax.

---

## 7. Employee Management System

The project practice uses Python, FastAPI, MySQL, REST APIs, and Postman.

**Employee fields**

- Name
- Email
- Department
- Salary

**API operations**

- List employees
- Create an employee
- Search employees
- Retrieve an employee by ID
- Update an employee
- Delete an employee

A successful `POST` request returns HTTP `201 Created`. A duplicate email can return HTTP `409 Conflict`. FastAPI Swagger UI is available at `/docs` when the application is running.

### Employee-Department JOIN

```sql
SELECT e.name, d.department_name
FROM employees AS e
INNER JOIN department AS d
    ON e.department_id = d.department_id;
```

### Short Interview Explanation

The Employee Management System is a REST API application for storing and managing employee records. It uses Python and FastAPI for the API, MySQL for persistent storage, and Postman or Swagger UI for testing. The application supports creating, retrieving, updating, deleting, and searching employee records. It also demonstrates SQL joins and relationships between employee and department tables.

---

## 8. Day 6 Checklist

- [x] Practice data interpretation and quantitative aptitude
- [x] Study singly linked list structure and operations
- [x] Practice SQL filtering, sorting, grouping, and aggregates
- [x] Practice JOINs and subqueries
- [x] Study constraints and foreign key relationships
- [x] Review 1NF, 2NF, and 3NF
- [x] Explain the Employee Management System in interview format
