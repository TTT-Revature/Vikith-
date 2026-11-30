# ACID Properties in DBMS

## 1. Introduction to ACID

ACID is a set of four fundamental properties that ensure reliable and safe execution of database transactions.

ACID stands for:

- **A – Atomicity**
- **C – Consistency**
- **I – Isolation**
- **D – Durability**

These properties help databases maintain correctness, reliability, and integrity, even when failures or concurrent transactions occur.

---

## 2. Atomicity

**Atomicity** means a transaction is treated as a single unit of work. Either all operations within the transaction are completed successfully, or none of them are applied.

### Example: Bank Transfer

Suppose Rahul transfers ₹1,000 to Priya.

Two operations must happen:

1. Deduct ₹1,000 from Rahul's account.
2. Add ₹1,000 to Priya's account.

If the deduction succeeds but the credit fails, the transaction must be rolled back.

### Atomicity ensures:

- All operations succeed together.
- Partial transactions are not allowed.
- Failed transactions can be rolled back.

**Remember:** All or Nothing.

---

## 3. Consistency

**Consistency** ensures that a transaction takes the database from one valid state to another valid state while maintaining all defined constraints, rules, and integrity requirements.

### Example

Suppose a bank has a rule that account balances cannot be negative.

Rahul has ₹5,000 and attempts to withdraw ₹6,000.

If the database/business rules prohibit negative balances, the transaction must be rejected.

### Consistency ensures:

- Database constraints are maintained.
- Integrity rules are respected.
- Transactions do not leave the database in an invalid state.

**Remember:** Valid state to valid state.

---

## 4. Isolation

**Isolation** ensures that concurrent transactions do not interfere with each other in a way that produces incorrect results.

When multiple transactions execute simultaneously, the database manages their execution so that the outcome is consistent with the chosen isolation level.

### Example

Suppose an account contains ₹10,000.

Two transactions attempt to withdraw:

- Transaction A: ₹7,000
- Transaction B: ₹6,000

Without proper concurrency control, both transactions might read the same balance and incorrectly proceed.

Isolation helps prevent such concurrency problems.

### Isolation ensures:

- Concurrent transactions are controlled.
- Unwanted interference is prevented.
- Database operations produce reliable results.

**Remember:** Transactions behave safely when executing concurrently.

---

## 5. Durability

**Durability** ensures that once a transaction is successfully committed, its changes remain permanently stored, even if the system crashes or loses power.

### Example

Rahul transfers ₹1,000 to Priya.

The database confirms the transaction as successful.

If the server crashes immediately afterward, the committed changes must still be present when the database recovers.

### Durability ensures:

- Committed changes are preserved.
- Data survives system failures.
- Database recovery mechanisms protect committed transactions.

**Remember:** Committed data stays.

---

## 6. ACID Summary Table

| Property | Meaning | Key Idea |
|---|---|---|
| Atomicity | Entire transaction succeeds or fails | All or Nothing |
| Consistency | Rules and constraints are maintained | Valid State |
| Isolation | Concurrent transactions are controlled | Independent Execution |
| Durability | Committed changes persist | Permanent Data |

---

## 7. Real-World Example: Online Banking

Consider an online bank transfer of ₹1,000 from Rahul to Priya.

| ACID Property | Banking Application |
|---|---|
| Atomicity | Both debit and credit operations succeed together, or neither is applied. |
| Consistency | Account and transaction rules remain valid. |
| Isolation | Concurrent transactions do not cause incorrect account balances. |
| Durability | Once the transfer is committed, the changes survive system failures. |

---

## 8. Interview Definition

ACID is a set of database transaction properties that ensures reliable processing of transactions. Atomicity guarantees all-or-nothing execution, Consistency maintains integrity constraints, Isolation controls concurrent transactions, and Durability ensures committed changes persist despite failures.

---

## 9. Quick Revision

- **A – Atomicity:** All or Nothing.
- **C – Consistency:** Maintain valid data.
- **I – Isolation:** Safely control concurrent transactions.
- **D – Durability:** Committed changes persist.
