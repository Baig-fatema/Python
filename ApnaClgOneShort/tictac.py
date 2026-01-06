print("       ********** TIC TAC TOE GAME ***********************          ")
print("       USER 1 : X                 USER 2: O")
print("\n")
def print_board(list):
    for i in list:
       if(i!=4 and i!=7):
          print(i,"  |",end="")
       else:
           print()
           print("____|____|____|")
           print(i,"  |",end="")
    print("\n____|____|____|")  
def isoccupied(list,ind):
    if list[ind]=='X' or list[ind]=='O':
        return True
    return False
list=[1,2,3,4,5,6,7,8,9]
print_board(list)
u1=0
u2=0
list1=list
chances=len(list)
for i in list1:
    if(i%2!=0):
        print("--- TURN  USER 1  ---")
        user1=int(input("enter your choice: "))
        user1-=1
        if(user1>=0 and user1<9):
            if(isoccupied(list,user1)):
                while True:
                    print("Place in already Ocuupied User 1!")
                    user1=int(input("please re enter your choice:  "))
                    if(isoccupied(list,user1)==False):
                        break
            else:
                list[user1]='X'
                u1+=1
                print_board(list)
        else:
            print("Invalid choice enter number between 1 to 9: ")
            chances+=1
    else:
        print("--- TURN  USER 2  ---")
        user2=int(input("enter your choice: "))
        user2-=1
        if(user2>=0 and user2<9):
            if(isoccupied(list,user2)):
                while True:
                    print("Place in already Ocuupied User 2!")
                    user2=int(input("please re enter your choice:  "))
                    if(isoccupied(list,user2)==False):
                        break
            else:
                list[user2]='O'
                u2+=1
                print_board(list)
        else:
            print("Invalid choice enter number between 1 to 9: ")
            chances+=1
   
         


