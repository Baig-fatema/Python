print("Exception Handling: ")
print("Use to handle the errors in the program")
print("if error occure than the program halt")
# a=int(input("enter The number: "))
# print(f" 10/a= {10/a}")  #error ZeroDivisionError: division by zero
# print("End ")

print("try - Except")
a=int(input("enter The number: "))
try:
    ans=10/a
    print("Answer: ",ans)
except Exception as e:
    print(" some Error occure: ",e)

print("Last Execution block ... end")

print("Handling the specific Error in python")
try:
    num=int(input("Enter any number: "))
    s=9
    s+=num
    print("s= ",s)
except ValueError as e:
    print("The Exception Occure : ",e)
print("Stopping the code")  
print("list exception in python: ")  
lst=[1,2,3,4,5]
try:
   print(lst[6])
except IndexError as e:
   print(e) #list index out of range
print("End ")   


