#sets
""""
immutable 
duplicates not allowed
unordered
immutables
"""
#null set
null_set=set()
#this is empty dict not set
# null_set={}

set={1,2,3,4,"fatema",1.23}
print(set)
print(type(set))

print(null_set,type(null_set))

#set elements are immultable but set is mutable

set.add(23)
set.add("roman")
print(set)

set.remove("fatema")
print(set)


#we ca store tupple in set but we cant store list and dict in set bcoz this 2 are mutable

set.add((1,2,3)) #adding tupple
# set.add([1,2,3]) #TypeError: unhashable type: 'list'
# set.add({"name":"fatema"}) #TypeError: unhashable type: 'dict'
print(set)

print(len(set))
# set.clear()
# print(len(set))

print(set.pop())
print(set.pop())
print(set.pop())

s1={1,2,3,4}
s2={4,5,6,7}

#union
print(s1.union(s2))

print(s1.intersection(s2))

print(s1.difference(s2))
print(s2.difference(s1))
