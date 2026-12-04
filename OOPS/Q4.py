# Count the objects
#  Make a class Student that counts how many students have been created. 
# Every time a new object is made, the count goes up by 1. 
# Make 3 students and print the count.

class Student:
    count = 0  # Class variable to keep track of the number of students

    def __init__(self, name):
        self.name = name
        Student.count += 1  # Increment the count when a new student is created

    @classmethod
    def get_count(cls):
        return cls.count  # Class method to get the current count of students

# Create 3 students
s1 = Student("Ali")
s2 = Student("Sara")
s3 = Student("John")

# Print the count
print(f"Number of students created: {Student.get_count()}")