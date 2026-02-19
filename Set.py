
collection = {1,2,3,4, "hello", "world", "world", 4,2,3} #unordered
#duplicate elements are ignored in sets
print(collection)
print(type(collection))
print(len(collection)) #total number of items

#empty set
null =set()
print(type(null))

#Set Methods

# set.add(el) =>adds an element
null.add(1)
null.add(2)
null.add(3)
null.add(4)
print(null)

#set.remove(el)=> removes an element
null.remove(3)
print(null)

#set.clear()=> empties the set
null.clear()
print(len(null))

# set.pop()=> removes a random value
 
set1 = {"hello", "apnacollege", "world", "coding", "python"}

print(set1.pop())
print(set1.pop())

#set.union(set2) => combines both set values & returns new

set2 = {1,2,3}
set3 = {2,3,4}

print(set2.union(set3)) # {1,2,3,4}

#set.intersection(set2) => combines common values & returns new

print(set2.intersection(set3)) #{2,3}







