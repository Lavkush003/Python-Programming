
# Write a program to print the length of a list. (list is the parameter)
cities =["delhi", "gurgaon","noida", "pune", "mumbai", "chennai"]
heroes = ["thor", "ironman", "captain amereica", "shaktiman"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

#Write a program to print the length of a list in a single line.(list is the parameter)
def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(heroes)

    
# Write a function to find the factorial of n.(n is the parameter)
n = 5
fact = 1
for i in range(1, n+1):
    fact *= i
    print(fact)

    #function

    def cal_fact(n):
        fact = 1
        for i in range(1, n+1):
            fact *= i
        print(fact)
    
    cal_fact(6)

    #Write a function to convert USD to INR

    def converter(usd_val):
        inr_val = usd_val * 86
        print(usd_val, "USD =", inr_val, "INR")

    converter(177)