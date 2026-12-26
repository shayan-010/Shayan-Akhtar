#print all the strong number in a range (1 - a)

a = int(input("tell your range:-"))
for j in range(1,a+1):
  n=j
  copy=n
  sum = 0

  while n > 0:
   z = n%10
   fact =1
   for i in range(1,z+1):
    fact = fact * i

   sum = sum + fact
   n = n // 10
  if sum == copy:
   print(copy)

