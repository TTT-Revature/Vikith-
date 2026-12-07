# 63. MongoDB Aggregation Stages: `$match`, `$project` and `$group`

## 1. `$match`

- Filters documents based on specified conditions.
- Works like the SQL `WHERE` clause.
- Place `$match` early in the pipeline to reduce the number of documents processed.

**Syntax:**
```javascript
{ $match: { field: value } }
```

**Example:**
```javascript
db.orders.aggregate([
    { $match: { status: "Delivered" } }
])
```

**Multiple conditions:**
```javascript
db.orders.aggregate([
    {
        $match: {
            status: "Delivered",
            amount: { $gt: 1000 }
        }
    }
])
```

## 2. `$project`

- Selects which fields to include or exclude.
- Can rename fields and create calculated fields.
- Works like selecting columns in SQL.

**Syntax:**
```javascript
{ $project: { field1: 1, field2: 1 } }
```

**Example – Include fields:**
```javascript
db.orders.aggregate([
    {
        $project: {
            customerName: 1,
            amount: 1
        }
    }
])
```

**Exclude fields:**
```javascript
db.orders.aggregate([
    {
        $project: {
            customerName: 1,
            amount: 1,
            _id: 0
        }
    }
])
```

**Create a calculated field:**
```javascript
db.orders.aggregate([
    {
        $project: {
            customerName: 1,
            amount: 1,
            tax: { $multiply: ["$amount", 0.18] }
        }
    }
])
```

## 3. `$group`

- Groups documents based on a specified field or expression.
- Performs calculations using accumulator operators.
- Similar to SQL `GROUP BY`.

**Syntax:**
```javascript
{
    $group: {
        _id: "$field",
        result: { $sum: "$amount" }
    }
}
```

**Example – Total sales by status:**
```javascript
db.orders.aggregate([
    {
        $group: {
            _id: "$status",
            totalSales: { $sum: "$amount" }
        }
    }
])
```

**Example – Count orders by status:**
```javascript
db.orders.aggregate([
    {
        $group: {
            _id: "$status",
            totalOrders: { $sum: 1 }
        }
    }
])
```

**Example – Average order amount:**
```javascript
db.orders.aggregate([
    {
        $group: {
            _id: null,
            averageAmount: { $avg: "$amount" }
        }
    }
])
```

## 4. Important Accumulators

| Operator | Purpose |
|---|---|
| `$sum` | Calculates total |
| `$avg` | Calculates average |
| `$min` | Finds minimum |
| `$max` | Finds maximum |
| `$first` | Returns first value |
| `$last` | Returns last value |
| `$push` | Collects values into an array |
| `$addToSet` | Collects unique values into an array |

## 5. Combining All Three Stages

**Requirement:** Find total sales for each customer whose orders are delivered.

```javascript
db.orders.aggregate([
    {
        $match: {
            status: "Delivered"
        }
    },
    {
        $group: {
            _id: "$customerName",
            totalSales: { $sum: "$amount" }
        }
    },
    {
        $project: {
            _id: 0,
            customerName: "$_id",
            totalSales: 1
        }
    }
])
```

**Execution order:**
1. `$match` – Filters delivered orders.
2. `$group` – Calculates total sales for each customer.
3. `$project` – Formats the output fields.

## 6. Quick Comparison

| Stage | Purpose | SQL Equivalent |
|---|---|---|
| `$match` | Filter documents | `WHERE` |
| `$project` | Select or calculate fields | `SELECT` |
| `$group` | Group and aggregate data | `GROUP BY` |

**Remember:** Aggregation stages execute in sequence. The output of one stage becomes the input of the next stage.
