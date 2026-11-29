#Write greet_student(name, course="Python")that returns a welcome message. 
# If no course is given, use Python.
#  Test: greet_student("Sara") → Welcome Sara to the Python class · 
# greet_student("Ali", "Django") → Welcome Ali to the Django class

def greet_student(name, course="Python"):
    print(f"Welcome {name} to {course}.")

    #Test case

greet_student("Sara")
greet_student("Ali", "Django")



    