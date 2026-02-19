
#range()

# print(range(5))

# seq = range(5)

# print(seq[0])
# print(seq[1])
# print(seq[2])
# print(seq[3])

# for i in seq:
#     print(i)


# for j in range(2,10): #range(start,stop)
#     print(j)

for k in range(2, 10, 2): #range(start, stop, step)
    print(k)

# Print a table

n = int(input("enter number: "))

for i in range(1, 11):
    print(n*i)


# pass statement

for x in range(5):
    pass
print("some useful work")