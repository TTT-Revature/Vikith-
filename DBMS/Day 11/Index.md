# Indexes in MySQL

## 1. Introduction to Indexes

An **Index** in a database is a data structure that helps the database retrieve records faster without scanning every row in a table.

Indexes improve the speed of data retrieval operations such as `SELECT`, but they may increase storage usage and slow down operations like `INSERT`, `UPDATE`, and `DELETE` because the index also needs to be maintained.

**Example:** An index in a book helps you find a topic quickly without reading every page.

---

## 2. Why Do We Need Indexes?

Without an index, MySQL may need to perform a Full Table Scan to find the required records.

### Without Index

Suppose we have an `employees` table containing 100,000 records.

```sql
SELECT *
FROM employees
WHERE employee_id = 105;
```

Without an appropriate index, MySQL may scan many or all rows to find employee 105.

### With Index

If an index exists on `employee_id`, MySQL can use that index to locate the matching record more efficiently.

**Benefits:**
- Faster data retrieval.
- Improved performance for filtering.
- Helps with joins.
- Can improve sorting and grouping operations when suitable.
- Helps enforce uniqueness when using unique indexes.

---

## 3. How Does an Index Work?

MySQL commonly uses **B-tree indexes** (specifically B+ tree structures for InnoDB's standard index types) to organize indexed values.

Instead of searching through every row, the database can navigate the index structure to locate the relevant values.

### Without Index

```text
Row 1 → Row 2 → Row 3 → Row 4 → Row 5 → ...
```

The database may examine rows sequentially.

### With Index

```text
                 Index
              /        \
          100-200      201-300
          /    \        /    \
        Rows   Rows   Rows   Rows
```

The index helps direct the search toward the relevant records instead of scanning the entire table.

---

## 4. Creating an Index

### Syntax

```sql
CREATE INDEX index_name
ON table_name(column_name);
```

### Example

```sql
CREATE INDEX idx_employee_name
ON employees(employee_name);
```

This creates an index on the `employee_name` column.

---

## 5. Using an Index

Indexes are generally used automatically by MySQL's query optimizer when it determines that using an index is beneficial.

```sql
SELECT *
FROM employees
WHERE employee_name = 'Rahul';
```

If a suitable index exists on `employee_name`, MySQL may use it to retrieve the matching records more efficiently.

We do not need to explicitly mention the index in the query.

---

## 6. Types of Indexes

### 6.1 Primary Key Index

A Primary Key automatically creates an index.

```sql
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100)
);
```

The `employee_id` column is indexed through the primary key.

- Cannot contain NULL values.
- Must contain unique values.
- Only one primary key per table.

### 6.2 Unique Index

A Unique Index ensures that indexed values are unique.

```sql
CREATE UNIQUE INDEX idx_employee_email
ON employees(email);
```

Duplicate non-NULL email values are not allowed.

### 6.3 Single-Column Index

An index created on one column.

```sql
CREATE INDEX idx_salary
ON employees(salary);
```

### 6.4 Composite Index

An index created on multiple columns.

```sql
CREATE INDEX idx_dept_salary
ON employees(department_id, salary);
```

This index is particularly useful for queries that filter or access columns using the leftmost prefix of the index, such as:

```sql
SELECT *
FROM employees
WHERE department_id = 10;
```

And:

```sql
SELECT *
FROM employees
WHERE department_id = 10
AND salary > 50000;
```

The leftmost-prefix rule is important: the composite index on `(department_id, salary)` generally cannot be used as effectively for a query filtering only on `salary` without `department_id`.

### 6.5 Full-Text Index

Used for searching text content in supported text columns.

```sql
CREATE FULLTEXT INDEX idx_description
ON products(description);
```

Example:

```sql
SELECT *
FROM products
WHERE MATCH(description)
AGAINST('laptop');
```

Full-text indexes are useful for text-search scenarios rather than simple equality lookups.

---

## 7. Composite Index and Leftmost Prefix Rule

Suppose we create:

```sql
CREATE INDEX idx_dept_salary_name
ON employees(department_id, salary, employee_name);
```

The index is organized based on the column order.

| Query | Index usefulness |
|---|---|
| `WHERE department_id = 10` | Generally useful |
| `WHERE department_id = 10 AND salary = 50000` | Generally useful |
| `WHERE department_id = 10 AND salary = 50000 AND employee_name = 'Rahul'` | Generally useful |
| `WHERE salary = 50000` | Generally not useful as a direct leftmost-prefix lookup |
| `WHERE employee_name = 'Rahul'` | Generally not useful as a direct leftmost-prefix lookup |

<text color="secondary">Index column order matters when creating composite indexes.</text>

---

## 8. Dropping an Index

To remove an index:

```sql
DROP INDEX index_name
ON table_name;
```

### Example

```sql
DROP INDEX idx_employee_name
ON employees;
```

---

## 9. Viewing Indexes

To view indexes in a table:

```sql
SHOW INDEX FROM employees;
```

This displays details such as:

- Index name.
- Indexed columns.
- Whether the index is unique.
- Index type.
- Column sequence within a composite index.

---

## 10. EXPLAIN – Query Analysis

`EXPLAIN` helps us understand how MySQL plans to execute a query.

```sql
EXPLAIN
SELECT *
FROM employees
WHERE employee_name = 'Rahul';
```

It helps us inspect whether MySQL plans to use an index or perform a table scan.

Common fields include:

| Field | Meaning |
|---|---|
| `type` | Access method |
| `possible_keys` | Indexes MySQL could potentially use |
| `key` | Index selected by the optimizer |
| `rows` | Estimated rows examined |
| `Extra` | Additional execution information |

---

## 11. Advantages of Indexes

- Faster `SELECT` queries in many cases.
- Improves filtering using `WHERE`.
- Can improve join performance.
- Can help with sorting and grouping.
- Unique indexes help enforce uniqueness.

---

## 12. Disadvantages of Indexes

- Consume additional storage.
- Can slow down `INSERT` operations.
- Can slow down `UPDATE` operations on indexed columns.
- Can slow down `DELETE` operations because indexes must be maintained.
- Too many indexes can negatively impact performance.

---

## 13. When Should We Create Indexes?

Indexes are often useful on columns frequently used in:

- `WHERE` conditions.
- `JOIN` conditions.
- `ORDER BY`.
- `GROUP BY`.

However, indexing every column is not a good practice. Indexes should be designed based on actual query patterns and workload.

---

## 14. Index vs Primary Key vs Unique Key

| Feature | Index | Primary Key | Unique Key |
|---|---|---|---|
| Purpose | Improve lookup performance | Identify each row | Ensure uniqueness |
| Allows duplicates | Usually yes | No | No duplicate non-NULL values |
| Allows NULL | Depends on index/column | No | MySQL permits multiple NULL values |
| Automatically indexed | No, unless created | Yes | Yes |
| Number per table | Multiple | One | Multiple |

---

## 15. Quick Revision

- An index improves data retrieval speed.
- MySQL commonly uses B-tree-based indexes.
- Primary keys automatically have an index.
- Unique indexes enforce uniqueness.
- Composite indexes contain multiple columns.
- Composite indexes follow the leftmost-prefix rule.
- `CREATE INDEX` creates an index.
- `DROP INDEX` removes an index.
- `SHOW INDEX` displays table indexes.
- `EXPLAIN` helps analyze query execution plans.
- Indexes improve many read operations but add storage and write overhead.
