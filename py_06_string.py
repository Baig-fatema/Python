#string operation
str1="hello"
str2="world"
print(str1+str2)

print(len(str1))

finalstr=str1+" "+str2

print(finalstr,len(finalstr))

#indexing
print(finalstr[0])
print(finalstr[2])

# slicing

print(finalstr[1:4])
print(finalstr[:5])
print(finalstr[6:])

# negative index
print(finalstr[-3:-1])

print(finalstr.endswith("ld"))
print(finalstr.startswith("helo"))
s=finalstr.capitalize()
print(s)
s=finalstr.upper()
print(s)
s=s=finalstr.lower()
print(s)

print(finalstr.__contains__("world"))
print(finalstr.find("world"))
s=finalstr.replace('w','t')
print(s)

print(finalstr.count('l'))


