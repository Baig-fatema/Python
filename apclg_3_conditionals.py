#conditionals in python
#if
age=21
if(age>=18):
    print("You can Vote")

if(True):
    print("this is True")

#elif(else if())
#hanging elif() is not allowed
light="Red"    
if(light=="Red"):
    print("Stop")
elif(light=="green"):
    print("Go")
elif(light=="yellow"):
    print("Look") 

print("End of Code")

num=5
if(num>3):
    print("greater than 3")
elif(num>2):
    print("greater than 2")  

#else: if everythin is false run this
light="blur"    
if(light=="Red"):
    print("Stop")
elif(light=="green"):
    print("Go")
elif(light=="yellow"):
    print("Look")  
else:
    print('Light is Broken') 
# spacing means indentation in prog it is similar as c,c++,java {} blocks
#if else
age =18
if(age>=18):
    print("You can Vote")
else:
    print("Cannot Vote")     

marks=90
if(marks>=90):
    grade="A"
elif(marks<90 and marks>=80):
    grade="B"
elif(marks<80 and marks>=70):
    grade="C"
elif(marks<70 ):
    grade="D"
else:
    grade="FAIL"

print("Marks: ",marks,"\n Grade: ",grade)    

#nested if
year=2024
if(year%100==0):
    if(year%400==0):
        print(year,"is leap year")
    else:
        print(year," not a leap year")
elif(year%4==0):
       print(year,"is leap year")
else:
    print(year," not a leap year ")                 

#q1>
num=int(input("Enter the number \n"))
if(num%2==0):
    print("Number is Even")
else:
    print("Number is odd")    

#q2>find the greatest of three number
n1=230
n2=900
n3=12
if(n1>n2):
    if(n1>n3):
        print(n1," is great")
    else:
        print(n3," is great")
elif(n2>n1):
    if(n2>n3):
        print(n2,"is great")
    else:
        print(n3," is great")
else:
    print(n3," is great")    

#q3> largest of four numbers
n4=530
if(n1>n2 and n1>n3 and n1>n4):
    print(n1," is great")
elif(n2>n3 and  n2>n4 and n2>n1):
    print(n2," is great")
elif(n3>n1 and n3>n2 and n3>n4):
    print(n3," is great")
else:
    print(n4," is great")          
    
    


