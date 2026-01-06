#loops in python
#for loop
#while loop
import os
name ="Fatema"
for i in name:
    print(i)

colors=["red","Green","Blue","Black"]
for c in colors:
    print(c)
    for i in c:
        print(i)

#range function
for k in range(5):
    print(k+1)
# os.system('cls')   //clear screen

for j in range(1,11):  #1 to 10
    print(j)


for i in range(1,11):
    print(i*4)

for i in range(1,10,3):
    print(i)

#in reverse order
print("In reverse order")
for r in reversed(range(1,11)):
    print(r,end="  ")   

#multiplication table of 2
for i in range(1,11):
    print("2 X ",i," = ",i*2)  

#nested for loop
for i in range(1,7):
    for j in range(1,i):
        print("*",end="   ")              
    print() 

print("Number Series: ")
for i in range(1,4):
    for j in range(1,4):
        for k in range(1,4):
            print(k,i,j,end="  ")
        print()            
    
