
name = "Lavkush"
age = 22
price = 25.99
print("My name is : ",name)
print("My age is : ",age)
print(price)

# types of variables
print(type(name))
print(type(age))
print(type(price))

old= False
a=None
print(type(old))
print(type(a))

# print sum
a=2
b=5
sum=a+b
print(sum)

# Operators in python

#arithmetic operators
a=5
b=2

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #return remainder
print( a ** b) # return a^b (a to the power b)

#relational operators
a=50
b=20

print(a==b) #return Flase
print(a!=b) #return True
print(a>b) #return True
print(a<b) # return Flase

#assignment operators
num=10
num += 10
print("num : ", num)

#logical operators

x=50
y=30
print(not False)
print(not(a>b))

val1 = True
val2 = True
val3= False
val4=False
print("and operator:", val1 and val2)
print("and operator: ", val1 and val3)
print("or operator", val3 or val4)
print("or operator : ", val1 or val3)

#type conversion
i=2
j=4.25
sum1=i+j # 2.0 + 4.25=>6.25
print(sum1)


#type casting
a1=int("2")
b1=5.25
print(a1+b1)

b1=str(b)
print(type(b1))