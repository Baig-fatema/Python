# loops in python
for i in range(1,101):
    print(i)

# while loop
i=1
while i<=10:
    print(i)
    i+=1
#list
names=["FAtema","Amena","Roman","sofiyna"]
for i in range(0,len(names)):
    print(names[i])

for i in names:
    print(i)     

# for step size 4
for i in range(1,10,4):
    print(i)

# tiple
tup=(23,43,543,6)

for i in tup:
    print(i)

# String    
str="Hello World!"
for i in str:
    print(i)


# for loop with else
for i in range(1,5):
    print("Value find",i)
else:
    print("Value not found")  
    
# break continue and pass 

for i in range(100):
    if(i==5):
        break
    if(i==3):
        print("continue")
        continue
    else:
        print(i)


if(True):
    pass       



