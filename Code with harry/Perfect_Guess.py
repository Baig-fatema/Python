import random
print("***************** PERFECT GUESS GAME ***************")

rand=random.randint(1,101)
user=int(input("Guess tha Number : enter any number from 1 to 100 : "))

count=1

while(True):
    if(user==rand):
        print(f"Great! you Guess number {rand} in {count} guesses")
        break
    elif(rand<user):
        print(f"{user} is greater than guess. enter between 1 to {user}")
        user=int(input("Guess tha Number : enter any number from 1 to 100 : "))
        count+=1
    elif(rand>user):
        print(f"{user} is less than actual guess. enter from {user} to 100")
        user=int(input("Guess tha Number : enter any number from 1 to 100 : "))
        count+=1
    else:
        print("Invalid Input. Fail")
        break
