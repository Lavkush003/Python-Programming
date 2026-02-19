
#dictionary
# info = {
#     "key" : "value",
#     "name" : "apnacollege",
#     "learning" : "coding",
#     "age" :22,
#     "is_adult" : True,
#     "marks" : 94.4
# }
# print(info)

#null dictionary

null_dict = {}
null_dict["name"] = "apnacollege"
print(null_dict)

#nested dictionary
student = {
    "name" : "rahul kumar",
    "subjects" : {
        "phy" : 97,
        "chem" : 98,
        "math" : 95
    }
}
print(student)
print(student["subjects"])
print(student["subjects"]["chem"]) #chem marks

#Dictionary Methods

#myDict.keys()=> returns all keys
print(student.keys())

#length of dictionary
print(len(student))

#myDict.values=>returns all values
print(student.values())
print(list(student.values()))

#myDict.values=> returns all(key, val) pairs as tuples
print(list(student.items()))

#myDict.get("key")-->returns the key according to values

print(student.get("name")) #return name --rahul kumar

# print(student["name2"]) #error
print(student.get("name2")) #no error-> None

#update method-->myDict.update(newDict)--> inserts the specified items to the dictionary
student.update({"city" :"Delhi"})
print(student)

new_dict= {"name" : "arjun singh", "age" :16} #name updated
student.update(new_dict)
print(student)