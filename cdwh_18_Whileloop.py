#while loop in python

i=0
while(i<=3):
    print (i,end="  ")
    i=i+1

print("\nDone Out of the Loop")    
inp=2
while(inp<=35):
    inp =int(input("Enter the number"))

fact =1
i=1
num=int(input("Enter the number :\n "))
while(i<=num):
    fact=fact*i
    i=i+1

print("Factorail of : ",num," is = ",fact)        
    
count=5
while(count>0):
    print(count,end="   ")
    count=count-1  
else:
    print("\nI am out of while loop")  

#python doesnot have do-while loop
 #emulatio of dowhile loop in pytjon

while(True):
    n=int(input("\nEnter a number : "))
    print(n)
    if not n>0:
        break               
