#conditonal statement

age=20
if(age>=18):
    print("vote")
elif(age>=21):
    print("can Marry")
else:
    print("Not eligible")       


 #turnary operator
food="cake"
eat="yes" if food=="cake" else "no"
print(eat)


print("sweat") if food=="cake" or food =="jalebi" else print("not sweat") 

# clever if

vote=("yes","no") [age>=18]

print(vote)

sal=20000
tax=sal*(0.1,0.2) [sal>=50000]

print(tax)