#inputs 

age = int(input("what is your age :")) #keyword input is used to take input from the user and it always returns a string data type

print(f"how are you your age is {age}")

a = 12
b = 30

#arithematic operators -> arithmetic operators are used to perform mathematical operations on numbers

#(+ , - , * , / , // , % , **)

print(a+b) #addition

print(b-a) #subtraction

print(a*b) #multiplication

print(b/a) #division

print(b//a) #floor division --> always gives you the answer in integer

print(b%a) #modulo --> always gives you the remainder

print(a**2) #exponentiation --> always gives you the power of a number

print(13.2*5) #multiplication of float and int 66.0 --> final answer will be in float

print(30/6) #division of int and int 5.0
#basic division will always give you answer in float


print(20//5) #floor division of int and int 4 



# % --> the modulo operator is used to find the remainder of a division operation

print(26%5) #1

# ** --> the exponentiation operator is used to find the power of a number
print(12**2) #exponentiation of int and int 144


#take input of 3 numbers - principle , rate ,time

principle = int(input("Enter the principle amount: "))
rate = float(input("Enter the rate of interest: "))
time = int(input("Enter the time period in years: "))

#calculate simple interest using the formula -> simple interest = (principle * rate * time)/100
simple_interest = (principle * rate * time) / 100
print(f"The simple interest is: {simple_interest}")


#compound interest = principle * (1 + rate/100) ** time - principle
compound_interest = (principle * (1 + rate / 100) ** time) - principle
print(f"The compound interest is: {compound_interest}")




