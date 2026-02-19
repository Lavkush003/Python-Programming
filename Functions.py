
# a = 5
# b = 10
# sum = a+b
# print(sum)

# # more lines of code
# a = 2
# b = 7
# sum = a+b
# print(sum)

# # more lines o fcode
# a = 11
# b = 22
# sum = a+b
# print(sum)

#Functions

def calc_sum(a, b):  #Function definition
    sum = a + b
    print(sum)
    return sum
calc_sum(5, 10)   #Function call
calc_sum(2,10)
calc_sum(12,17)

#Function e.g

def calc_sum1(x, y):   #function definition
    return x+y
sum1 = calc_sum1(128, 3321)  #function call
print(sum1)


def print_hello():
    print("hello python")

print_hello()
print_hello()


# average of 3 numbers

def calc_avg(a, b, c):
    sum = a+b+c
    avg = sum/3
    print(avg)
    return avg

calc_avg(1,2,3)


#Default parameters

def cal_prod(i,j=2):  #( i=2,j)=>wrong give default to last argument
    print( i*j)
    return i*j
cal_prod(1)

