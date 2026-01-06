# variables
a=20
c=90
print(a+c)
name="fatema"
d=27.22
is_able=True
# datatypes
print(type(a))
print(type(c))
print(type(name))
print(type(is_able))
print(type(d))
n=None
print(type(n))

# _lastname="Afzal" invalid varable 
# var can be start with special symbol other than _ and digit,number and var name cnat contains white spaces

# operators in python
print(1+2)
print(2-1)
print(3*2)
print(3/2)
print(3//2)
print(3^4)  #XOR
# assignment operator
a=5
b=4
a+=b
print(a)
b-=2
print(b)
a*=3
print(a)
a/=3
print(a)
a//=3
print(a)

# comparison operator
a=True
b=False
print(a==b)
print(a!=b)
x=9
y=2
print(x<y)
print(x<=y)
print(x>y)
print(x>=y)

# logical operator
a=True
b=False
print(a and b)
print(a or b)
print(not a)

#type function and type casting
print(type("fatema")) 
num=int(input("Enter any number: "))  #type casting

print(type(num))

a="3.12"
print(a,"  ",type(a))
b=float(a)
print(type(b)," ",b)

# input from user
a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
print(a," ",b," a+b = ",a+b)