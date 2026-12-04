# Temperature with a setter 
# Make a class Temperature with a private set_celsius() and __celsius .
#  Add get_celsius() , to_fahrenheit() . 
# The setter must refuse any value below -273.15 (absolute zero)
#  and keep the old value.


class Temperature:
    def __init__(self):
        self.__celsius = 0

    def set_celsius(self, celsius):
        if celsius < -273.15:
            print("Temperature cannot be below absolute zero.")
        else:
            self.__celsius = celsius

    def get_celsius(self):
        return self.__celsius

    def to_fahrenheit(self):
        return (self.__celsius * 9/5) + 32

# Example usage
temp = Temperature()
temp.set_celsius(25)
print(f"Temperature in Celsius: {temp.get_celsius()}")
print(f"Temperature in Fahrenheit: {temp.to_fahrenheit()}")

temp = Temperature()
temp.set_celsius(-273)
print(f"Temperature in Celsius: {temp.get_celsius()}")
print(f"Temperature in Fahrenheit: {temp.to_fahrenheit()}")

temp.set_celsius(-300)  # This should refuse the value
print(f"Temperature in Celsius: {temp.get_celsius()}")