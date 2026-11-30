# SQL Functions in MySQL

## 1. Introduction to SQL Functions

A **SQL Function** is a reusable block of code that performs an operation and returns a value.

Functions help us perform calculations, manipulate strings, process dates, and work with data more efficiently.

Functions are broadly categorized into:

- **Built-in Functions** – Functions already provided by MySQL.
- **User-Defined Functions (UDFs)** – Functions created by users.

---

## 2. Types of SQL Functions

### Built-in Functions

MySQL provides built-in functions for different operations.

| Category | Examples |
|---|---|
| String Functions | `CONCAT()`, `UPPER()`, `LOWER()` |
| Numeric Functions | `ROUND()`, `ABS()`, `CEIL()` |
| Aggregate Functions | `SUM()`, `AVG()`, `COUNT()` |
| Date Functions | `NOW()`, `CURDATE()`, `DATEDIFF()` |
| Conditional Functions | `IF()`, `IFNULL()`, `COALESCE()` |

---

## 3. String Functions

String functions manipulate text values.

### CONCAT()

Combines multiple strings.

```sql
SELECT CONCAT('Hello', ' ', 'World');
```

**Output:**

| Result |
|---|
| Hello World |

### UPPER()

Converts text to uppercase.

```sql
SELECT UPPER('mysql');
```

**Output:** `MYSQL`

### LOWER()

Converts text to lowercase.

```sql
SELECT LOWER('SQL');
```

**Output:** `sql`

### LENGTH()

Returns the length of a string in bytes.

```sql
SELECT LENGTH('Hello');
```

**Output:** `5`

### SUBSTRING()

Extracts a portion of a string.

```sql
SELECT SUBSTRING('Database', 1, 4);
```

**Output:** `Data`

---

## 4. Numeric Functions

Numeric functions perform mathematical operations.

### ROUND()

```sql
SELECT ROUND(15.678, 2);
```

**Output:** `15.68`

### ABS()

Returns the absolute value.

```sql
SELECT ABS(-25);
```

**Output:** `25`

### CEIL()

Returns the smallest integer greater than or equal to a number.

```sql
SELECT CEIL(10.3);
```

**Output:** `11`

### FLOOR()

Returns the largest integer less than or equal to a number.

```sql
SELECT FLOOR(10.9);
```

**Output:** `10`

---

## 5. Aggregate Functions

Aggregate functions perform calculations on multiple rows and return a single result.

| Function | Description |
|---|---|
| `COUNT()` | Counts rows |
| `SUM()` | Calculates total |
| `AVG()` | Calculates average |
| `MIN()` | Returns minimum value |
| `MAX()` | Returns maximum value |

### Examples

```sql
SELECT COUNT(*) FROM employees;

SELECT SUM(salary) FROM employees;

SELECT AVG(salary) FROM employees;

SELECT MIN(salary) FROM employees;

SELECT MAX(salary) FROM employees;
```

---

## 6. Date Functions

Date functions help us work with dates and time.

### NOW()

Returns the current date and time.

```sql
SELECT NOW();
```

### CURDATE()

Returns the current date.

```sql
SELECT CURDATE();
```

### DATEDIFF()

Returns the difference between two dates in days.

```sql
SELECT DATEDIFF('2026-12-31', '2026-11-30');
```

### DATE_ADD()

Adds an interval to a date.

```sql
SELECT DATE_ADD(CURDATE(), INTERVAL 10 DAY);
```

### DATE_SUB()

Subtracts an interval from a date.

```sql
SELECT DATE_SUB(CURDATE(), INTERVAL 5 DAY);
```

---

## 7. Conditional Functions

### IF()

Returns a value based on a condition.

```sql
SELECT IF(100 > 50, 'Yes', 'No');
```

**Output:** `Yes`

### IFNULL()

Returns an alternative value if the expression is NULL.

```sql
SELECT IFNULL(NULL, 'Not Available');
```

**Output:** `Not Available`

### COALESCE()

Returns the first non-NULL value.

```sql
SELECT COALESCE(NULL, NULL, 'Hello', 'World');
```

**Output:** `Hello`

---

## 8. User-Defined Functions (UDF)

A User-Defined Function is a function created by the user to perform a specific operation and return a value.

### Syntax

```sql
DELIMITER //

CREATE FUNCTION function_name(parameters)
RETURNS datatype
DETERMINISTIC
BEGIN
    -- Statements
    RETURN value;
END //

DELIMITER ;
```

- `CREATE FUNCTION` – creates the function.
- `RETURNS` – specifies the return data type.
- `DETERMINISTIC` – indicates the function returns the same result for the same inputs, assuming relevant conditions are unchanged.
- `RETURN` – returns a value to the caller.

---

## 9. Creating a User-Defined Function

### Example: Calculate annual salary

```sql
DELIMITER //

CREATE FUNCTION AnnualSalary(monthly_salary DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
BEGIN
    RETURN monthly_salary * 12;
END //

DELIMITER ;
```

### Calling the Function

```sql
SELECT AnnualSalary(30000);
```

**Output:**

| AnnualSalary(30000) |
|---:|
| 360000.00 |

---

## 10. Function with Variables

Functions can declare local variables to store intermediate values.

### Example: Calculate bonus

```sql
DELIMITER //

CREATE FUNCTION CalculateBonus(salary DECIMAL(10,2))
RETURNS DECIMAL(10,2)
DETERMINISTIC
BEGIN
    DECLARE bonus DECIMAL(10,2);

    SET bonus = salary * 0.10;

    RETURN bonus;
END //

DELIMITER ;
```

### Calling

```sql
SELECT CalculateBonus(50000);
```

**Output:** `5000.00`

---

## 11. Using Functions Inside SELECT

Functions can be used inside SQL statements.

```sql
SELECT employee_name,
       salary,
       AnnualSalary(salary) AS annual_salary
FROM employees;
```

This calculates the annual salary for each employee.

---

## 12. Viewing Functions

### Show functions

```sql
SHOW FUNCTION STATUS
WHERE Db = 'your_database_name';
```

### View function definition

```sql
SHOW CREATE FUNCTION AnnualSalary;
```

---

## 13. Dropping a Function

```sql
DROP FUNCTION AnnualSalary;
```

To avoid an error if it does not exist:

```sql
DROP FUNCTION IF EXISTS AnnualSalary;
```

---

## 14. Stored Procedure vs Function

| Feature | Stored Procedure | Function |
|---|---|---|
| Execution | `CALL` | Used in `SELECT` or expressions |
| Return value | Can return values using OUT/INOUT | Must return a value |
| Parameters | IN, OUT, INOUT | Generally IN |
| Usage | Perform tasks or workflows | Calculate and return a value |
| Invocation | `CALL procedure_name()` | `SELECT function_name()` |
| Can be used in SELECT | Not directly like a function | Yes, where permitted |

---

## 15. Real-World Applications

SQL functions are used for:

- Calculating salaries and bonuses.
- Formatting names and text.
- Calculating age.
- Date calculations.
- Data transformation.
- Reusable business calculations.
- Generating derived values.

---

## Quick Revision

- A function performs an operation and returns a value.
- MySQL has built-in functions and user-defined functions.
- `CREATE FUNCTION` creates a custom function.
- `RETURNS` specifies the return data type.
- `RETURN` returns the result.
- Functions can be used inside `SELECT` statements.
- Functions are useful for reusable calculations and data manipulation.
