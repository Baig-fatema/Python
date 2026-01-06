import numpy as nm
# basics
''''
list doesnot store in contiguous memory space
but the array store in contiguos memory place
- array contain same data type
- list support multiple data type
- pip install numpy
- np is basically used for mathematical operations on the array
 - Numpy: numerical python
'''
l1=[1,2,2,4,5,6]
l2=[3,9,4,5,6]
print(l1+l2)  #it concatinate it
print(l1*4)  #it 4 times print the same list
# on list it not perforrm the matehematical operations on it

# multiple data in list
# numpy array
print("Mathematical operations on the Numpy array:")
a=nm.array([1,2,3,4])
b=nm.array([2,3,4,5])
print(a+b)
print(a*5)

print("data types is single: ")
l=nm.array([1,2,3,8.0,8.9])
print(l) #convert all in the float
print(type(l))  #<class 'numpy.ndarray'>

# make sure the size
dl=[[1,2],[23,3,4,5]]  #any dimension is acceptable in list
print(dl)
print("2D array")
# darr=nm.array([[1,2],[23,3,4,5]]) #it give error of dimension
# print(darr)
darr=nm.array([[1,2],[23,3]]) #it give error of dimension
print(darr)
print(type(darr))
print(darr.shape)  #dimension
print(darr.dtype)  #data type of arr

print("Array creation in the Numpy")
arr=nm.array([2,3,4,5,6])  #not commma separated value
print(arr)
print(type(arr)) #nd array
print(arr.shape)
print(arr.dtype) 

print("MAtrics in Numpy")

mat=nm.array([[1,2,3],[3,4,5],[8,9,6]])
print(mat)
print(mat.shape)
print(mat.dtype)

print("Slicing")
arr=nm.array([1,2,3,4,5])
print(arr[0:3])
print(arr[0:])
print(arr[:3])
print(arr[2:3])
print(arr[3:5])

darr=nm.array([[20,10,30],[29,39,34]])
print(darr)
print("slicing of 2D array: ")
print(darr[0:2,0:2])

print("0 index slicing")
print(darr[0,1:3])
print(darr[0,1:3])
print(darr[1,2:])

print("Attribute of array")
print(nm.shape(darr))
print(nm.size(darr))
print(nm.ndim(darr))  #dimenssion
print(darr.dtype)
