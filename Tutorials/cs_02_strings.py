print("Hello World")
message="my name is \"Fatema's\""
print(message)
singlwquote='bobby\'s world'
print(singlwquote)
tripplequote="""my name 
is fatema 
my father's name is 
afzal baig"""
print(tripplequote)
print(len(tripplequote))
print(message)
print(message[0])
print(message[len(message)-1])
print(message[0:8])  #slicing
print(message[:5])
print(message[6:])
print("String methods: ")
message="Hello world"
print(message.lower())
print(message.upper())
print(message.count("l"))
print(message.find("w"))
print(message.find("Universe"))
message=(message.replace("world","fatema"))
print(message)
greeting="Hello"
name="Michal"
greeting=greeting+" "+name
print(greeting)
form='{},{}. Welcome!'.format(greeting,name)
print(form)
fstring=f'{greeting.upper()},{name.upper()}. Welcome!'
print(fstring)

print(dir(message))
print(message.swapcase())
print(message.startswith('Hello'))
print(message.endswith("."))
print(message.isalnum())
print(message.isalpha())
print(message.isascii())




