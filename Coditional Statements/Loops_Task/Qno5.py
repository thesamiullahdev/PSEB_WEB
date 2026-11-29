
#Q5. Grade report from a dictionary 
# students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}
#  Loop through it with .items() and print each name with a grade: A (80+), B (70–79), C (6069), F (below 60). Then print the class average. 
# Expected: Ali A, Sara A, Ahmed B, Hina F, Bilal C and Average: 75.0

students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}

total=0

for name,marks in students.items():
    if marks >=80:
        grade = "A"

    elif marks >=70:
        grade = "B"

    elif marks >=60:
        grade = "C"

    else:
        grade="F"

    print(name,":",marks,"(",grade,")")

    total +=marks

average = total / len(students)
print("class average",average)

        