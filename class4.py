#single line comment -> code ko hide krne ke liye use hota hai 

"""
multi line comment / doc string comment

"""

#variables -> variable is a name that is used to store data in computer memory

chacha = 12
print(chacha)

#for = 12 #keyword cannot be used as a variable name 
#print(for) # error
zishan_khan = 12 
 #rules of writing a variable name

#1 ) you cannot use spaces in variable name
#2) you cannot start a variable name with a numeric value
#3) you should not use special characters in your variable name (!@#$%^&*)
#4) you cannot use keywords as a variable name (for, if, else, elif, while, break, continue, def, return, class, import, from, as, try, except, finally, raise, with, lambda, yield, global, nonlocal, assert)

#data types -> data types are the type of data that we store in variables

"""
1 ) number data types -> integer, float, complex
2) string data types -> str
3) boolean data types -> bool , true or false

"""

#integer data type -> integer data type is used to store whole numbers in variables
a = 45
print(type(a))


#float data type -> float data type is used to store decimal values in variables
b = 3.14
print(type(b))

#complex data type -> complex data type is used to store complex numbers in variables
c = 2+ 3j
print(type(c))

#boolean data type -> boolean data type is used to store true or false values in variables
#true , false(0, 0.0,(), {}, [],"", none) are false values

# a = true
print(type(a))

#string data type -> string data type is used to store text in variables , koi bhi text ko "" ke andr likho to wo string data type hoti hai 
name = " zain"
print(type(name))

3
#indexing -> indexing is used to access the individual characters of a string
#string indexing starts from 0 and goes upto n-1 where n is the length of the string
#string indexing can be done in two ways -> positive indexing and negative indexing



naam ="rishabh"
print(naam[-7])

#slicing -> slicing is used to access a part of the string
#string slicing can be done in two ways -> positive slicing and negative slicing
name = "rishabh"
print(name[0:3 :1]) #positive slicing
print(name[-7:-4:1]) #negative slicing
print(name[::-1]) #reverse slicing


"""

type conversion -> type conversion is used to convert one data type to another data type

"""
a = 12 #int
b = str(a)
print(type(b))
print(float(a))


name = "zain" # cannot be converted to int or float because it is a string and it does not represent a number

name = input("enter your name :") #keyword input is used to take input from the user and it always returns a string data type
print(name)