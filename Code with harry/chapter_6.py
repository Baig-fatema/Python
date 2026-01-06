# wap to find greatest of 4 number entered by user
n1=int(input("Enter number:"))
n2=int(input("Enter number:"))
n3=int(input("Enter number:"))
n4=int(input("Enter number:"))

if(n1>n2 and n1>n3 and n1>n4):
    print("n1 is great")
elif(n2>n1 and n2>n3 and n2>n4):
    print("n2 is great")
elif(n3>n1 and n3>n2 and n3>n4):
    print("n3 is great")
else:
    print("n4 is great")           


m1=int(input("Enter marks 1:"))                 
m2=int(input("Enter marks 2:"))                 
m3=int(input("Enter marks 3:"))                 

total_per=((m1+m2+m3)/300) *100

if(total_per>=40 and m1>=33 and m2>=22 and m3>=33):
    print("You are pass")
else:
    print("Fail")


p1="Make a lot of money"
p2="buy now"
p3="click this"

message=input("Enter you comment: ")
p1=p1.upper()
p2=p2.upper()
p3=p3.upper()
message=message.upper()

if(p1 in message or p2 in message or p3 in message):
    print("This message is Spam")
else:
    print("This is not Spam")    

username=input("enter user name")
if(len(username)<10):
    print("less characters")
else:
    print("All is Well")

name="fatema"
all_name=["Amena","fatema","Roman","Sofiyan"]

if(name in all_name):
    print(f"{name} in Names list")
else:
    print(f"{name} Not in name list")   

marks=int(input("enter your marks: "))
if(marks>=90):
    print("EX")
elif(marks<90 and marks>=80):
    print("A")
elif(marks<80 and marks>=70):
    print("B")
elif(marks<70 and marks>=60):
    print("C")
elif(marks<60 and marks>=50):
    print("D")
elif(marks<50):
    print("F")

