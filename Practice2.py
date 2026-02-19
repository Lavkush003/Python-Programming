
# Write a program user's first name $ print its length.
# name= "lavkush"
# print(len(name))

#Write a program to find the occurrence of '$' in a string.

# str= "hello, $ I have money in $ can use take $ ."
# print(str.count("$"))


# Write a program to check if a number entered by the user is odd or even
# num = int(input('enter number: '))

# if(num % 2 == 0):
#     print("Even")
# else:
#     print("Odd")


# Write a program to find greatest of 3 numbers entered by the user.
a = int(input("enter first number: "))
b= int(input("enter second number: "))
c= int(input("enter third number: "))

if(a>=b and a>=c):
    print("first number is largest", a)
elif(b>=c):
    print("second number is largest", b)
else:
    print("third is largest", c)


# Write a program to check if a number is a multiple of 7 or not

x = int(input("enter number: "))
if(x % 7==0):
    print("multiple of 7")
else:
    print("not a multiple")