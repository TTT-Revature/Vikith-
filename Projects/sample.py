
import csv
import os

# Get CSV file path
base_path = os.path.dirname(__file__)
input_file = os.path.join(base_path, "marks.csv")
output_file = os.path.join(base_path, "results.csv")

subjects = ["python", "sql", "mongodb"]

valid_students = []
warnings = []
invalid_rows = []

# Grade function
def calculate_grade(percentage):
    if percentage >= 85:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"


# 1. Read CSV file
with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = {}

        try:
            for subject in subjects:
                value = row[subject].strip()

                if value == "":
                    warnings.append(
                        f"Warning: {row['name']} has blank {subject}. Treated as 0."
                    )
                    marks[subject] = 0
                else:
                    marks[subject] = int(value)

        except ValueError:
            invalid_rows.append(
                f"Invalid row: {row['student_id']} - Non-numeric marks"
            )
            continue

        # Calculate total and percentage
        total = sum(marks.values())
        percentage = (total / 300) * 100

        grade = calculate_grade(percentage)

        student = {
            "student_id": row["student_id"],
            "name": row["name"],
            "batch": row["batch"],
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade
        }

        valid_students.append(student)


# 2. Sort students by percentage
valid_students.sort(
    key=lambda student: student["percentage"],
    reverse=True
)

# Assign ranks
for rank, student in enumerate(valid_students, start=1):
    student["rank"] = rank


# 3. Print top 3 students
print("\nTOP 3 STUDENTS")

for student in valid_students[:3]:
    print(
        student["name"],
        student["percentage"],
        student["grade"]
    )


# 4. Find topper of each batch
print("\nBATCH TOPPERS")

batches = set(student["batch"] for student in valid_students)

for batch in sorted(batches):
    topper = max(
        [s for s in valid_students if s["batch"] == batch],
        key=lambda s: s["percentage"]
    )

    print(batch, topper["name"], topper["percentage"])


# 5. List comprehension for remediation
remediation = [
    student for student in valid_students
    if student["grade"] == "F"
    or any(mark < 40 for mark in student["marks"].values())
]

print("\nSTUDENTS NEEDING REMEDIATION")

for student in remediation:
    print(student["name"], student["grade"])


# 6. Dictionary comprehension for subject averages
subject_averages = {
    subject: sum(s["marks"][subject] for s in valid_students)
    / len(valid_students)
    for subject in subjects
}

print("\nSUBJECT-WISE CLASS AVERAGE")

for subject, average in subject_averages.items():
    print(subject, round(average, 2))


# 7. Write results into results.csv
with open(output_file, "w", newline="") as file:

    fieldnames = [
        "student_id",
        "name",
        "batch",
        "total",
        "percentage",
        "grade",
        "rank"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    for student in valid_students:
        writer.writerow({
            "student_id": student["student_id"],
            "name": student["name"],
            "batch": student["batch"],
            "total": student["total"],
            "percentage": round(student["percentage"], 2),
            "grade": student["grade"],
            "rank": student["rank"]
        })


# 8. Print warnings and invalid records
print("\nWARNINGS")

for warning in warnings:
    print(warning)

print("\nINVALID RECORDS")

for record in invalid_rows:
    print(record)

print("\nResults successfully written to results.csv")
