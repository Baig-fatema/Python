'''
Challenge

Medium
Create a function names transpose that receives one argument: A list that contains lists. and returns a modified list.

Your task is to swap the rows and columns of the list. This is usually referred to as transpose in mathematics.

For example, assume this is the list:

lst = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
After transposing this list we'll get:

[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]'''
lst=[[1, 4, 7],[2, 5, 8],[3, 6, 9]]
def transpose(lst):
      
      temp
      for i in range(lst[0]):
            row=[]
            for item in lst:
                  row.append(item[i])
      return temp
           

for i in range(len(lst)):
        for j in range(len(lst[i])):      
            print(lst[i][j],end=" ")
        print()
print("Transpose:")        

