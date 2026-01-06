#loops
#while loop

i=1 #iterator
while i<=10: #iteratoins
    print(i,end=" ")
    i+=1

print("\nEnd loop")   
while i>=1: #iteratoins
    print(i,end=" ")
    i-=1

print("\nEnd loop")   

i=1
while i<=5:
    if(i==3):
        i+=1
        continue
    print(i)
    i+=1
print("break")    
i=1    
while i<=5:
    if(i==3):
        break
    print(i)
    i+=1


print("for loop")
list=[1,2,3,4,3,2]
for el in list:
    print(el)

tup=(1,2,3,4)
for i in tup:
    print(i)


str="fatema"
for char in str:
    print(char)
else:
    print("end")    


#range
print("range")

for i in range(5): #(0 to 4)
    print(i)

for i in range(1,11): #(1,10)
    print("2 X ",i,"=",2*i)

for i in range(2,100,2): #strat from 2 to 100 and increase by 2
    print(i)


#verserve
for i in range(10,0,-1): # 10 t0 1
    print(i)

#pass
for i in range(5):
    pass #dont want to do anything right now

print("pass end")
