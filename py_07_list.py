#list
marks=[98,67,54,34,23,12,3]
print(marks)
print(type(marks))

print(marks[0])

print(len(marks))

# it can contains diff tpe
stlist=["fatema",20,34.54]
print(stlist)
print(len(stlist),type(stlist))

#list are mitable in pythoon

marks[0]=87
print(marks)

#list silicing

print(marks[1:4])
print(marks[:3])
print(marks[1:])
print(marks[-3:-2]) #reverse

#list methods
print("list methods")

lst=[2,1,3]
print(lst)
lst.append(4)
print(lst)
lst.sort()
print(lst)
lst.sort(reverse=True)
print(lst)

lst.reverse()
print(lst)

lst.insert(1,30)
print(lst)
lst.pop(2)
print(lst)
lst.remove(4)
print(lst)
print(lst.count(2))
