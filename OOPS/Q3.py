# Student report
#  Make a class Student with a name and a list of B: 70+, C: 60+, else F) and report() . marks .
#  Add average() , grade() (A: 80+, grade() must use average() , and report() must use both.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 60:
            return 'C'
        else:
            return 'F'

    def report(self):
        avg = self.average()
        grade = self.grade()
        print(f"Student: {self.name}")
        print(f"Average Marks: {avg:.2f}")
        print(f"Grade: {grade}")
s1 = Student("Ali", [85, 78, 92])
s1.report()

s2 = Student("Sara", [65, 72, 58])
s2.report()

s3 = Student("John", [45, 55, 60])
s3.report()
