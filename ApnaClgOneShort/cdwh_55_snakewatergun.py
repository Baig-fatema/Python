import random
print("     ********* SNAKE WATER AND GUN ******************   ")
print("   1.snake        2.Water        3.Gun    0.Quit")
#print(computer)
userwin=0
compwin=0
while True:
    user=int(input("Enter 1 for Snake 2 for Water 3 for Gun  0 for quit  : "))
    computer=random.randint(1,3)
    if(user==0):
        break
    if((computer==1 and user==2) or (computer==2 and user==3) or(computer==3 and user==1)):
        print(f" Computer: Snake ") if computer==1 else print("Computer: Water") if computer==2 else print("Computer: Gun")
        print(f" User: Snake ") if user==1 else print("User: Water") if user==2 else print("User: Gun")
        print(" COMPUTER WIN 1 POINT !")
        compwin+=1
    elif((user==1 and computer==2) or (user==2 and computer==3) or (user==3 and computer==1)):
        print(f" Computer: Snake ") if computer==1 else print("Computer: Water") if computer==2 else print("Computer: Gun")
        print(f" User: Snake ") if user==1 else print("User: Water") if user==2 else print("User: Gun")
        print("USER WIN 1 POINT")
        userwin+=1
    elif(user==computer):
        print(f" Computer: Snake ") if computer==1 else print("Computer: Water") if computer==2 else print("Computer: Gun")
        print(f" User: Snake ") if user==1 else print("User: Water") if user==2 else print("User: Gun")
        print("  DRAW ....!") 
    else:
        print("     INVALID CHOICE......")     
print("    *************** FINAL RESULT **************")          
if userwin==compwin:
    print(f"   MATCH DRAW   user={userwin}  computer{compwin}")
elif userwin>compwin:
    print(f" USER WIN    user={userwin}   computer={compwin}")
elif  compwin>userwin:
    print(f" COMPUTER WIN!       user={userwin}   computer={compwin}")    
