SUBJECTS = ("Physics", "Chemistry", "Biology")


def get_student():
    name = input("Enter name: ").title()
    marks = []
    for subject in SUBJECTS:
        m = int(input(f"Enter {subject} marks: "))
        marks.append(m)
    return name, tuple(marks)


def calculate_result(marks):
    total = sum(marks)
    percentage = round(total / 300 * 100, 2)
    return total, percentage


def get_grade(percentage):
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    if percentage >= 40:
        result = "Pass"
    else:
        result = "Fail"
    return grade, result


def print_report(name, marks, total, percentage, grade, result):
    print("\n--- Report Card ---")
    print("Name:", name)
    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i] + ":", marks[i])
    print("Total:", total, "/ 300")
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
    print("Result:", result)


# Main program
num = int(input("How many students? "))
students = []

for i in range(num):
    name, marks = get_student()
    students.append((name, marks))

topper = ""
topper_per = -1

for name, marks in students:
    total, percentage = calculate_result(marks)
    grade, result = get_grade(percentage)
    print_report(name, marks, total, percentage, grade, result)
    if percentage > topper_per:
        topper_per = percentage
        topper = name

print("\nClass Topper:", topper, "-", topper_per, "%")
