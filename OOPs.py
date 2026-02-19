
# Class & objects

# class Student:
#     name ="karan"

# s1 = Student()
# print(s1.name)


# class Car:
#     color = "blue"
#     brand = "mercedes"

# car1 = Car()
# print(car1.color)
# print(car1.brand)


# __init__Function=>Constructor
class Student1:

    #default constructor
    def __init__(self):
        pass

    #parameterized constructors
    def __init__(self, fullname, marks):

        self.name =fullname
        self.marks = marks
        print("adding new student in Database..")

s1 = Student1("karan", 88)
print(s1.name, s1.marks) #

s2 = Student1("arjun", 92)
print(s2.name, s2.marks)