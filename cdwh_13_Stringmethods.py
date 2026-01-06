#Strings methods in java
#immutability of strings in java
a="harry!"
print(a) #string s are immutable in python
a=a.upper()
print(a)
print((a.lower()))
#rstrip :it skip the tralling marks in thr string like !
print(a.rstrip("!"))
#but it not skip the initial marks
b="^^^^^^^^ FAtema baig !!!!!!!!"
print(b)
print(b.rstrip("^"))  #not skip the initial "^"
print(b.rstrip("!"))   #it will work

#Replace
print(a.replace("HARRY","Jhon"))

#split
print(b.split(" ")) #spliting the string by space
#captilized
c='''this is the heading of block  
this is my block in pytthon''' #it only turns the first char of sentece in the uppercase
print(c.capitalize()) 
#center :it align the string to the center as per the parameter give
d="this is the non centerd string "
print(d.center(30))
print(len(d))

#count the occurence of things
print(d.count("t")) #count the occurence of the "t" in the string

#ends with
print(d.endswith("string ")) #return true or false

str1="Welcome to Console !!!"
print(str1.endswith("to",4,10))
#find
str="He's name is Den. He is an honest man."
print(str.find("is")) #return the first occurence of char
#index method
print(str.index("is"))

#isalnum :is the string is alphnumeric or not reutru true or false
islm="WelcomeToTheConsole"
print(islm.isalnum())
#isalpha:only the charaters are allowed
ialp="AtoCapital00045"
print(ialp.isalpha())
print(ialp.isalnum())

#islower:all the characters is lower or not
print(str1.islower())

#ispritiable:if all ther characters is printable then it return true else false
print(islm.isprintable())

#non printable char like "\n" then its return flase because \n is not a printable char

#isSpace() :it return true if string contains all white spaces otherwise it return the fale
space="         "
print(space.isspace())
print(str.isspace())

#isTitle :it returns true if and only if all the first letter of the wors in the string is starts with the capital letters
#else flase
tit="Whole Day night "
print(tit.istitle())

#isupper
#startswith
print(tit.startswith("Whole"))

#swapcase:conert upper into lower and lower case into the upper case
print(tit.swapcase())

#titile :convert the string into title means conver each first leeter of the
#wor dinto the capital
print(tit.title())


