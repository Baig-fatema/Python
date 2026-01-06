#functions in python

#function defination
def sum(A,b): #parameters
    return A+b

#function call
print(sum(23,23)) #arguments actual value

def printHello():
    print("HEllO")

printHello()

print(printHello())

#types of functioon
#builtin function
"""
len()
print()
range()

"""
#user defined functions

def mul(a=1,b=1):
    return a*b

#default value
print(mul())
print(mul(23))

l=[1,2,3,4,5]

def lenOfList(l):
    return len(l)

print(lenOfList(l))

def printElements(l):
    for i in l:
        print(i,end=" ")

printElements(l)

print()

def fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

print(fact(5))       


#Recursion

def sumOfAllNumbers(n):
    if(n==1):
        return 1
    return n+sumOfAllNumbers(n-1)

print(sumOfAllNumbers(5))

def Factorial(n):
    if(n==1):
        return 1
    return n*Factorial(n-1)

print(Factorial(5))


