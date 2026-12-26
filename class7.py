#control flow statements -> control flow statements are used to control the flow of execution of a --
# --program based on certain conditions

# if else statements -> if else statements are used to execute a block of code if a condition --
# --is true and another block of code if the condition is false
#loops
#functions


#if else 

# age = int(input("tell your age;"))
# if age>=18:
#     print("yes you can vote")
# else:
#     print("no you cannot vote")


#take two input and find the greater number

# a = int(input("enter the first number "))
# b = int(input("enter the second number "))

# if a>b:
#      print("{a} is greater than {b}")
# else :
#      print("{b} is greater than {a} ")

# if a>b:
#      print(f"{a} is greater than {b}")
# elif b>a :
#      print(f"{b} is greater than {a}")
# else:
#      print("both numbers are equal")

#10 -> kurkure
#20 -> choco bar 
#100 -> momos
#500 -> party

money = int(input("tell the note value :-"))

if money == 10:
    print("i will have kurkure")
elif money == 20:
    print("i will have choco bar")
elif money == 100:
    print("i will have momos")
elif money == 500:
    print("i will have party")
else:
    print("invalid note value")