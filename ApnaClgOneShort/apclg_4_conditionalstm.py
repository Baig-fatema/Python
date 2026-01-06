print("Conditional Statements in python")
light=input("Enter the light color ")
if(light=="red"):
    print("Stop")
elif(light=="yellow"):
    print("Look")
elif(light=="green"):
    print("Go")
else:
    print("Light is borken")      

marks=int(input("Enter Marks: "))
if(marks>=90):
    print("A")
elif(marks>=80 and marks<90):
    print("B")
elif(marks>=70 and marks<80):
    print("C")
else:
    print("Fail")            


print("question")
A=int(input("A: "))
G=input("F/M: ")
if((A==1 or A==2) and G=="M"):
    print("Fees is 100")
elif(A==3 or A==4 or G=="F"):
    print("Fees is 200")
elif(A==5 and G=="M"):
    print("Fees is 300")
else:
    print("no Fees")            

print("Sigle line Conditional statement: turnary operator")
food=input("Food: ")
eat="yes" if food=="cake" else "no"
print("is Cake: ",eat)    

print("2nd way of Turnary operator")
print("Sweeet ") if food=="Glabi" or food=="cake" else print("Not Sweet")

print("clever if")

age=int(input("Enter Age: "))
vote=("yes","no") [age>=18]
print("Vote: ",vote)

sal=float(input("Salary: "))
tax=sal*(0.1, 0.2) [sal>=5000]
print("Tax: ",tax)