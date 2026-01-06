import datetime
print("Fstrings")
first="Fatema"
lname="Baig"

sentence='My name is {} {}'.format(first,lname)
print(sentence)

sentence=f"My name is {first} {lname}"
print(sentence)

print(f"My name is {first.upper()} {lname.upper()}")
person={"name":"jhon" , "age":19}
print(f"My name is {person["name"]} and my age is {person["age"]}")

calculation=f"4 time 11 equals to {4*11}"

print(calculation)

for n in range(1,10):
    sen=f"The value is {n}"
    print(sen)

pi=3.1427893
print(f'pi is equal to {pi}')
print("Date: ")
birthday=datetime.date(2005,5,2)
print(f'my Birth Date: {birthday}')
print(f'my birth date: {birthday:%B %d, %Y}')
