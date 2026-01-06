# walrus operator : allows to assign a value to variables as part of an expression

if(n:= len([1,2,3,4]) >0 ):
    print(n," is lenght of list")


# type defination in python 
#  defining the type of var to acces their methods

n : int =5
name : str ="Fatema"

# sum function takes a,b as an integer and return -> int
def sum(a : int ,b : int) -> int:
    return a+b

# advance typing
from typing import List,Union,Dict,Tuple


# Match case  same as switch case in java
def Match_case(status):
    match status:
        case 202:
            return "Value Error"
        case 404:
            return "page not found"
        case 500:
            return "Server Error"
        case _:    #default case
            return "Defaule"  
print(Match_case(404))
print(Match_case(100))

# Exception handling
try:
    a=int(input("Enter number: "))
    print(a)
except Exception as e:
    print(e)    

# specific error handling
try:
    b=int(input("Enter number: "))
    print(a,b,"division: ",(a/b))
except ValueError as e:
    print(e)
except ZeroDivisionError as e:
    print(e)       


# raise exception
a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
if(b==0):
    raise ZeroDivisionError("Dividing by zero")  #raising custom error
else:
    print("The division is ",(a/b))

# try with else and finally
try:
    print("division : ",(a/b))
except Exception as e:
    print(e)
else:
    print("division perform successfully") #else will be execute if try is excuted    
  


def Demo():
    #try with finally
    lst=[1,2,3,4,5]
    try:
        print(lst[9])
        return
    except Exception as e:
        print(e)
        return
    finally:
        print("it always run even if you return from function")  

Demo()

def function():
    print("Hello world!")

# function()
print(__name__)
if __name__=='__main__':
    # if this code is run by the file in which it is present
    function()


# global var
a=89
def func():
    global a
    a=3  #local
    print(a)


print(a)
func()
print(a)

# enumerate
l=[1,2,3,4,5]

# index=0
# for i in l:
#     print(f"The item number {index} is {i}")
#     index+=1

# using enumerate function

for idex,i in enumerate(l):
    print(f"The item number {idex} is {i}")


# list comprehension

lst=[1,2,3,4,5,6,9]

# sqauredList=[]
# for i in lst:
#     sqauredList.append(i*i)

# print(sqauredList)

# using list comprehesion
squaredList = [i*i for i in lst]
print(squaredList)