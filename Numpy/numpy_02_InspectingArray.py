print("Inspecting Array")
import numpy as nm
arr=nm.array([1,2,3,4,6])
print(arr.shape)
print(len(arr))
print(arr.ndim)
print(arr.size)
print(arr.dtype)
# convert data type of array
print("convert data type of array")
arr=arr.astype(float)
print(arr)
print(arr.dtype)