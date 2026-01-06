# py venv env1
# py venv env2
# py env1/scripts/activate
# pip install pandas

# pip freeze reuirements.txt
# deactivate
# py env2/scripts/activate
# pip install -r requirements.txt


# name=input("enter name: ")
# marks=int(input("Enter marks: "))
# phno=input("enter phone number: ")

# print("Then name is {}. his marks are {} and phone number is {}".format(name,marks,phno))

mul=lambda n,i:n*i
l=[1,2,3,4,5,6,7,8,9,10]
n=5
mul_table=[n*i for i in l]
print(mul_table)

s=''''''
for i in mul_table:
    s+=str(i)+"\n"

print(s)

def divby5(n):
    if n%5==0:
        return n

numberdivisibleby5=filter(divby5,l) 
print(list(numberdivisibleby5))   

l=[123,432,54,90,899,900]

def greater(a,b):
    if a>b:
        return a
    else:
        return b
    
from functools import reduce

print(reduce(greater,l))