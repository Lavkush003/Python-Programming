
#practice Que
# Create student class that takes name and marks of 3 students
# as arguments in constructor .Then create a method to print the average.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

        #static method =>methods that don't use the self parameter (work at vclass level)

    @staticmethod
    def hello():
            print("hello python")

    def get_avg(self):
        sum =0
        for val in self.marks:
            sum+=val
        print("hi", self.name, "your avg score is:", sum/3)

s1 = Student("tony stark", [99, 98, 97])
s1.get_avg()
s1.hello()

