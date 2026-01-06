def transpose(A):
    if(len(A)==0):
       return A
    if(len(A)==1):
        B=[[0 for x in range(len(A))] for y in range(len(A[0]))]
        for i in range(len(B)):
            for j in range(len(B[0])):
               B[i][j]=A[0][i]      
        return B   
      
    B = [[0 for x in range(len(A))] for y in range(len(A[0]))] 
    for i in range(len(A)): 
       for j in range(len(A[0])): 
        B[i][j] = A[j][i] 
    return B

# lst=[ [1, 1, 1, 1], 
#  [2, 2, 2, 2], 
#  [3, 3, 3, 3], 
#  [4, 4, 4, 4]]
lst=[[1,2],[3,4]]
b=transpose(lst)
print(b)
