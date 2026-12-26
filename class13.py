# n =int(input("enter the number:-"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# print(f"sum of factor is {sum}")


# n = int(input("enter the number"))
# sum=0
# for i in range(1,n//2+1):
#     if n%i==0:
#         sum = sum+i
# if sum==n:
#     print("perfect number")
# else:
#     print("not a perfect number")

#break,continue,else
# for i in range(1,6):
#     if i ==3:
#             break

#     print("how are you")

#     print("what is your name")


    

# for i in range(1,6):
#     if i ==3:
#             continue

#     print("how are you")

#     print("what is your name")


# for i in range(1,6):
          

#     print("how are you")

#     if i ==7:
#         break
# else:
#     print("break was not incountered")


#prime number question

#approach 1
# n = int(input("enter the number:-"))
# count=0

# for i in range(1,n+1):
#     if n%i==0:
#         count = count +1
# if count==2:
#     print("prime number")
# else:
#      print("not prime number")


# #approach 2
# n= int(input("enter the number:-"))
# for i in range(2,n//2+1):
#     if n%i==0:
#         print("your number is composite")
#         break
# else:
#     print("your number is prime")

# #hcf of two numbers
# n1 = int(input("enter the first number:-"))
# n2 = int(input("enter the second number:-"))

# if n1 >n2 :
#      for i in range(n2,0,-1):
#         if n1%i==0 and n2%i==0:
#             print(f"hcf is {i}")
#             break


# else:
#     for i in range(n1,0,-1):
#             if n1%i==0 and n2%i==0:
#                 print(f"hcf is {i}")
#                 break



#lcm of 2 numbers

a = int(input("enter the first number:-"))
b = int(input("enter the second number:-"))

if a > b:
    for i in range(1,a+1):
        if (a*i)%b==0:
            print(f"lcm is{a*i}")
            break
else:
    for i in range(1,b+1):
            if (b*i)%a==0:
                print(f"lcm is{b*i}")
                break







    



    



 