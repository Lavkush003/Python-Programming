
# #Lists

# marks = [94.4, 87.5, 95.2, 66.4, 45.1]
# print(marks)
# print(type(marks))
# print(len(marks))
# print(marks[0])
# # print(marks[1])

# student = ["karan", 95.5, 17, "Delhi"]
# print(student)
# student[0]= "arjun"
# print(student)

# #List slicing
# marks = [85, 94, 76, 63, 48]
# print(marks[1:4])
# print(marks[-3:-1])

#List Methods

list = [2,1,3]

#append
list.append(4)
print(list)

#sort()
print(list.sort()) #sort in ascending order
print(list)

#descending order sort
print(list.sort(reverse=True))
print(list)

list1 = ['a', 'd','e', 'f', 'c', 'b']
print(list1.sort())
print(list1)

#reverse()
list1.reverse()
print(list1)

#insert()
list3= [2,1,3]
list3.insert(1,5)
print(list3)
list3.pop(2)
