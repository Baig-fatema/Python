import re
import csv
print("Regular Expression in python: ")
print("Used with the string")
tex='''abcdefghijklmnopqrstuvwxyz
ABCDEFGHIJKLMNOPQRSTUVWXYZ
1234567890
. > < ^ { } ( [ ]) \ 
321-1234-134
567.5555.134
Mr Schafer
Mr Smith
Ms Davis
Mrs. Robinson
Mr . T
'''

print("\ttab")
print(r"\tTab")  

pattern=re.compile(r'abc')
matches=pattern.finditer(tex)
for match in matches:
    print(match)

print(tex[0:3])    
dot=re.compile(r".")
matches=list(dot.findall(tex))
for match in matches:
    print(match)


d=re.compile(r'\d')
matches=list(d.findall(tex)  )
print(matches)  

w=re.compile(r'\w')
matches=list(w.findall(tex)  )   #llowercase 
print(matches)  
print("Non Alphabets: ")
W=re.compile(r'\W')
matches=list(W.findall(tex)  )
print(matches)  
print()
print("white Spaces")
s=re.compile(r'\s')
matches=list(s.findall(tex)  )
print(matches) 
print()
print("White Spaces Tabs New Line")

S=re.compile(r'\S')
matches=list(S.findall(tex)  )
print(matches)   
print("\n word boundary")

b=re.compile(r'\b')
matches=list(b.findall(tex)  )
print(matches) 

print("\nNot a word boundary")

B=re.compile(r'\BMr')
matches=list(B.findall(tex)  )
print(matches) 

print("^ Begining of the String: ")
big=re.compile(r'^abc')
matches=list(big.findall(tex)  )
print(matches)   

print("$ Ending of the String")
end=re.compile(r'$T')
matches=list(end.findall(tex)  )
print(matches)  

print("$ pattern of the String")
pat=re.compile(r'\d\d\d.\d\d\d\d.\d\d\d')
matches=list(pat.findall(tex))
print(matches)  

print("parsing dates from the Peoples.csv using the RE")
with open('people-100.csv','r') as file:
    data=file.read()
    pat=re.compile(r'\d\d.\d\d.\d\d\d\d')
    matches=list(pat.findall(data))
    print(matches)

print("Parsing the Email from csv")
with open('people-100.csv','r') as file:
    data=file.read()
    pat=re.compile(r'[a-z]+@example.org,')
    matches=list(pat.findall(data))
    print(matches)

print("Writing the re for email indentification")
print()
emails='''
CoreyMSChefr@gmail.com
corey.schafer@university.edu
corey-321-scahfer@my-work.net
'''
pat=re.compile(r'[a-zA-Z0-9.-]+@[a-zA-Z-]+\.+\w{3}')
matches=list(pat.findall(emails))
print(matches)

print("find the Domain Names for all the urls")
urls='''
https://www.google.com
http://coreyschafer.com
https://youtube.com
https://www.nasa.com
'''

pat=re.compile(r'[a-z]+\.+\w{3}+\s')
matches=list(pat.findall(urls))
print(matches)

print("Match method")
pat=re.compile(r'\s')   #only match the begining
#pat=re.compile(r'nasa')   #only match the begining  return none
matches=(pat.match(urls))
print(matches)

print("Search method")
pat=re.compile(r'as')
matches=(pat.search(urls))
print(matches)

print("ignoring the case")
pat=re.compile(r'NASA',re.IGNORECASE)
matches=(pat.search(urls))
print(matches)
