

# dict key value pairs
dict={} #empty dict
marks={
    "fatema":23,
    "Amena":54,
    "Roman":90

}
print(marks)
print(type(marks))
print(marks["fatema"])
print(marks.keys())
print(marks.values())


# dictionary is mutable
marks["fatema"]=100
print(marks)

# dictionary methods
print(marks.items())  #it return a tuple
marks.update({"Roman":87,"Renuka":25})

print(marks)
print(marks.get("fatema"))
print(marks["fatema"])

# print(marks.get("fatema2"))  #None
# print(marks["fatema2"])  #return error

# sets
s=set()  #empty set
s={1,52,34}
# collection of unique elements
# it doesnot maintian order
print(s)

# set methods
s={1,23,45,"fatema",6.5,True}
s.add(455)
print(s)

s.clear()
print(s)

# you cant change the existing values
# sets are unindex

# set operation
s={23,4,2,1,54}
print(len(s))
s.remove(1)
print(s)
s.update([12,43,2])
print(s)
# pop remove random element
print(s.pop())

# set union and intersection
s1={1,2,32,54}
s2={1,2,46,78,89}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))

print(s1.issubset(s2))
print(s2.issuperset(s1))

