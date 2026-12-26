#assignment operators 

#shorthand assignment --> operators are used to assign values to variables in a more concise way.

#(+= , -= , *= , /= , //= , %= , **=)

a = 10 
a += 10
a += 10
a += 10 
a += 10
print(a) # 50

#comparison operators --> comparison operators are used to compare two values and return a boolean value (true or false)

#(== , != , > , < , >= , <=)

#comparision operators results will always be in boolean data type (true or false)

print(12 == 12) # True

print(45!= 34) #true

print(5>5) #false

print(5<=6) #true

print(23!=23) #false

a = 10 
b = 20
c = 30 
d = 5
print(c>b , c>a, c>d) 


#logical operators --> logical operators are used to combine multiple conditions and return a boolean value (true or false)

#(and , or , not)

#and operator 
# -> all the comparision must be true , then only the result will be true otherwise false

print(c>b and c>a and c>d) #true

#or operator
# -> out of all the comparision if any one is true then the result will be true otherwise false

print(12 != 12 or 34 > 56 or 78 != 78 or 34< 78)

#not operators
# -> this operator converts true to false and false to true

print(12 ==12) #true
print(not 12 ==12) #false

print((not 12 != 45  or 12 == 34 or not bool(0)) or (23 == 23 and 45 != 34 and 34 >89)) #true
