# strings in python
name ="Fatema"  #string
friend="Rohan"
f2='Lovish'
# all above are strings in python
print("Hello"+name)
apple ="he wants to eat an \"apple\" doest it ture? "  # escape sequence in python
print(apple)
#enclosing in the single quote you dont need to give escape sequence
str='this is the "String " without using any "escape" sequence'
print(str)
#eol :end of Line
# s='i am fatema baig i want 
# to eat the mango can you please give me that'
# the above line give error :String literal is unterminatedPylance
#to solve this use tripple double or single quote
#  multiline string
s='''this is the string   
written within the tripple
single quote with\n moving to the new line'''
print(s)

#indexing in python
print(name[0]+"    "+name[1]+"    "+name[2]+"   "+name[3]+"   "+name[4]+"   "+name[5])
#but if you did following than it give you the index error
#print("   "+name[6])  #error: string index out of range

# looping throug the sting
print("LEts Use a For Loop: \n")
for ch in apple:
     print(ch)   #print all the charactrs of apple string

#python doesnot contains {} it follows the indentation
     
print("String Methods in Python")
print("string Silicing in python ")

name2="Harry,Shubam,Rohan,Lovish,Fatema,Amena"
print(name2[0:5]) #slice
print("Lenght : ",len(name2))

mn="mango"
print("Mango len",len(mn))
print("First four chars: "+mn[:4])
print(mn[:5])
print(mn[0:])
#negetive silicing
print("Negetive Silcing: ")
print(mn[-5])
print(mn[0: -3])
print(mn[0: -5])
print(mn[-1:len(mn)-3])
#  quick quiz
na="harry"
print(na[-4:-2])


