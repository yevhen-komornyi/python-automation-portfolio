import csv

try:
    with open("students.csv", newline="", encoding="utf-8") as f:
        students = list(csv.DictReader(f))
except FileNotFoundError:
    print("File students.csv not found")
    exit()

if not students:
    print("The file is empty")
    exit()

total_grade = 0
for student in students:
    total_grade += int(student["grade"])

average_grade = total_grade / len(students)
print(f"Average grade: {average_grade:.1f}")

with open("above_average.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "grade"])
    writer.writeheader()

    for student in students:
        if int(student["grade"]) > average_grade:
            print(f"{student['name']} is above average")
            writer.writerow(student)