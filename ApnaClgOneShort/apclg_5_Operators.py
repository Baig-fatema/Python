print("Operators in python")
print("1. Arithmatic Operator: ")
a=5
b=2
print(a+b)
print(a*b)
print(a-b)
print(a/b)  #flaoting value
print(a//b)  #Integeral division
print(a**b) #exponential
print(a%b)

print("2. Comparision /relational operator: ")

print(a==b)
print(a!=b)
print(a<b)
print(a<=b)
print(a>b)
print(a>=b)

print("3. Assignment Operator.")

a=50
print(a)
a+=30
print(a)
a-=30
print(a)
a*=2
print(a)
a/=20
print(a)
a%=3
print(a)
a**=2
print(a)

print("4. Logical Operators")
t=True
f=False
print(t and f)
print(not f)
print(t and t)
print(f and f)
print(t or f)
print(f or f)

print("******** TYPE CONVERSION **************")
print("1. type conversion (auotomatic)")
print("2. Type Casting (forcefully by user)")

print("Type Conversion")
a=2
b=4.24
sum=a+b  #implicit conversion to float of a
print("sum: ",sum ," Type: ",type(sum))

print("Type casting ")
sum=a+int(b)
print("sum: ",sum ," Type: ",type(sum))

q=90
q=str(q)
print(a," type: ",type(q))

print("Indexing in python: ")
str="this is the string"
print(str[0])
print(str[9])
print(str[3])
print("Strings are immutable in python")

print("Slicing: accessing the parts of the string")
str=str[0:7] #slicing
print(str)
print(len(str))
print("slicing with the negetive index")
fruit="Apple"
print(fruit[-1])  #ending index
print(fruit[-2])
print(fruit[-7:-1])

print("String functions")
print(fruit.endswith("e"))
print(fruit.startswith("A"))
print(fruit.index("A"))

print(fruit.capitalize)
print(fruit)
fruit=fruit.replace("l","k")
print(fruit)
find=fruit.find("p")
print(find)
count=fruit.count("p")
print(count)

print("q1")
fname=input("enter your first name: ")
print("Lenght: ",len(fname))

str="String"
print(str.count("S"))


