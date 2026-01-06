print("Difference between is , == ")
print("is compare exact location(identity) in the memory")
print(" == Compare the values")
a=4
b="4"
print("is",a is b)
print("==",a==b)
a=[1,2,3]  # list are mutable 
b=[1,2,3]
print("is : ",a is b)  #change memory
print("==",a==b ) # value

a=3  #a is b return true because here a and b are constat they are immutable
b=3
print("is",a is b)
print("==",a==b)

