
# count = 1
# while count <=5 :
#     print("hello python")
#     count+=1

# print numbers from 1 to 5

# i=1
# while i<=5:
#     print(i)
#     i+=1

# Print multiplication tabler of number n

# n = int(input("enter number: "))
# i = 1
# while i<=10:
#     print(n*i)
#     i+=1

#Print Numbers of given list
# nums = [1,4,9, 16, 25, 36, 49, 64, 81, 100]
# idx = 0
# while idx < len(nums):
#     print(nums[idx]) # nums[0], nums[1], nums[2]..
#     idx += 1

# heroes = ["ironman", "thor", "superman", "batman"]
# idx1 = 0
# while idx1 < len(heroes):
#         print(heroes[idx1])
#         idx1+=1

# Search for a number x in this tuple using loop.
# (1,4,9, 16, 25, 36, 49, 64, 81, 100)

# nums1 = (1,4, 9, 16, 25, 36, 49, 64, 81, 100, 36)

# x =36
# i=0
# while i < len(nums1):
#     if(nums1[i]==x):
#         print("Found at idx", i)
#     else:
#         print("finding..")
#     i += 1


# for loops

#for loop on list
veggies = ["potato", "brinjal", "ladyfinger", "cucumber"]

for val in veggies:
    print(val)

# for loop on tuple
# tup = (1,2,3,4,2,8,9)

# for num in tup:
#     print(num)

str = "apnacollege"

for char in str:
    if(char == 'o'):
        print("o is found")
        break
    print(char)
else:
    print("END")


# Que

number = [1, 4, 9, 6, 25, 36, 49, 64, 81, 100, 49]


for el in number:
    print(el)

#Que
number1 = (1,4,9, 16, 25, 36, 49, 64, 81, 100, 49)
x = 49

idx = 0
for el in number1:
    if(el == x):
        print("number found at idx", idx)
    idx += 1