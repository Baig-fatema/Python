print("sorting in Python:")
print("inbuilt Sorting")
l=[56,3,4,2,1,34,78]
l.sort()
print(l)
print("Reverse: ")
l.sort(reverse=True)
print(l)
print("Custom Sorting Algorithm: ")
print("Bubble Sort:")
def bubblesort(l):
    size=len(l)
    for i in range(size):
        for j in range(0,size-i-1):
            if (j+1>j):
                l[j],l[j+1]=l[j+1],l[j]  #swap
    return l            

l=[9,8,6,4]
print("list:",l)
sortedlist=bubblesort(l)
print("bubble sort:",sortedlist)

print("Insertion Sort: ")
l=[8,4,6,9,15,12]
print(l)
def InsertioSort(l):
    for i in range(0,len(l)):
        for j in range(i+1,len(l)):
            if l[j]<l[i]:
                l[i],l[j]=l[j],l[i]  #swap
    return l            
sortedlist=InsertioSort(l)
print("Insertion Sort: ",sortedlist)
print("Merge Sort: divide and conquer")
def Merge_sort(l):
    if len(l)>1:
        mid=len(l)//2
        left=l[0:mid]
        right=l[mid:len(l)]
    Merge_sort(left)
    Merge_sort(right)    

l=[23,5,4,7,10,36]
print("List: ",l)
sortedlist=Merge_sort(l)
print("Merge Sort: ",sortedlist)
