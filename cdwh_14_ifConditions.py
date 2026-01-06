#conditional statements int he python
#you must have to indentation in python
#indentation is work as a block
a=int(input("enter the number"))
aactualPrize=90
budg=50
print("Your age is: ",a)
if(a>=18):
    print("You can drive")
else:
    print("you cannot driver")
print("end of the if else")    
#conditional operators in python
print(a<=18)
print(a>=18)
print(a==18)
print(a!=18)
print(a<18)
print(a>18)

#Elif()
budg=200
#Elif condotion in the python
if(budg-aactualPrize):
    print("Alexa na d me  Add one kg apple to the cart")
elif(budg-aactualPrize>70):
    print("it is only you can add")
else:
    print("Alexa donot ass applets to the Cart")

num=int((input("enter the number")))
if(num>1):
    print("Number is positive")
elif(num<1):
    print("Number is negetive")
elif(num==999):
    print(":number is 9999")    
else:
    print("Number is zero")    

#leap yera usin elif in python
    yr=2024
    if(yr%100==0):
        if(yr%400==0):
            print("Year is the Leap yer")
        else:
            print("Year is not a leap year")        
    elif(yr%4==0):
        print("Year is leap yera")
    else:
        print("year is not a leap year")    
print(yr)