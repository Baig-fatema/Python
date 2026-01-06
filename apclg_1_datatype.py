#Data types and variables in python
#features of python
#1 simple and easy to undersatnd
#python is free and open source
#3.high level lang
#4.Developed by Guideo van Rossum
#5 .portable

print("Hello World!") #print() is a function
print("My name is Fatema","  my address is Khuldabad")
print(23)
print(34)


#Variables:
age=23
print(age)
age+=2
print(age)
print(45+5)

name="Fatema"
ag=19
price=25.99
print(name)
print(age)
print("My name is: ",name,"and my age is: ",age)

#rules for identifiers 
#identifiers are name of the vaibles ,function ,classe
#A to Z ato 1 to  19

print(type(name))
print(type(age))
print(type(price))
#Data types 
#1. Integer
#2/String
#3. Float
#4. Boolean
#5 None

po=1234
ne=-9867

surname="Baig"
fl=45.80

t=True
f=False
#None
print(surname," Type: ",type(surname))
print(age," Type: ",type(age))
print(False," Type: ",type(f))
print(True," Type: ",type(True))
print(surname," Type: ",type(None))

#keywords in python"property#reserved words in python
# keywords cant be overrride
# python is casesensitive

#sum of two numbwr
num=2
num2=6
sum=num+num2
print("sum : ",sum)

#cooments in python
print("Hello world")

#operators in python

print("Arithmetic Operator")

a=2
b=56
sum=a+b
print(sum)
print(b-a)
print(a*b)
print(b/a)
print(a**b) #power operator
print(a%10)

print("Relational Operators")

x=67
y=23
print(x>y)
print(x>=y)
print(x<y)
print(x<=y)
print(x==y)
print(x!=y)
print("Assignment Operators")
num=10
num+=10
num-=3
num*=2
num/=3
num%=2

print("logical  Stement")
t=True
f=False
print(t and f)
print(t or f)
print(not t)
a=50
b=30
print(not False)
print(a>=b)

#type conversion(automatic)
a=2
b=4.25
sum=a+b
print("sum: ",sum)
print(type(sum))
#type casting (USer defined)
a="2"
b=4.5
sum=int(a)+b
print("Sum: ",sum)
print(type(sum))

a=3.14
a=str(a)
print(type(a))

#input in python
a=int(input("Enter Number"))
print(a)
print(type(a))

s=str(input("enter Your name "))
print(s)
print(type(s))

f=float(input("Enter Float Value: "))
print("Float: ",f)
print(type(f))

name=input("Enter  Name: ")
age=int(input("Enter Your Age: "))
marks=int(input("Enter MArks"))
print("Name: ",name,"\n Age: ",age,"\n Marks: ",marks)

#Question1
num1=int(input("Enter number 1 "))
num2=int(input("Enter number 2  "))
sum=num1+num2
print("Sum: ",sum)
#Question2
side=int(input("Enter Side of the Square"))
area=side*side
print("Area of Square: ",area)
#Question3

f1=float(input("Enter First Float: "))
f2=float(input("Enter Second Float: "))
avg=float((f1+f2)/2.0)
print("Average: ",avg)

a=int(input("Enter a: "))
b=int(input("Enter b: "))
print((a>=b))
if(a>=b):
    print("TRUE")
else:
    print("False")    





