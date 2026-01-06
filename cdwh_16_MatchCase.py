#match case Statement in python
#it is new feature in python version 3.10
import os
print("Python Version")
os.system("Python --version") #current python statement

#match case statement similar as match case statement

ch=str(input("enter the Alphabet\n"))
match ch:
    case 'a':
        print("Vowel  "+ch)
    case  'e':
        print("Vowel "+ch)
    case  'i':
        print("Vowel "+ch)       
    case  'o':
        print("Vowel "+ch)   
    case  'u':
        print("Vowel "+ch)
    case _:  #default case
        print("Not a Vowel "+ch)         

x=int(input("Enter the Number\n"))
match(x):
    case 1:
        print("ONE")
    case 2:
        print("Two")   
    case 3:
        print("Three")
    case 4:
        print("Four")
    case _:
        print("Not Lies between 1 - 4")             
       
s=int(input("Enter the number \n"))
match(s):
    case 0:
        print("Zero")
    case 4:
        print("Case is 4") 
    case _ if s!=90:
        print(s," is not 90")
    case _ if s!=80:
        print(s,"  is not 80")
    case _:
        print(s)                      
