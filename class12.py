# n = int(input("enter the number:-"))
# odd_sum=0
# even_sum=0
# for i in range(1,n+1):
#     if i%2==0:
#         even_sum= even_sum + i
#     else:
#         odd_sum= odd_sum + i
# print(f"""your even sum is {even_sum} and your odd sum is {odd_sum}""")


# n = int(input("enter the number:-"))
# for i in range(1,n+1):
#     if i%3==0 or i%3==0:
#         print(i)

# factors of a number
n = int(input("enter the number:-"))
for i in range(1,n+1):
    if n%i==0:
        print(i)

n = int(input("enter the number:-"))
count = 0
for i in range(1,n+1):
    if n%i==0:
        count = count + 1
if count == 2:
    print(prime)
else:
    print(not prime)


n = int(input("enter the number:-"))
sum_odd=0
for i in range(1, n+1):
    if i%2!=0:
        sum_odd= sum_odd + i
print(f'sum of odd number is{sum_odd}')






