
#Inheritance
# When one class (child/derived) derives the properties & methods of another class(parent/base)

class Car:
    color ="black"
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped.")

class ToyotaCar(Car):
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand


class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.this = type
     
car1 = Fortuner("diesel")
car1.start()

# car1 = ToyotaCar("fortuner")
# car2 = ToyotaCar("prius")

# print(car1.name)

# print(car1.start())    #inheritance ->inheritated the properties of Class Car
# print(car1.color)