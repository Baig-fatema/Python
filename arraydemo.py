import numpy as np
from sys import maxsize
#reverse the array
arr=[1,2,3,4,5]
print(arr)
arr.reverse()
print("reverse: ",arr)
arr.sort(reverse=True)
print("MAx: ",arr[0])
print("Min: ",arr[len(arr)-1])
#find kth max and kth min element in the array
k=int(input(f"Enter the k value from range 1 to  {len(arr)} : "))
arr.sort(reverse=False)
try:
    print("Kth max Element is: ",arr[len(arr)-k])
    print("kth min element is: ",arr[k-1])
except Exception as e:
    print(e)
print("Move all the Negetive Elemests of the array to one side: ")    
a=[-5,3,4,-9,-4,3,8,9]
print(a)
a.sort()
print(a)
# # find the max and min element in the
# arr=np.array([45,32,56,89,64,1])
# print(arr)
# print("MAx: ",arr.max())
# print("Min : ",arr.min())
print("find Union and intersection of two sorted array")
arr1={1,8,3,5,6,4,10}
arr2={3,4,5,12,39,8}
print("Array1: ",arr1)
print("Array2: ",arr2)
print("Union: ",arr1.union(arr2))
print("Intersection: ",arr1.intersection(arr2))


def maxsubarraysum(arr,size):
    max_so_far=-maxsize-1
    max_ending_here=0
    start=0
    end=0
    s=0
    for i in range(0,size):
        max_ending_here+=a[i]
        if(max_so_far<max_ending_here):
            max_so_far=max_ending_here
            start=s
            end=i
        if(max_ending_here<0):
            max_ending_here=0
            s=i+1
    print("MAximum Contigious sum is: ",max_so_far) 
    print("starting index: ",start)
    print("ending index is: ",end)           
print("Find the Largest Sum of the Contiguous Array :")
arr=[-2,-3,4,-1,-2,1,5,-3]
print("Array: ",arr)
maxsubarraysum(0,len(arr))


