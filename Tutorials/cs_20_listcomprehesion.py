import math
print("List comprehesion")
nums=[1,2,3,4,5,6,7,8,9]
mylst=[]
for i in nums:
    mylst.append(i)
print(mylst)
mylst=[n for n in nums] # list comprehesion
print(mylst)    
sqr=[]
for i in nums:
    sqr.append(i*i)
print(sqr)    
sqr=[n*n for n in nums]
print(sqr)
sqr=list(map(lambda n:n*n,nums))
print(sqr)
cube=list(map(lambda n:n*n*n,nums))
print(cube)
listcompcube=[n*n*n for n in nums]
print(listcompcube)
print("Even number using the lambda")
even=list(filter(lambda n:n%2==0,nums))
print(even)
evencomp=[n%2==0 for n in nums]
print(evencomp)

print("dictionsry comprehension: ")
names=['Brace','Clark','peter','logan','wade']
heros=['Betman','Superman','Spiderman','Wolwerman','Deadpoot']
# my_dict={}
# for n,h in zip(names,heros):
#     my_dict[n]=h
# print(my_dict)
my_dict={name : hero for name,hero in zip(names , heros)}
print(my_dict)
print("Set Comprehension: ")
s=set()
for n in nums:
    s.add(n)
print(s)
s=set(n for n in nums) #set comprehension
print(s)