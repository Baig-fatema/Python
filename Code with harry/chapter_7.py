no=int(input("Enter number: "))
for i in range(1,11):
    print(f"{no} X {i} = {no*i}")

names=["fatema","saema","Smair","Roman","Ayan"]

for i in names:
    if i.lower().startswith("s"):
        print(f"Hello {i}")

n=34
for i in range(2,n):
    if(n%i==0):
        print("Not Prime")        
        break
else:
    print(n," is Prime")    

sum=0
i=1
while(i<=10):
    sum+=i
    i+=1
print("sum",sum)

# factorial
n=5
fact=1
for i in range(1,n+1):
    fact*=i

print("Fact=",fact)    


# star pattern
for i in range(1,6):
    for j in range(1,i+1):
        print(" * ",end=" ")

    print()    

#pyramid
n=5
for i in range(1,n+1):
    for j in range(i,n+1):
        print(end=" ")   
    for k in range(1,(2*i)):
        print("*",end="")
    print()

# star square
n=6
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i==1 or j==1) or (i==n or j==n):
            print("*",end=" ")
        else:
            print(end="  ")    
    print()    


#multiplication table in reverse order
n=5
for i in range(10,0,-1):
    print(f"{n} X {i} = {n*i}") 