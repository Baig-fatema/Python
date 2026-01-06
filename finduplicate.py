print("Find the duplicate in the array: ")
arr=[1,2,90,78,2,1,78,4,4,7]
print(arr)
s=set()
print("duplicate")
for i in arr:
    if(s.__contains__(i)==False):
        s.add(i)
    else:
        print(i,end=" ")
def MergeSort(a,b):
    c=[]
    i=j=k=0
    while(i<len(a) and j<len(b)):
        if(a[i]<=a[j]):
            c.append(a[i])
            i+=1
            k+=1
        else:
            c.append(b[j])
            j+=1
            k+=1
    while(i<len(a)):
        c.append(a[i])
        i+=1
        k+=1
    while(j<len(b)):
        c.append(b[j])
        j+=1
        k+=1
    return c                           
print("\n merge two sorted array : ") 
a=[3,7,8,12]           
b=[4,8,10,17,21]
ms=MergeSort(a,b)
for i in ms:
    print(i,end=" ")
