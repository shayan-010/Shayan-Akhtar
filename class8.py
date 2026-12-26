# a = int(input("enter the first number:"))
# b = int(input("enter the second number"))
# c = int(input("enter the third number"))
# if a == b and b == c :
#     print("all are equal")
# elif a == b or b == c or a == c :
#     print("any two are equal")
# else :
#     print("none are equal")


#gender 
# a = input("tell your gender (m or f) : ")
# if a == "m":
#     print("good morning sir ")
# else:
#     print("good morning mam")

# a = input("tell your gender (m or f) : ")
# if a == "m":
#       print("good morning sir ")
# elif a == "f":
#       print("good morning mam")
# else:
#       print("good morning lgbtq")

year = int(input("tell your year :"))
if year % 100 == 0 and year % 400 == 0:
    print("leap year")
elif year % 100 != 0 and year % 4 == 0:
    print("leap year")
else:
    print("not a leap year")





