
# age = 21

# if(age>=18):
#     print("can apply for license")
#     print("can drive")


# light= "green"
# if(light=="red"):
#     print("stop")
# elif(light == "green"):
#     print("go")

# elif(light == "yellow"):
#     print("look")

# else:
#     print("light is broken")


# age =14

# if(age>=18):
#     print("can vote") #indentation

# else:
#     print("Cannot vote")


marks = int(input("enter student marks: "))

if(marks>=90):
    grade="A"
elif(marks>=80 and marks<90):
    grade="B"
elif(marks>=70 and marks < 80):
    grade = "C"
else:
    grade="D"

print("grade of the student ->", grade)

#nesting
age=85

if(age>=18):
    if(age>=80):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")
