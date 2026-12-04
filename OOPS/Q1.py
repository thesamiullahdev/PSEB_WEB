# Mobile phone class Make a class Mobile with brand , model and price .
#  Add a method show() that prints the phone like Samsung A15: Rs. 45000 . 
# Make 3 objects and call show() on each.

class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def show(self):
        print(f"{self.brand} {self.model}: Rs. {self.price}")


phone1 = Mobile("Samsung", "A15", 45000)
phone2 = Mobile("Xiaomi", "Redmi Note 13", 55000)
phone3 = Mobile("Apple", "iPhone 16 Pro Max", 217000)

phone1.show()
phone2.show()
phone3.show()