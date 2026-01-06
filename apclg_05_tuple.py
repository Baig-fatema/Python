# tup :
# in python tup is built in data type 
# that lets us create immutable sequence of vlaues
# list mutable
# but tup is immutable like strings
tup={1,2,3,54,2,32,4,}
print(type(tup))
print(tup)
# print(tup[0])
# print(tup[1])
# tup[0]=23  not allowed

t={}  #empty tup
print(t)
print(type(t))
# single value tuple
s={12,}  # , is needed other wise it is considered as int 
print("Single value tuple: ",s)
print("Type: ",type(s))

# slicng in tuple
tup=(2,1,3,1)
print(tup)
print(tup[0])
print(tup[1])
print(tup[1:3])
print(tup.count(1))

# practice question
list=[]
movie1=input("Enter Favoraite Movie: ")
movie2=input("Enter Favoraite Movie: ")
movie3=input("Enter Favoraite Movie: ")
list.append(movie1)
list.append(movie2)
list.append(movie3)
list.append(input("Enter Fourth Movie"))

print(list)
# palindrome
# list is palendrome or not
# copy:shallow copy return 
palendrome=[1,2,3,3,2,1]
cp=palendrome.copy()
rev=cp.reverse()
if(palendrome==rev):
    print("Lsit is Palendrome : ",list)
else:
    print("Not Palendrome")

l=["a","b","a"]
cp=l.copy()
rev=cp.reverse()
if(rev==l):
        print("Lsit is Palendrome : ",list)
else:
    print("Not Palendrome")

    



  





