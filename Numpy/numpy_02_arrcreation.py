import numpy as np
print("numpy Array Creation Method")
arr=np.array([[1,2,3],[4,5,6],[97,8,9]])
print(arr)
print(arr.shape)
print(arr.dtype)
print("X- Axis 1 y-Axis 0")
print("Axis 0 sum")
sum0=arr.sum(axis=0)
print(sum0)
print("Axis 1 sum")
sum1=arr.sum(axis=1)
print(sum1)
for iter in arr.flat:
    print(iter,end=" ")

print("\nNumber of dimension :",arr.ndim)
print("Size of Array: ",arr.size)
print("total bytes consumes: ",arr.nbytes)

one=np.array([1,2,3,4,5])
print(one.argmax())  #return the index of max element
print(one.argmin())  #return the index of min element

#sort
print(one.argsort())  #return index of sorted array
print("2D Array: ")
print(arr.argmax(axis=1)) #y axis me max elements
print(arr.argmax(axis=0)) #x axis me max elements
print(arr.argmin(axis=1)) #y axis me min elements
print(arr.argmin(axis=0)) #x axis me min elements
#reshape
arr.ravel()
print(arr.shape)

mat1=np.array([[1,2,3],[4,5,6],[7,8,9]])
mat2=np.array([[1,1,1],[2,2,2],[3,3,3]])
print("Matrix Addition: ")
print(mat1+mat2)
print('Matrix multiplication')
print(mat1*mat2)
print('Matrix subtracation')
print(mat2-mat1)
print("array sqrt")
print(np.sqrt(arr))
print("Min: ",arr.min())
print("MAx: ",arr.max())
print("Return the Element which are greater than 2")
print(np.where(arr>2)) #return than index of the element in tuple

print(np.count_nonzero(arr)) #return the tuple of index
arr[1,0]=0   #changig the element at 2nd row 1st col
print(arr)

