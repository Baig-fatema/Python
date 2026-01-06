
# string is data type store a sequence of character.
#Basic Operations
#concatination
#"hello"+"world" ---> "helloworld"
#lenght of str len(str)
#3 methods to create a string
str="this is a string"
str1='fatema baig'
str2='''this
is 
third 
string'''

#Escape sequence
print(str)
print(str1)
print(str2)

apclg="this is the apna clgs's tutorial "
print(apclg)
name='this is "fatema" here'
print(name)
print("String length: ",len(name))
print("concate: "+name+"Aurangabad")
surname=" Mirza"
le=len(surname)
print("Surname len: ",le)
print("Full name: ",str1+surname,"\n")
# indexing

str="Apna_clg"
print("Indexing: \n")
print(str[0],"  ",str[1],"  ",str[2],"  ",str[3],"  ",str[4]," ",str[5],"  ",str[6]," ",str[7])
# string are immuatable in python
# str[2]="fa"
# print(str)
# error TypeError: 'str' object does not support item assignment

# slicing in python
print(str[0:5]," slicing")
print(str[2:6])
print(str[:5])  #from 5 to last
print(str[0:])  # from 0 t0 last
print(str[5:len(str)])

#negetive indexing in python

fr="Apple"
print(fr)
print(fr[-1:-4]) #start from end
print(fr[-4:-3])

#string functions
#endswith
str="Fatema is great girl."
print(str)
print(str.endswith("l."))
print(str.endswith("gh"))

#capatilize
str=str.capitalize() 
print(str)
print(fr.capitalize())

#replace
print(str.replace("g","b"))
str=str.replace("Fatema","Amena")
print(str)
#find
print(str.find("is"))
print(str.find("F")) 
print(str.find("A"))
# give -1 if not found

#count :
cou=str.count("a")
print(cou)
print(str.count("s"))

# q1
firstname=input("Enter Your name \n")
print("Name: ",firstname,"\n lenght: ",len(firstname))

#q2>
str="this$string$contain$at the string $"
print(str.count("$"))






