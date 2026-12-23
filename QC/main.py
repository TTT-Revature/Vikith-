
import csv

class Student:
    def __init__(self, student_id, name, batch, python, sql, mongodb):
        self.student_id = student_id
        self.name = name
        self.batch = batch
        self.python = python
        self.sql = sql
        self.mongodb = mongodb
        self.total = self.totalmarks()
        self.percentage = (self.total / 300) * 100
        self.grade = self.grademarks()
    def display(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Batch:", self.batch)
        print("Python:", self.python)
        print("SQL:", self.sql)
        print("MongoDB:", self.mongodb)
        print("Total:", self.total)
        print("Percentage:", round(self.percentage, 2))
        print("Grade:", self.grade)
        print("------------------------")
    def totalmarks(self):
        return self.python + self.sql + self.mongodb
    def grademarks(self):
        if self.percentage >= 85:
            return "A"
        elif self.percentage >= 70:
            return "B"
        elif self.percentage >= 50:
            return "C"
        else:
            return "F"

students = []

with open("QC/marks.csv", "r") as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    for row in reader:
        try:
            python = int(row["python"].strip() or 0)
            sql = int(row["sql"].strip() or 0)
            mongodb = int(row["mongodb"].strip() or 0)
        except ValueError:
            continue
        student = Student(
            row["student_id"],
            row["name"],
            row["batch"],
            python,
            sql,
            mongodb
        )
        students.append(student)


# Display students
#for student in students:
    #student.display()



topper = students[0]

for student in students:

    if student.percentage > topper.percentage:
        topper = student

print("Highest Percentage Student:", topper.name)
print("Percentage:", round(topper.percentage, 2))
print("Grade:", topper.grade)




batches = set()
for student in students:
    batches.add(student.batch)

for batch in batches:
    topper = None
    for student in students:
        if student.batch == batch:
            if topper is None or student.percentage > topper.percentage:
                topper = student
    print("\nBatch:", batch)
    print("Topper:", topper.name)
    print("Percentage:", round(topper.percentage, 2))
    print("Grade:", topper.grade)


remediation = [
    student.name
    for student in students
    if any(mark < 40 for mark in [
        student.python,
        student.sql,
        student.mongodb
    ])
    or student.grade == "F"
]

print("\n   Students Needing Remediation:")

for name in remediation:
    print(name)






sortedStud = students.copy()
for i in range(len(sortedStud)):
    for j in range(i+1,len(sortedStud)):
        if sortedStud[i].percentage < sortedStud[j].percentage:
            sortedStud[i],sortedStud[j] = sortedStud[j],sortedStud[i]

for i in range(3):
    sortedStud[i].display()



with open("results.csv", "w", newline="") as file:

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
    
    for rank, student in enumerate(sortedStud, start=1):
        writer.writerow({
            "student_id": student.student_id,
            "name": student.name,
            "batch": student.batch,
            "total": student.total,
            "percentage": round(student.percentage, 2),
            "grade": student.grade,
            "rank": rank
        })


print("\nresults.csv generated successfully!")