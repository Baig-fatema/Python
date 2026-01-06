# functions in py
def Avg():  #function definition
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    c=int(input("Enter number 3: "))
    print((a+b+c)/2)

# function call
Avg()

def great():
    name=input("Enter your name: ")
    print("Good day! ",name)

great()

# user defined function
# built in function
# len, range(), print()

# function with arguments
def Addition(a,b,c):
    print((a+b+c))

Addition(1,2,3)

# function with return values
def fact(n):
    f=1
    for i in range(1,n+1):
        f*=i

    return f 

print(fact(5))   

# default value
def Goodday(name,ending="Thanks"):
    print(f"Good day! {name} {ending}")

Goodday("Fatema","Bye")
Goodday("Roman")    


# recursion
# function call itself
def Fact_Recursion(n):
    if(n==1 or n==0):
        return 1
    return n*Fact_Recursion(n-1)

print(Fact_Recursion(4))

def Sum_Recursion(n):
    if(n==0):
        return 0
    return n+Sum_Recursion(n-1)


print(Sum_Recursion(5))
