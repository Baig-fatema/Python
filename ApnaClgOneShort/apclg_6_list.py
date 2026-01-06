print("List and tupples: ")
print("lsit a similar to the array")
marks=[90,67,87,45,65,89]
print(marks)
print(type(marks))

print(marks[0])
#manipulating the list
marks[0]=98
print(marks)
print("int list we can store details of diffrenet types ; ")
info=[1,"deaf","kajol",56.78]
print(info)
print("lists are mutable in python: ")

print("there limit of index in the python")
print("list slicing")
print(marks[0:5])
print(marks[-5:-1])

print("list methods: ")
print(len(marks))

marks.append(45)
print(marks)
marks.sort()
print(marks)

marks.reverse()
print(marks)
# marks.remove()
print(marks)

# fruits=["banana","apple","lichi","grpes"]
# (fruits.sort)
# print(fruits)

print("reverse: ")
marks=marks.reverse()

# marks.add(88)
print(marks)
# marks=mark.removee

print("tuples in python")
print("similar as list")

print("Tuple are immutable in python")

# tup={56,76,87,34,56}
# print(tup)
# print(type(tup))
# print(tup[0])
# print(tup[9])
# print("Tupple methods")
# print("Index")
# print(tup.index[2])
# print(tup.count(87))

print("Questions: ")
mov1=input("Movie1: ")
mov2=input("Movie2: ")
mov3=input("Movie3: ")

list=[]
list.append(mov1)
list.append(mov2)
list.append(mov3)
print(list)

print("Wap tp check the list contains the palindorme number is not")

list=[1,2,1]
rev=list.copy()
rev.reverse()
print(rev)
print("yes" if rev==list else "not")

grade=("C","D","A","A","B","B","A") #tuple
#count A
print(grade.count("A"))






