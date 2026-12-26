year = int(input("enter the year"))

if year% 4 ==0:
    print("leap year")

elif year% 100 ==0:
    print(" not a leap year")
elif year% 400==0:
    print("leap year")
"""
# take the hours (0 to 23) from 
hours = int(input("enter the hours"))
if hours<0 or hours>23:
    print("invaild hours")
elif hours>=5 and hours<= 11:
    print(f" good morning")
elif hours>=12 and hours>=16:
    print(f"good afternoon")
elif hours>=17 and hours<=20:
    print(f"good evening")
else:
    print(f"good night")


A = int(input())
B = int(input())
C= int(input())
if A==B and A==C :
    print("all number are equal")
elif A>=B and A>=C:
    print("largest no A")
elif B>=A and B>=C:
    print("largest no B")
else:
    print("largest no C")
"""