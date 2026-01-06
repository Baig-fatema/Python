friends=["fatema","Apple",34,True,3.23,"Aakash"]
print(friends[0])
print(friends[3])
friends[3]=False  #Lists are mutable 
print(friends)

print(len(friends))
friends.append("Roman")
print(friends)
# slicing
print(friends[1:4])

# list methods
# list methods are changing in the existing list
print(friends)

l1=[1,2,345,64,12]
l1.sort()
print(l1)

l1.reverse()
print(l1)

l1.insert(1,90)
print(l1)
l1.insert(3,100)
print(l1)
l1.insert(100,12) #if index in greater than len then it will insert at the end
print(l1.index(100))
print(l1.pop(3))  #popped element
print(l1)

l1.remove(12)  #remove first occurence

print(l1)
