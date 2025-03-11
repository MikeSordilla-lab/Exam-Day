
# class Creation
class Mike:
    age = 20 # Data member or Variable
    DOB = "August 31, 2004"
    def greet(self): # member function
        print(f"Hello Guys I'm {self.age} years old")
        print(f"I was born on {self.DOB}")

Std = Mike() # Instance of a class or Object
Std.greet() # Calling member Function

# Another class Example
class Car:
    car_model = None
    car_id = None
    car_price = None


    def car_start(self):
        print("Car has started")

    def show_car_info(self):
        print("Car Id: ", self.car_id)
        print("Car Model: ", self.car_model)
        print("Car Price: ", self.car_price)

enova = Car()
enova.car_id = 1
enova.car_model = "Enova 150"
enova.car_price = 1000000
enova.show_car_info()

# Self


# Parametrized Constructor
class fruit:

    def __init__(self,name, color, price):
        self.name = name
        self.color = color
        self.price = price
        print("New Fruits Created")

    def show_info(self):
        print(f"fruits name {self.name}")
        print(f"color name {self.color}")
        print(f"price name {self.price}")

    def call_show(self):
        self.show_info()

fruit1 = fruit("Star Apple", "Green", 20)
fruit1.call_show()

# Not parametrized Constructor

class Human:

    def __init__(self):
        print("Waaaaa")

    def greet(self):
        print("Hello Guys")
    def __del__(self):
        pass
person1 = Human()
person1.greet()
