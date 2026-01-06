# You are given the heads of two sorted linked lists list1 and list2.
# Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
# Return the head of the merged linked list.
# Input: list1 = [1,2,4], list2 = [1,3,4]
# Output: [1,1,2,3,4,4]
def Merge_sort(lst1,lst2):
    merge=[]
    if len(lst1)==0 and len(lst2)==0:
        return []
    if len(lst1)==0:
        return lst2
    if len(lst2)==0:
        return lst1
    for i in range(len(lst1)+len(lst2)):
        if((i>len(lst1)and i==len(lst2)) or (i>len(lst2)and i==len(lst1))):
            break
        if(len(lst2)==i):
            merge.append(lst1[i])
        elif(len(lst1)==i):
            merge.append(lst2[i])
        elif lst1[i]==lst2[i]:
            merge.append(lst1[i])
            merge.append(lst2[i])
        elif lst1[i]<lst2[i]:
            merge.append(lst1[i])
            merge.append(lst2[i])
        elif lst1[i]>lst2[i]: 
            merge.append(lst2[i])
            merge.append(lst1[i])        
    return merge
list1 = [1,2,4,5]
list2 = [1,3]
print("list1:",list1)
print("list2:",list2)
merge=Merge_sort(list1,list2)
print("Merge: ",merge)
list1 = []
list2 = []
print("list1:",list1)
print("list2:",list2)
merge=Merge_sort(list1,list2)
print("Merge: ",merge)
list1 = []
list2 = [1,3]
print("list1:",list1)
print("list2:",list2)
merge=Merge_sort(list1,list2)
print("Merge: ",merge)
list1 = [1,2,4]
list2 = []
print("list1:",list1)
print("list2:",list2)
merge=Merge_sort(list1,list2)
print("Merge: ",merge)
# list1 = [1,2]
# list2 = [1,3,4,5]
# print("list1:",list1)
# print("list2:",list2)
# merge=Merge_sort(list1,list2)
# print("Merge: ",merge)