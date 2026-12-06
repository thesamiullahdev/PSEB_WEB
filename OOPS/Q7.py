#Employee and Manager 
# Make a class Employee with name , basic_salary , Manager inherit from Employee , add a salary() and show() . 
#Make bonus , and override salary() so it adds the bonus.
#  Do not write show() again in Manager.

class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def salary(self):
        return self.basic_salary

    def show(self):
        print(self.name, ": Rs.", self.salary())


class Manager(Employee):
    def __init__(self, name, basic_salary, bonus):
        super().__init__(name, basic_salary)
        self.bonus = bonus

    def salary(self):
        return self.basic_salary + self.bonus


e1 = Employee("Ali", 50000)
e1.show()

m1 = Manager("Sara", 80000, 20000)
m1.show()