import numpy as np
print("Spliting and combinig Array")
print("Concatinate Array")
a=np.array([1,2,3,4,5])
b=np.array([20,30,50,90])
print(np.concatenate([a,b]))

print("concatinig on Axis")
darr=np.array([[1,2,3],[4,5,6]])
darr2=np.array([[4,6,5],[9,7,8]])
print("Axis 1 Concatinition")
print(np.concatenate([darr,darr2],axis=0))
print("Axis 2 Concatinition")
print(np.concatenate([darr,darr2],axis=1))

print("Horizantal concatinitio")
print(np.hstack(darr))
print("Vertical concatinitio")
print(np.vstack(darr))

print("Split")
a=np.array([10,12,23,34,79,56])
print(a)
b=np.array_split(a,3)  #breaking array in 3 array and storing in b
print(b)
print(b[1])
print(b[2])
print(b[0])


print("Spliting 2D array: ")
print(np.array_split(darr,3))