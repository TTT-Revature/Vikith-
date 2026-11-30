# Normalization in DBMS

## 1. Introduction to Normalization

Normalization is the process of organizing data in a relational database to reduce data redundancy and prevent insertion, update, and deletion anomalies.

It involves dividing large tables into smaller, logically related tables while maintaining relationships between them.

### Objectives of Normalization

- Reduce data redundancy.
- Prevent data anomalies.
- Improve data consistency.
- Organize data efficiently.
- Maintain data integrity.

---

## 2. Database Anomalies

Database anomalies occur when poorly structured tables create problems during data insertion, modification, or deletion.

### 2.1 Insertion Anomaly

An insertion anomaly occurs when we cannot insert certain information without inserting unrelated information.

**Example:** We cannot store a new course and its instructor unless a student enrolls in that course.

### 2.2 Update Anomaly

An update anomaly occurs when the same information is stored in multiple rows and must be updated in several places.

**Example:** If an instructor's name changes, we must update every row containing that instructor's information. Missing one row may create inconsistency.

### 2.3 Deletion Anomaly

A deletion anomaly occurs when deleting one record unintentionally removes other important information.

**Example:** Deleting the only student enrolled in a course may also result in losing information about that course.

---

## 3. First Normal Form (1NF)

A table is in First Normal Form (1NF) if:

- Every column contains atomic (single) values.
- There are no repeating groups.
- Each row can be uniquely identified.

### Example: Before 1NF

| Student_ID | Student_Name | Subjects |
|---|---|---|
| 101 | Rahul | Java, Python |
| 102 | Priya | SQL, Java |

The `Subjects` column contains multiple values in a single cell.

### Example: After 1NF

| Student_ID | Student_Name | Subject |
|---|---|---|
| 101 | Rahul | Java |
| 101 | Rahul | Python |
| 102 | Priya | SQL |
| 102 | Priya | Java |

Now every cell contains a single value.

**Rule:** One cell = One value.

---

## 4. Second Normal Form (2NF)

A table is in Second Normal Form (2NF) if:

- It is already in 1NF.
- Every non-key attribute depends on the entire candidate key.
- It has no partial dependency.

### What is Partial Dependency?

Partial dependency occurs when a non-key attribute depends on only part of a composite key rather than the entire composite key.

### Example: Before 2NF

| Student_ID | Course_ID | Student_Name | Course_Name |
|---|---|---|---|
| 101 | C1 | Rahul | Java |
| 101 | C2 | Rahul | Python |
| 102 | C1 | Priya | Java |

The composite key is:

`(Student_ID, Course_ID)`

However:

- `Student_Name` depends only on `Student_ID`.
- `Course_Name` depends only on `Course_ID`.

These are partial dependencies.

### Decomposition into 2NF

#### Students Table

| Student_ID | Student_Name |
|---|---|
| 101 | Rahul |
| 102 | Priya |

#### Courses Table

| Course_ID | Course_Name |
|---|---|
| C1 | Java |
| C2 | Python |

#### Enrollments Table

| Student_ID | Course_ID |
|---|---|
| 101 | C1 |
| 101 | C2 |
| 102 | C1 |

Now student and course information are separated from the enrollment relationship.

**Rule:** Depend on the whole key.

---

## 5. Third Normal Form (3NF)

A table is in Third Normal Form (3NF) if:

- It is already in 2NF.
- It has no transitive dependency of non-key attributes on a key.

### What is Transitive Dependency?

Transitive dependency occurs when a non-key attribute depends on another non-key attribute rather than directly on the key.

### Example: Before 3NF

| Student_ID | Student_Name | Dept_ID | Dept_Name |
|---|---|---|---|
| 101 | Rahul | D1 | Computer Science |
| 102 | Priya | D1 | Computer Science |
| 103 | Arjun | D2 | Mathematics |

Dependencies:

- `Student_ID` → `Dept_ID`
- `Dept_ID` → `Dept_Name`

Therefore:

`Student_ID → Dept_ID → Dept_Name`

`Dept_Name` has a transitive dependency.

### Decomposition into 3NF

#### Students Table

| Student_ID | Student_Name | Dept_ID |
|---|---|---|
| 101 | Rahul | D1 |
| 102 | Priya | D1 |
| 103 | Arjun | D2 |

#### Departments Table

| Dept_ID | Dept_Name |
|---|---|
| D1 | Computer Science |
| D2 | Mathematics |

Now department information is stored separately.

**Rule:** Depend on the key, not on another non-key attribute.

---

## 6. Boyce-Codd Normal Form (BCNF)

Boyce-Codd Normal Form (BCNF) is a stricter version of 3NF.

A table is in BCNF if, for every non-trivial functional dependency:

`X → Y`

X must be a superkey.

### BCNF Requirements

- The table must satisfy the rules of BCNF.
- Every determinant of a non-trivial functional dependency must be a superkey.

BCNF addresses certain redundancy and dependency problems that may remain in tables satisfying 3NF.

**Rule:** Every determinant must be a superkey.

---

## 7. Normalization Summary

| Normal Form | Requirement | Problem Addressed |
|---|---|---|
| 1NF | Atomic values, no repeating groups | Non-atomic values |
| 2NF | 1NF + no partial dependency | Partial dependency |
| 3NF | 2NF + no transitive dependency of non-key attributes | Transitive dependency |
| BCNF | Every determinant of a non-trivial FD is a superkey | Certain remaining dependency anomalies |

---

## 8. Easy Way to Remember

- **1NF:** One value per cell.
- **2NF:** Depend on the whole key.
- **3NF:** Depend on the key, not another non-key attribute.
- **BCNF:** Every determinant must be a superkey.

---

## 9. Interview Definition

Normalization is the process of organizing relational database tables to minimize redundancy and prevent insertion, update, and deletion anomalies by decomposing tables into well-structured relations based on functional dependencies and normal forms such as 1NF, 2NF, 3NF, and BCNF.
