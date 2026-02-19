
class Student:
    college_name = "ABC College" #common to all the classes=>class attributes
     
     # name ="anonymous" #class attr
    def __init__(self, name, marks):
        self.name = name  #obj attr => obj attr> class attr
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("karan", 97)
print(s1.name, s1.marks) #marks

s2 = Student("arjun", 88)
print(s2.name, s2.marks)

print(s2.college_name) #print(Student.college_name)


# Methods

class Student1:
    college_name = "Apna College"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def welcome(self):  #self argument always taken
        print("welcome student,", self.name)

   # method
    def get_age(self):
        return self.age
    
s1 = Student1("karan", 22)
s1.welcome()
print(s1.get_age())

    