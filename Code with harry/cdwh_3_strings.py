a='fatema'
print(type(a))
name="Baig Fatema begum"
poem='''
Twnikle
Twinkle 
Little 
star'''
print(name)
print(poem)
# strings are immutable in python

# string slice
f_name="Baig Fatema Begum"
surname=f_name[0:5]
print(surname)
print("last name: ",f_name[-len(f_name)-1:-(len(f_name)-5)])

# skipping chars
word="Amazing"
print(word[1:7:3])
word="0123456789"
print(word[2:9:2])

# String functions
print(len(word))
print(word.endswith("9"))
print(word.startswith("1"))
name="Harry"
print(name.startswith("h"))  #false case sensitive

print(name.capitalize())
print(name.upper())
print(name.lower())
headline="good morning every one"
print(headline.title())
print(headline.replace("o","a"))
lstr=headline.split(" ")
print(lstr)
# Escape sequence char

# \n new line
# \t tab

escp_str="My name is \"Fatema\" \n and i am good girl"
print(escp_str)