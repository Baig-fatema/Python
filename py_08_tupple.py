# tupple
"""
tupples are immutable 
{}

"""
tup=(0,1,2,3)
print(tup[0])
print(tup[1])
# tup[0]=2 error

print(type(tup))
# singe value tupple
t=("fatema",)
print(t, type(t))

n=("fatema")
print(n, type(n)) #fatema <class 'str'>

print(tup.index(1))

print(tup.count(1))

# 
lst=[]
move1=input("enter first movie")
move2=input("enter first movie")
move3=input("enter first movie")
lst.append(move1)
lst.append(move2)
lst.append(move3)

print(lst)

# ist is palindrome or not
l=[1,2,3,2,1]
revl=l.copy()
revl.reverse()
if(l==revl):
    print("Palindrome")
else:
    print("not palindrome")    


grade=("C","D","A","A","B","B","A")
print("A: grade count ",grade.count("A"))

glist=list(grade)
glist.sort()
print(glist)
print(type(glist))