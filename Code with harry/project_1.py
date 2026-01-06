print("--------------- SNAKE, WATER, GUN GAME ---------------")

print()
print("S. SNAKE")
print("W. WATER")
print("G. GUN")

import random
print()
comp=random.choice(['S','W','G'])
user=input("Enter your choice form S, W and G: ").upper()

if((user=="S" and comp=="W") or (user=="G" and comp=="S") or (user=="W" and comp=="G")):
    print("******* USER WINS! **********")
elif((comp=="S" and user=="W") or (comp=="G" and user=="S") or (comp=="W" and user=="G")):
    print("****** COMPUTER WINS ! *********")   
elif(user==comp):
    print("********* IT'S TIE! ********") 
else:
    print("INVALID INPUT!")        

print(f"You Choose : {"Snake" if user=="S" else "Water" if user=="W" else "Gun" if user=="G" else {user}}    Computer Choose : {"Snake" if comp=="S" else "Water" if comp=="W" else "Gun"}")