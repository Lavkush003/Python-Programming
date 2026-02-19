
class A:
    varA = "welcome to class A"

class B:
    varB = "welcome to class B"

class C(A, B):
    varC = "Welcome to class C"

c1 = C()

print(c1.varC)
print(c1.varB)
print(c1.varA)

class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("car started..")
    
    @staticmethod
    def stop():
        print("car stopped..")

class ToyotaCar(Car):
    def __init__(self, name, type):
      super().__init__(type)
      self.name = name
      super().start()  #super method

car1 = ToyotaCar("prius", "electric")
print(car1.type)


#Class method

class Person:
    name = "anonymous"

    def changeName(self, name):
        self.name = name

p1 = Person()
p1.changeName("rahul kumar")
print(p1.name)
print(Person.name)

#print percentage

class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem =chem
        self.math= math
        self.percentage = str((self.phy+ self.chem+ self.math)/3) + "%"


    def calcPercentage(self):
        self.percentage = str((self.phy + self.chem + self.math)/3)+ "%"


stu1 = Student(98, 97, 99)
print(stu1.percentage)

# change marks of phy

stu1.phy = 86
print(stu1.phy)
stu1.calcPercentage()
print(stu1.percentage)  #percentage is changed 

class Student1:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
# chnages take place automatically when any of the parameters are change
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3)+ "%"
    
stu1 = Student1(98, 97, 99)
print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage)