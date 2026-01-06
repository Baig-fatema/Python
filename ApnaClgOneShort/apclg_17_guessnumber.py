import random
print("************** GUESS THE NUMBER *******************")
#using the random integer value function
rand=random.randint(1,100)
guess=0
while True:
    user=int(input("Enter Your Guess: "))
    if user==rand:
        print(" YOU WIN ! CORRECT GUESS")
        print("Total numbr of trial: ",guess)

        break
    elif user<rand:
        print("Your Number is less than the Actual Number")
        print("Enter the number between ",user," to 100")
        guess+=1
    elif user>rand:
        print("Your naumber is greater than the actual number")
        print("Enter the number between 1 to ",user)
        guess+=1


print("------------ GAME OVER ----------------")