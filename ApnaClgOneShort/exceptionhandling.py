print("Exception Handling in Python:")
# compile time error 
# logical error 
# run time error 
#  structure 
# try:
#     pass
# except:
#     pass
# else:
#     pass
# finally:
#     pass
x=10
y=0
# z=x/y
# print(z) ZeroDivisionError: division by zero
try:
    z=x/y
    print(z)
except Exception as e:
    print(e)   
print("Another Way")     
try:
    z=x/y
    print(z)
except ZeroDivisionError as e:
    print(e)    
else:
    print("No Error")
    
        