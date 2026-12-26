#functions

# a = 121
# b = 123
# c = 151
# d = 134

# copy = a 
# rev = 0
# while a > 0:
#     rev = rev * 10 + a%10
#     a = a//10

# if copy == rev:
#     print("palindrome number")
# else:
#     print("not")

# the problem is we cannot use this code for multiple variables
# it can be only used for(a)



#solution to this problem is function and lets see the syntax

#inbuild functions.
#eg
# print()
# input()
# int()
# float()
#user defined function

# def hello():
#     print("hello how are you doing?")
# hello()




# def palindrome(a): #a is the parameter
#  copy = a 
#  rev = 0
#  while a > 0:
#      rev = rev * 10 + a%10
#      a = a//10

#  if copy == rev:
#     print("palindrome number")
#  else:
#     print("not palindrome number")
# palindrome(121)

# a = 121
# b = 235
# c = 731
# d = 565
# palindrome(a)
# palindrome(b)
# palindrome(c)
# palindrome(d)

#parameters and arguements

#you can have multiple arguement and parameters


# def brother(name):
#     print(f"hello your name is {name}")
# brother("zain")


# def addition(a,b,c):
#     print(f"your sum is {a+b+c}")
# addition(12,12,12)


#types of arguements/parameters

#1) positional arguements
# it decides the postion of parameters and arguemnets
#example 

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age  is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info()
#situation 1 -> you have to provide age before name 
#you have default arguements/keyword arguements

# info(age=21,name="zain", number=7992429987,email="abcd@gmail.com")
# info("zain", 21,email="dhhujee", number=62398013880)
# you cannot use any positional arguements after keyword arguements


# situation 2 -> you don't have the number of one student

#here we can use default parameters

# def info(name,age,email,number = None):
#     print(f"your name is {name}")
#     print(f"your age  is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info("zain", 21, "zain@gmail.com",79786806890)
#after default parameters you cannot use normal parameters

#stack memory

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     hello1() -> reccursion will happen here which means func calling func itself
#     print("hello4")

# hello1()


# def hello():
#     print("how are you")
#     return "what is your name"

# print(hello()) 1st way 

# a= hello() 2nd way
# print(a)
#return is just like a break for function , we can't return multiple functions

#print numbers from 1-1
#you cannot use for loop
#you cannot use while loop
#you cannot write print 1000 times

# def numbers(n):
#     if n == 501:
#         return None
#     print(n)
#     numbers(n+1)

# numbers(1)


# def numbers(n):
#     if n == 501:
#         return None
#     numbers(n+1)
#     print(n)

# numbers(1)



