import numpy as np
print("Sort, Filter and Find Array")
a=np.array([90,34,2,12,45,7])
darr=np.array([[90,34,23],[12,7,34]])
print(a)
print("Sort: ",np.sort(a))
print(darr)
print("Sort 2d: ",np.sort(darr))

s=np.where(a==4)
print("Search: ",s)
s=np.where(a==12)
print("Search: ",s) #at 3rd index

print(a)
print("element index who are divisible by 2: ")
div=np.where(a%2==0)
print(div)

print("Filter")
f=np.array([23,45,65,12,2])
# creating new array from exisiting one
fa=[True,False,True,False,True] #exact no of values in filterd array [23 65  2]
new=f[fa]
print(new)
print("Create new array of element > 20")
fa=f>20
new =f[fa]
print(new)
print("Create new array of element % 2")
fa=f%2==0
new =f[fa]
print(new)