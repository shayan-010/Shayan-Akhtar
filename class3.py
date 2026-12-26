#type casting and type conversion

age = "24"
print(type(age))

#1) int()
#2) float()
#3) str()
#4) bool()

a = 12
a = 45
print(a)

a = "12"
a = int(a)
print(a)


age = "12"
print(type(age))
age = int(age)
print(type(age))



name = "12.45"
print(type(name))
age = float(name)
print(type(name))


a = 12.45
b = 0
c = 0.0
d ="hello"
e = ""
f = None

print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print(bool(e))
print(bool(f))

#1) 0
#2) 0.0
#3) false
#4)""
#5){},[],()
#6) none

#input and output 

age = 23 
name = "zain"
print("hello")
print(name)
print("your age is")
print(age)

age =56
name = "shubh"
#1st way of using variables inside a statement

print("hello", name, "your age is", age)

#2nd way of using variables inside a statement
print(f"hello {name}, your age is {age}")

#inputs
input ("what is your age ?")

print("how are you")

age = input("what is your age ?")
print(f"how are you your age is {age}")


