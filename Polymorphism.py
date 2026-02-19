#Polymorphism=>oerator overloading


#operator overloading
# print(1+2)  #3
# print("apna"+ "college") #concatenate
# print([1,2,3]+ [4, 5, 6]) # merge

#Complex Numbers

class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img,"j")

    #Add Complex Numbers

    def __add__(self, num2):  # def __add__(self, num2):=> Daunder function 
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
    #subtration =>Using Daunder function

    def __sub__(self, num3):
        newReal = self.real - num3.real
        newImg = self.img - num3.img
        return Complex(newReal, newImg)

num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(4, 6)
num2.showNumber()

#How to add 2 complex numbers=> using Dunder function => __(double underscore)==> a.__add__(b)

# num3 = num1+num2 =>this is possible when daunder function is used

print("After adding two complex numbers: ")
num3 =num1+num2
num3.showNumber()

print("After subtraction of two complex numbers: ")
num4 = num1-num2
num4.showNumber()
