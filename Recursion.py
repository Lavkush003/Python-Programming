
#recursive function

def show(n):
    if(n == 0):
        return
    print(n)
    show(n-1)

show(5)

# factorial

def fact(m):
    if( m== 1 or m==0):
        return 1
    return fact(m-1) * m

print(fact(5))

# Write a recursive function to calculate the sum of first n natural numbers.

def calc_sum(x):
    if(x==0):
        return 0
    
    return calc_sum(x-1) +x

sum =calc_sum(5)
print(sum)

#Write a recursive function to print all elements in a list.
# Hint: use list & index as paarameters.

def print_list(list, idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)

fruits = ["mango", "litchi", "apple", "banana"]
print_list(fruits)