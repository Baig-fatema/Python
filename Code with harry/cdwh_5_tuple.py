# tiple are immutable
a=(1,2,3,4,5)
print(type(a))
b=()
print(type(b))

# single element tuple, compulsory to add ,
c=("fatema",)
print(type(c))

d=(2)  #consider int
print(type(d))
a=(1,2,3,"Fatema",2,12,2.0,True,345.3)

print(a)
print(a[0])

no=a.count(2)
print(no)
print(a.index(float(2.0)))

# repeated value

tup=(1,2,3)
reap_tuple=tup*3
print(reap_tuple)

# in 
print(1 in tup)

#len
print(len(reap_tuple))

# slicing
print(tup[1:3])

