# Stored Procedures in MySQL

## 1. Introduction to Stored Procedures

A **Stored Procedure** is a collection of SQL statements stored inside the database that can be executed whenever required.

Instead of writing the same SQL queries repeatedly, we can create a stored procedure once and call it multiple times.

**Advantages:**
- Reusability of SQL code.
- Reduces repetitive query writing.
- Improves code organization.
- Supports parameters.
- Can perform multiple SQL operations together.
- Helps manage database logic.

---

## 2. Creating a Stored Procedure

### Syntax

```sql
DELIMITER //

CREATE PROCEDURE procedure_name()
BEGIN
    -- SQL statements
END //

DELIMITER ;
```

- `CREATE PROCEDURE` – creates a stored procedure.
- `BEGIN` – starts the procedure body.
- `END` – ends the procedure body.
- `DELIMITER` – temporarily changes the statement delimiter so MySQL can recognize the procedure definition correctly.

### Example

```sql
DELIMITER //

CREATE PROCEDURE GetEmployees()
BEGIN
    SELECT * FROM employees;
END //

DELIMITER ;
```

---

## 3. Calling a Stored Procedure

To execute a stored procedure, we use the `CALL` statement.

```sql
CALL GetEmployees();
```

This executes the SQL statements inside `GetEmployees`.

---

## 4. Stored Procedure with IN Parameter

An `IN` parameter allows us to pass a value into a stored procedure.

### Example: Get employee by ID

```sql
DELIMITER //

CREATE PROCEDURE GetEmployeeById(IN emp_id INT)
BEGIN
    SELECT *
    FROM employees
    WHERE employee_id = emp_id;
END //

DELIMITER ;
```

### Calling the procedure

```sql
CALL GetEmployeeById(101);
```

Here, `101` is passed to the `emp_id` parameter.

---

## 5. Stored Procedure with Multiple IN Parameters

```sql
DELIMITER //

CREATE PROCEDURE GetEmployeesBySalary(
    IN min_salary DECIMAL(10,2),
    IN max_salary DECIMAL(10,2)
)
BEGIN
    SELECT *
    FROM employees
    WHERE salary BETWEEN min_salary AND max_salary;
END //

DELIMITER ;
```

### Calling

```sql
CALL GetEmployeesBySalary(30000, 80000);
```

This retrieves employees whose salary is between 30,000 and 80,000.

---

## 6. Stored Procedure with OUT Parameter

An `OUT` parameter returns a value from the procedure to the caller.

### Example: Count employees

```sql
DELIMITER //

CREATE PROCEDURE CountEmployees(OUT total INT)
BEGIN
    SELECT COUNT(*) INTO total
    FROM employees;
END //

DELIMITER ;
```

### Calling

```sql
CALL CountEmployees(@total);

SELECT @total;
```

`@total` is a session variable that stores the result returned by the procedure.

---

## 7. Stored Procedure with INOUT Parameter

An `INOUT` parameter accepts a value and can modify and return that value.

### Example

```sql
DELIMITER //

CREATE PROCEDURE DoubleValue(INOUT num INT)
BEGIN
    SET num = num * 2;
END //

DELIMITER ;
```

### Calling

```sql
SET @number = 10;

CALL DoubleValue(@number);

SELECT @number;
```

**Output:**

| @number |
|---:|
| 20 |

The procedure receives `10`, doubles it and returns `20`.

---

## 8. Stored Procedure with UPDATE

Stored procedures can also modify database records.

### Example: Increase employee salary

```sql
DELIMITER //

CREATE PROCEDURE IncreaseSalary(IN emp_id INT, IN increment_amount DECIMAL(10,2))
BEGIN
    UPDATE employees
    SET salary = salary + increment_amount
    WHERE employee_id = emp_id;
END //

DELIMITER ;
```

### Calling

```sql
CALL IncreaseSalary(101, 5000);
```

This increases the salary of employee `101` by `5000`.

---

## 9. Stored Procedure with IF-ELSE

Stored procedures can use conditional logic.

```sql
DELIMITER //

CREATE PROCEDURE CheckSalary(IN emp_id INT)
BEGIN
    DECLARE emp_salary DECIMAL(10,2);

    SELECT salary INTO emp_salary
    FROM employees
    WHERE employee_id = emp_id;

    IF emp_salary >= 50000 THEN
        SELECT 'High Salary' AS Result;
    ELSE
        SELECT 'Normal Salary' AS Result;
    END IF;
END //

DELIMITER ;
```

### Calling

```sql
CALL CheckSalary(101);
```

---

## 10. Stored Procedure with LOOPING Logic

Stored procedures can use loops such as `WHILE`, `LOOP`, and `REPEAT` to execute statements repeatedly.

### Example: WHILE loop

```sql
DELIMITER //

CREATE PROCEDURE PrintNumbers()
BEGIN
    DECLARE counter INT DEFAULT 1;

    WHILE counter <= 5 DO
        SELECT counter;
        SET counter = counter + 1;
    END WHILE;
END //

DELIMITER ;
```

### Calling

```sql
CALL PrintNumbers();
```

---

## 11. Viewing Stored Procedures

### Show stored procedures

```sql
SHOW PROCEDURE STATUS
WHERE Db = 'your_database_name';
```

### View procedure definition

```sql
SHOW CREATE PROCEDURE GetEmployees;
```

---

## 12. Dropping a Stored Procedure

To delete a stored procedure:

```sql
DROP PROCEDURE GetEmployees;
```

To avoid an error if it doesn't exist:

```sql
DROP PROCEDURE IF EXISTS GetEmployees;
```

---

## 13. IN vs OUT vs INOUT

| Parameter | Purpose | Example |
|---|---|---|
| `IN` | Passes a value into the procedure | Employee ID |
| `OUT` | Returns a value from the procedure | Employee count |
| `INOUT` | Passes a value in and modifies it | Double a number |

---

## 14. Stored Procedure vs Function

| Feature | Stored Procedure | Function |
|---|---|---|
| Invocation | `CALL` | Used in `SELECT` or expressions |
| Return value | Can return values through OUT/INOUT | Returns a value using `RETURN` |
| Parameters | IN, OUT, INOUT | Generally IN parameters |
| SQL operations | Can execute multiple operations | More restricted |
| Use case | Perform a task or workflow | Calculate and return a value |

---

## 15. Real-World Use Cases

Stored procedures are commonly used for:

- Banking transactions.
- Salary updates.
- Order processing.
- Generating reports.
- Data validation.
- Inventory management.
- Employee management.

---

## Quick Revision

- A stored procedure is a reusable block of SQL statements stored in a database.
- `CREATE PROCEDURE` creates it.
- `CALL` executes it.
- `IN` passes values into a procedure.
- `OUT` returns values.
- `INOUT` accepts and modifies values.
- `DELIMITER` helps define procedure blocks in MySQL.
- Procedures can contain conditions, loops, and multiple SQL statements.
