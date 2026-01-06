import numpy as np
print("Adding and Removing Elements in Array")

arr=np.array([12,2,3,45,89])
# append add at last
print(arr)
print(np.append(arr,90))
print("Appending in 2d Array: ")
darr=np.array([[1,2,3],[4,5,6]])
print(darr)
print(np.append(darr,90,800))

print("Insert 1D: ",np.insert(arr,1,55))
print("Insert 2D: ",np.insert(darr,1,[55,99]))

print(np.insert(darr,1,[50,99,10],axis=0))
print(np.insert(darr,0,[8,9,0],axis=0))


print("Delete Element : ")
print(arr)
print(np.delete(arr,1))