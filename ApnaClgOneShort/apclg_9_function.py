print("Fucntion in python:")
print("block of code used to perform the perticular task:")
a=5
b=10
sum=a+b
print(sum)
def Sum(a,b):
    sum=a+b
    print(sum)
#calling the function
Sum(10,12)

def printHello(str):
    print(str)
printHello("Fatema") #function call
printHello("Hello World")
#def defining the function
def sumofintegers(list):  #parameter
    sum=0
    for i in list:
        sum+=i
    return sum

sumofnum=sumofintegers([1,2,3,4,5,6,6,7,8,9])  #argument
print("sum of integers: ",sumofnum)    
def swap(a,b):
    a=a+b
    b=a-b
    a=a-b
    print("A: ",a)
    print("B: ",b)

print("Before swapping: ")
a=9
b=4
print("A: ",a,"  B: ",b)
print("After Swapping: ")
swap(a,b)    

#types of function
#1. built in function : - > print() range()  len() type()  
#2. user defined functions : -> defined by the user

print("default function: ")
def cal_product(a,b=2):
    print(a*b)
    return a*b
cal_product(1,3)
cal_product(2)

print("wap to find the len of a lsit")
def cal_len(list):
    print("length: ",len(list))

cal_len([1,2,3,4,5,6])
print("Wap to print elements of list in single line")
def print_list(list):
    for i in list:
        print(i,end=" ")
print_list(["apple","ball","cat","dog","elephant"])

print("\nwap to find the factorail of n:")
n=5
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

fact=factorial(n)
print("Factorail of ",n,"is = ",fact)

def USD_to_INR(usd):
    inr=usd*83
    return inr

inr=USD_to_INR(5)
print("5 USD = ",inr,"INR")

print("wap to take input one number return odd if number is odd or return even")
def find_odd_even(num):
    if num%2==0:
        return "Even"
    else:
        return "Odd"
print("5 is: ",find_odd_even(5))    









