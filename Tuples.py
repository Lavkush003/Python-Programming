
# tuple =(2,1,3,1)
# print(tuple)
# print(tuple[0])
# print(tuple[1])
# print(tuple[1:3])

# tup = (1,2,3,4,2,2)
# print(tup.count(2))

#Write a program to ask the user to enter names of their 3 favourite
#movies and store them in a list

# movies = []
# mov1 = input("enter 1st movies: ")
# mov2 = input("enter 2nd movie: ")
# mov3 = input("enter 3rd movies")

# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)

# movies.append(input("enter 1st movie: "))
# movies.append(input("enter 2nd movie: "))
# movies.append(input("enter 3rd movie: "))

# print(movies)

#Write a program to check if a list contains a palindrome of elements
#(Hint: use copy() method)-->[1,2,3,2,1]    [1, "abc", "abc", 1]

list1 = ["m", "a", "a", "m", "p"]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
    print("NOT palindrome")

# Write a program to count the number of students with the "A" grade in the 
#following tuple--> ["C", "D", "A", "A", "B", "B", "A"]
#store the above values in a list & sort them from "A" to "D"

grade = ["C", "D", "A", "A", "B", "A"] 
grade.sort()
print(grade) 




