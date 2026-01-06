def Transpose(lst):
    if(len(lst)==0):
        return []
    if(len(lst)==1):
        lst1=[]
        for i in range(len(lst)):
            for j in range(len(lst[0])):
                lst1.append(lst[i][j])
            lst[0]=lst1    
        return lst 
    row=len(lst)
    col=len(lst[0])
    res=[[0 for i in range(col)] for j in range(row)]
    for i in range(len(lst)):
       for j in range(len(lst[i])):
           res[i][j]=lst[j][i]           
    lst=res
    return lst

lst=[[1,2,3],[4,5,6],[7,8,9]]
print("length: ",len(lst[0]))
print("original List: ")
for i in range(len(lst)):
    for j in range(len(lst[i])):
        print(lst[i][j],end=" ")
    print()    
print("End")    
print("Transpose: ") 
lst=Transpose(lst)
for i in range(len(lst)):
    for j in range(len(lst[i])):
        print(lst[i][j],end=" ")
    print()
print("2 case : ")
lst=Transpose([])
print(lst)
print("Use Case 3rd: ")
lst=Transpose([[1,2]])
print(lst)
print("Use Case 4: ")
lst=Transpose([[1]])
print(lst)     
