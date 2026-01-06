import numpy as np
print("Introduction to the Numpy: ")
#pip install Numpy
#pip install jupyter
myarr=np.array([3,6,32,7])
print(myarr)
print("Type:",type(myarr))
#giving the data type and the size to the numyarr
arr=np.array([12,34,54,3],np.int8) #type int of 8 byte
print(arr)
print("Acessing the array elments: ")
print(arr[0])
print(arr[1])
print(arr[3])
print("Infromation of the array: ")
print("shape 1d or 2 d: ",arr.shape) #return the column and row 4,
print("type: int,float",arr.dtype) #int8 or int32 int64, float64
print("float Array: ")
floatarr=np.array([1.2,3.4,4.5],np.float16)
print("flaot: ",floatarr)
print(floatarr.dtype)
print(floatarr.shape)
print("Array elements: ")
for i in floatarr:
    print(i,end=" , ")

print("Creating the 2D Array: ")
twodarr=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(twodarr)
print(twodarr.shape) #(3, 3) 3row 3col
print(twodarr.dtype)
print("2D array:")
for i in twodarr:
    for j in i:
        print(j,end="  ")
    print()    
print(twodarr[0,1])  #0th row first index   
print(twodarr[0,2])  #0th row sec index   
print(twodarr[1,1])  #1th row first index   

print("Numpy Array Creation methods in python: ")
print("1. using the list,tuples")
#as above
#creating the numpyarr using the tuple
tip=np.array((12,34,54,65))  #using the tuple
print(tip)

print("2.Intrinsic numpy Array creation objects: ")#function
zeros=np.zeros((2,3)) #2 rows 3 columns 0 array
print(zeros)
print(zeros.dtype)
print("rng function")
r=np.arange(15)  # 0 to 15 numpy array
print(r)
print(r.dtype)
print("lin space")
lspace=np.linspace(1,5,12) # 1 se leke 5 tak equally linearly 12 elememts
print(lspace)
print("empty")
emp=np.empty((4,6)) #4,6 random array
print(emp)
empl=np.empty_like(lspace)  #copy the array
print(empl)
ide=np.identity(45)
print(ide)
print(ide.dtype)

arr=np.arange(99)
print(arr.shape)
#reshape
arr=arr.reshape(3,33)
print(arr.shape)

#converting to 1d array
arr=arr.ravel()
print(arr.shape)







