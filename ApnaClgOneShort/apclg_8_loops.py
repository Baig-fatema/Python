print("loops in python: ")
print("while loop: ")
'''
while condition:
  some code
'''
print("for loop")
i=1
while i<5:
    print(i)
    i=i+1

print("Print number from 1 to 100")
i=1
while i<=100:
    print(i)
    i+=1
print("Print numbers from 100 to 1: ")
i=100
while i>0:
    print(i)
    i-=1
print("print multiplication table of n: ")
n=2
i=1
while i<=10:
    print(n," X ",i," = ",n*i)
    i+=1

print("Print the elements of the list: ")
list=[1,4,5,16,2,5,36,49,81,100]
l=len(list)
i=0
while i<l:
    print(list[i])
    i+=1

print("search for number x in the tuple using loop:")
tup=(1,4,9,16,25,36,49,81,100)
x=36
l=len(tup)
i=0
while i<l:
    if(tup[i]==x):
        print(tup[i])
        break
    else:
        i+=1
print("break:")
i=1
while i<=5:
    if(i==3):
        break
    print(i)
    i+=1
print("continue:")       
i=1
while i<=5:
    if(i==3):
        i+=1
        continue
    print(i)
    i+=1 
print("odd")
i=1
while i<=10:
    if(i%2==0):
        i+=1
        continue
    print(i)
    i+=1

print("for loop:")
'''
for el in list:
  #code

for with else
for el in list:
  #code
else:
    
'''
list=[8,9,56,456,76]
for i in list:
    print(i)

str=["potato","bringle","tomato","bendi","raddish"]
for i in str:
    print(i)

tup=(1,23,445,65,3,42,45)
for i in tup:
    print(i)    

str="fatema  baig afzal baig"
for i in str:
    print(i,end=" ")
else:
    print("\nend of string.....")   

print("range function: retturn sequence of numbers stareted from 0")
for i in range(5):    #starting not given
    print(i)  # 0 t0 5
print("range(): ")
for i in range(1,10): #starting + stopping condition
    print(i)

for i in range(1,10,2):
     # start  stop stepsize(increment by 2)
     print(i)

print("Even numbers: ")
for i in range(2,101,2):
    print(i) 
print("Odd numbers: ")
for i in range(1,101,2):
    print(i)    
for i in range(100,0,-1):
    print(i)    
print("multiplication table:")
n=3
for i in range(1,11):
    print(n*i)

print("pass statement:if you dont want to do any thong tin the loop")
for i in range(5):
    #empty
    pass  #skip the block

print("End")        
print("wap to find sum of first n numbers")
n=15
sum=0
i=1

while i<=n:
    sum+=i
    i+=1

print("Sum:",sum)
print("wap to find factorial of fist n natural numbers: ")

num=5
for i in range(1,num+1):
    fact=1
    for j in range(1,i+1):
        fact=fact*j
    print("num ",i," = ",fact)




    







