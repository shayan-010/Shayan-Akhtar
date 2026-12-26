#list

#syntax of list

# l =[12,13,14,23,34,45]
# print(type(l))
# print(l)

#superpowers of list 

#heterogenous nature -> a list can store any kind of data type at the same time
#eg 
# a =[12,24.3,"hello", [1,2,3],True, print()]
# print(a)

# #ordered-> it is like indexing
# a = [10,20,30,40,50]
# print(a[0])
# print(a[0:3:])

#mutable-> in this we can change any element of a list
# a =[10,20,3,40,50]
# a[2]= 30
# print(a)


#duplicates-> list can store duplicates items

# a =[12,12,12,12,12]
# print(a)

#list traversing 
# a =[10,20,30,40,50]
#method 1->traversing over elements
# for i in a:
#    print(i)

#method 2-> iterating over index

# for i in range(5):
#    print(i)
#    print(a[i])
#    print(f"{i}->{a[i]}")



# print(dir(list))
# help(list)

# a =[10,20,30,40]
# a.append("hello")
# print(a)
# a.clear()
# print(a)
# b = a
# b[0] = 1000
# print(b)# in this both a & b both elements will change
# b = a.copy()
# print(b)#in this both b and a value will may be diiferent as b make their own space

# a=[10,20,30,40,10,20,10,40,10,30,10]
# print(a.count(10))

# a =[10,20,30,40]

# a.extend("hello")
# print(a)
# a.extend(range[100,1001,100])
# print(a)


# a =[10,89,45,67,30]
# for i in range(len(a)-1,-1,-1):
#     print(a[i])


# a =[10,89,45,67,30]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# print(b)


# a =[20,10,30,40,30,10,20]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("palindromic list")
# else:
#     print("not palindromic list")

# a = [20,10,30,40,30,10,20]
# a.reverse()
# print(a)
# if a == a:
#     print("palindrome")
# else:
#     ("not")

a =[10,20,30,30,20,10]
v = len(a)-1
for i in range(o,len(a)//2):
    if a[i]==a[v]:
        v = v-1
    else:
        print("not a palindrome")
        break
else:
    print("palindrome")

