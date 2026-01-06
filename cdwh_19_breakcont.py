#break and continue in python
for i in range(1,6):
    if(i==4):
        break
    else:
        print(i,end="  ")

#continue
print()        
for j in range(1,6):
    if(j==5):
        continue
    else:
        print(j,"  ")   
print("\n Continue")
i=1
n=2
while(i<=10):
    print(n," X ",i," = ",(n*i))
    if(i==5):
        print("Continue the loop.")
        continue
    i=i+1                         