print("Raising Custom Errors")
print("Using the Raise keyword: ")
a=int(input("Enter any value between 5 and 9: "))
if a<5 or a>9:
    raise ValueError("Value should be between 5 and 9 ")
else:
    print("You entered the right value")

print("definig the custom Error:  user defined Error")
print("Creating the new class: ")
class invalidAge(Exception):
    def __init__(self,message="Age Cant be 0 or leass than 0"):
        self.message=message
        super().__init__(self.message)
    
try:
   age=int(input("enter Your Age : "))
   if(age>0):
       print("You Age is : ",age)
   else:
       raise invalidAge() 
except:
     print("Exception Ocurred: ",invalidAge().message)     

class Quit(Exception):
    def __init__(self,msg="please Quit the program."):
        self.msg=msg
        super().__init__(msg)
try:
   m=input("Enter Message: ")
   m=m.upper()
   if(m=="QUIT"):
       print("STOP.............")
   else:
       raise Quit
except :
    print("Error: ",Quit().msg)       
       

