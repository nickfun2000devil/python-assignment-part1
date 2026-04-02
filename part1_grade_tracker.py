# Task 1: Data Cleaning
raw_students = [
    {"name": " ayesha SHARMA ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma", "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ", "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA", "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ", "roll": "105", "marks_str": "75, 80, 70, 68, 85"}
]

cleaned_students = []

for student in raw_students:
    clean_name = student["name"].strip().title()
    clean_roll = int(student["roll"])

    marks_list = []
    for m in student["marks_str"].split(","):
        marks_list.append(int(m.strip()))

    cleaned_students.append({
        "name": clean_name,
        "roll": clean_roll,
        "marks": marks_list
    })

    name_parts = clean_name.split()
    valid = True
    for part in name_parts:
        if not part.isalpha():
            valid = False

    if valid:
        print(f"Valid name: {clean_name}")
    else:
        print(f"Invalid name: {clean_name}")

    print("================================")
    print(f"Student : {clean_name}")
    print(f"Roll No : {clean_roll}")
    print(f"Marks   : {marks_list}")
    print("================================\n")

for s in cleaned_students:
    if s["roll"] == 103:
        print(s["name"].upper())
        print(s["name"].lower())
        print()

# Task 2: Grades and Analysis
student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

for i in range(len(subjects)):
    score = marks[i]
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"{subjects[i]}: {score} - Grade {grade}")

print()

total = sum(marks)
avg = round(total / len(marks), 2)
highest = max(marks)
best_sub = subjects[marks.index(highest)]
lowest = min(marks)
worst_sub = subjects[marks.index(lowest)]

print(f"Total marks: {total}")
print(f"Average marks: {avg}")
print(f"Highest scoring subject: {best_sub} ({highest})")
print(f"Lowest scoring subject: {worst_sub} ({lowest})\n")

added = 0
while True:
    sub_name = input("Enter subject name (or type 'done'): ")
    if sub_name.lower() == 'done':
        break

    sub_marks = input(f"Enter marks for {sub_name}: ")

    if not sub_marks.isnumeric():
        print("Only numbers please.")
        continue

    mark_int = int(sub_marks)
    if mark_int < 0 or mark_int > 100:
        print("Marks should be between 0 and 100.")
        continue

    subjects.append(sub_name)
    marks.append(mark_int)
    added += 1

print(f"\nNew subjects added: {added}")
print(f"Updated average: {round(sum(marks) / len(marks), 2)}\n")

# Task 3: Class Report
class_data = [
    ("Ayesha Sharma", [88, 72, 95, 60, 78]),
    ("Rohit Verma", [55, 68, 49, 72, 61]),
    ("Priya Nair", [91, 85, 88, 94, 79]),
    ("Karan Mehta", [40, 55, 38, 62, 50]),
    ("Sneha Pillai", [75, 80, 70, 68, 85])
]

print("Name            | Average | Status")
print("---------------------------------")

passed = 0
failed = 0
total_avg = 0
topper_name = ""
topper_avg = 0

for student in class_data:
    name = student[0]
    smarks = student[1]
    savg = round(sum(smarks) / len(smarks), 2)
    total_avg += savg

    if savg >= 60:
        status = "Pass"
        passed += 1
    else:
        status = "Fail"
        failed += 1

    if savg > topper_avg:
        topper_avg = savg
        topper_name = name

    print(f"{name:15} | {savg:<7} | {status}")

print(f"\nPassed: {passed}")
print(f"Failed: {failed}")
print(f"Class Topper: {topper_name} ({topper_avg})")
print(f"Class Average: {round(total_avg / len(class_data), 2)}\n")

# Task 4: Essay Processing
essay = "   python is a versatile language. it supports object-oriented programming. python has a massive community. learning PYTHON is fun!   "

clean_essay = essay.strip()
print("1.", clean_essay)
print("2.", clean_essay.title())

py_count = clean_essay.lower().count("python")
print("3.", py_count)

replaced = clean_essay.replace("python", "Python 🐍")
print("4.", replaced)

sentences = clean_essay.split(". ")
print("5.", sentences)

print("6.")
num = 1
for s in sentences:
    s = s.strip()
    if not s.endswith(".") and not s.endswith("!"):
        s = s + "."
    print(f"{num}. {s}")
    num += 1