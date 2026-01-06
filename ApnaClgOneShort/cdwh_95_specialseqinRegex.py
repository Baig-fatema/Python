import re
print("special Sequences in the Regx")
a="harry1 potter2 @#$  34 "
match=re.search(r'\Ahar',a) #string start with har
print(match)
match=re.search(r'\By',a) #string end with y
print(match)
match=re.findall(r'\d',a) #find decimal 
print(match)
match=re.findall(r'\D',a) #find nondecimal 
print(match)
match=re.findall(r'\s',a) #find white space 
print(match)
match=re.findall(r'\S',a) #find non white space 
print(match)
match=re.findall(r'\w',a) #find alphanumeric  
print(match)
match=re.findall(r'\W',a) #find nonalphanumeric  
print(match)

print("sets in REgex")
a="charlie and chocolate factory 1 2 6 HELLO FATEMA"
print("[atx]")
match=re.findall("[atx]",a)
print(match)
print("[a-t]")  #with a and t
match=re.findall("[a-t]",a)
print(match)
print("^atx")
match=re.findall("[^atx]",a)  #withput a t x
print(match)
print("[0123]")
match=re.findall("[0123]",a)  #find number from 0 1 2 3
print(match)
b="123jhon#@$^6789"
print("[0-9]")
match=re.findall("[0-9]",b)  #find number from 0 1 2 3
print(match)
print("[0-7][0-9]")
match=re.findall("[0-7][0-9]",b)  
print(match)
print("[a-zA-Z]")
match=re.findall("[a-zA-Z]",a)  
print(match)
print("[+]")
match=re.findall("[$]",b)  #meta char
print(match)

print("function in Regex: ")
s="""John has scored 89 marks
Lisa has scored 90 marks
David has scored 70 marks"""
print("re.findall()") #list return
print(re.findall("\d+",s))
print(re.findall("[A-Z][a-z]+",s))
print("re.compile()") #regex are compiled in pattern
p=re.compile("[a-d]")
print(re.findall(p,s))
p=re.compile("[\d+]")
print(re.findall(p,s))
print("re.split()") #split the strin with the pattern
print(re.split("\d+",s))
print(re.split("\s+",s))
print("re.sub()") #replace the char (pattern,whatto replace,from where)
#replace spaces white "" $ or \n
print(re.sub("\s+","",s))
print(re.sub("\s+","$",s))
print(re.sub("\s+","\\n",s))
print("re.subn()") #return the tuple of total ni.of replacemen 
print(re.subn("\s+","#",s))
print("re.escape()") #used to find the meta chars
print(re.escape(s))  
print("re.search()")  #either returns none or return the regex only first match
print(re.search("\d+",s))

print("MATCH OBJECT FUNCTION IN REGEX")
a="Jhons has scored 98 marks"
match=re.search("\d+",a)
print(match)
print(match.re) #re.compile('\\d+')
print(match.string) #Jhons has scored 98 marks
print(match.start())
print(match.end())
print(match.span())
print(match.group())

print("PHONE NUMBER AND EMAIL VERIFACTION USING REGEX")
phone="222-444-8787"

if re.search("\d{3}-\d{3}-\d{4}",phone):
    print(f"{phone} is the verified number")
else:
     print(f"{phone} is the unverified number")  

email="fatemabaig1012@gmail.com jhon@com  david.989@yahoo.com"
print(re.findall("[\w._%]{0-20}@[\w-].[A-Za-z]{2,3}",email)) 
    
