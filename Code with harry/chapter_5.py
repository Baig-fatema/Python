dict={
    "Madad":"Help",
    "Kutta":"DOg",
    "Billi":"Cat"
}
print(dict)

word=input("Enter word to know : ")
print(dict.get(word))

set1=set()
num=input("Number: ")
set1.add(int(num))
num=input("Number: ")
set1.add(int(num))
num=input("Number: ")
set1.add(int(num))
num=input("Number: ")
set1.add(int(num))

print(set1)

s=set()
s.add(20)
s.add("20")
s.add(20.0) # python check just numeric value it doesnot check there datatypes
print(len(s))  # 2
print(s)


dict={}
name=input("enter Name: ")
lang=input("enter favorite  Language: ")
dict.update({name:lang})
name=input("enter Name: ")
lang=input("enter favorite  Language: ")
dict.update({name:lang})
name=input("enter Name: ")
lang=input("enter favorite  Language: ")
dict.update({name:lang})

print(dict)

# cant add list in a set it is a unhashable data type
