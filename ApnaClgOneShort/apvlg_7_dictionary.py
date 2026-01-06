print("Dictionary in python")
print("it store data in key value pairs")
print("Dictionary is muatable in python")
dict={
    "name":"fatema",
    "price":345.67,
    "address":"khuldabad",
    "marks ":45,
    "isadult":True,
    "subjects ":["python","java","CPP"],
    "topics ":{"list","tuple","dictionary"},
    12:3454,
    78.90:45
}
print(dict)
print("Type: ",type(dict))

#dicitionaries are unordered
#dictionaries are mutable
#it dont allow duplicate keys

print(dict["name"])
print(dict["subjects "])
print(dict["isadult"])

#change the value
dict["name"]="amena"
print(dict["name"])

#adding new key value pair
dict["surname"]="baig"
print(dict)
#creating epmty dict
null_dict={}
null_dict["name"]="Oxford"

print("nested Dictionary: ")
Student={
    "name":"fatema",
    "Score":{
     "Python":89,
     "java":89,
     "Cpp":67,
     "rollno":129
    }
}
print(Student)
print(type(Student))
print("Values: ")
print(Student["Score"])
print(Student["Score"]["java"])

print("keys: ",dict.keys())

#typecasting keys into list or tuple

key_list=list(Student.keys())
print(key_list)

print("Total no of keys: ",len(dict))

print("no of keys: ",len(key_list))

print("Dictionary methods")

print(dict.values())  #print values of values

dict_val=list(Student.values())
print(dict_val)

print(".items()")

print("Return all the key value pairs of dictionary as tuple")
dict_tup=Student.items()
print(dict_tup)

print("get()")  #return key 

print(Student["name"]) #if misspelled the key name it give error
print(Student.get("name")) #if there is error in key name than it will print the none value

print("update()")

Student.update({"City":"delhi"}) #update the exisisting dictionary
print(Student)

print("Sets in python: ")
print("Set is Collection of the unordered items")
print("Each Element in the set must be unique and immutable")

#set
nums={1,2,3,4}  #set
tup=(1,2,34,5) #tuple
print(nums)
print("Type: ",type(nums))
print(tup,"Type: ",type(tup))
#we cant store list and dictionary in the set
#beacuase list and dictionary are mutable
#we can store the tuple in the list 

print("Creting the empty set")
print("we can add or remove element in the exisitng set: so it is mutable")
print("but we cant update the existing element of the set so element of the set are immutable")
collection=set() 
coll={}  #emopty dictionary
print("Set methods: ")
print("1. Add()")

collection.add(23)
collection.add(56)
print(collection)
(collection.remove(23))
print(collection)

collection.add((1,2,3,4)) #adding the tuple
collection.add("Fatema")
print(collection)
# collection.add([34,65,87]) error cant add list in set
print(collection)
print(len(collection))
print("Clear")
collection.clear()
print(collection)

info={"hello","apnaclg","world","coding","python"}
print(info)
print(type(info))
print(info.pop())

print("union method:")
set1={1,2,3}
set2={3,4,5}
uni=set1.union(set2)
print("Union:",uni)
print("Intersection method:")
interset=set1.intersection(set2)
print("Intersection: ",interset)

print("Question")
dict={
    "table":{"a peice of furniture","A table figure"},
    "cat":"an animal"

}
print(dict)
print(type(dict["table"]))
#set always return the len of the unique values only
sub={"python","java","c++","python","javascript","java","python","java","c++","c"}
classrooms=len(sub)
print("Classrooms: ",classrooms)
marks={}
m1=int(input("Enter Chemistry marks: "))
marks.update({"chem":m1})
m2=int(input("Enter physics marks:"))
marks.update({"physics":m2})
m3=int(input("enter Biology marks: "))
marks.update({"Biology":m3})
print(marks)

print("q.figure out how to store 9 and 9.0 in a set")
val={9,9.0} 
val={9,"9.0"}
print(val)
val={
    ("float",9.0),
    ("int",9)
}
print(val)
a=9
b=float(9.0)
print(b)
val={a,b}
print(val)







