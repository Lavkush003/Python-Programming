
# str.endswith(" ")-->returns true if string ends with substr

str = "I am studing python from ApnaCollege"
print(str.endswith("ege"))
print(str.endswith("app"))

#str.capitalize()-->capitalize 1st char
str1= "hello python"
# print(str1.capitalize())
str1 = str1.capitalize()
print(str1)

# replacefunction--> str.replace(old, new)=> replaces all occurrences of old with new

str2= "hii, I am studing Java from apnacollege"
print(str2)
print(str2.replace("Java", "python"))

# findFunctions--> str.find(word)=> returns 1st index of 1st occurrer
print(str2.find("J"))
print(str2.find("from"))
print(str2.find('Q'))  #not exist-->returns -1

# countFunction --> str.count("am")--> counts the occurrence of substr
print(str2.count("o"))
print(str2.count("from"))
