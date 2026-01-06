#kry value pairs
dict={
    "name":"fatema",
    "Cgpa":9.2,
    "Age":20,
    "isAdult":True,
    "subjects":["java","python","C++"],#stroing list
    "opics":("sets","tupples") #storing tupple
    #but we cant use list as key we can use tuplle as key
}
print(dict)
print(type(dict))

#dict are unordered
#it is mutable
#duplicate keys is not allowed

print(dict["name"])
print(dict["Age"])
print(dict["subjects"])
print(dict["opics"])

dict["name"]="Amena"
print(dict["name"])

#adding new kwy
dict["surname"]="Baig"
print(dict)

#empty dict
null_dict={}
print(null_dict,type(null_dict))

null_dict["name"]="APCOLLEGE"

#nested dict

student={
    "name":"Fatema",
    "subjects":{
        "maths":20,
        "physics":30,
        "Science":40,
    },
    "age":20
}
print(student)
print(student["subjects"])
print(student["subjects"]["maths"])

#methods of dict
print(list(dict.keys()))

print(len(dict))

print(dict.values())

print(list(dict.values()))

print(dict.items()) #return pairs as tupple

print(dict.get("name"))
print(dict["name"])

print(dict.get("name2")) #it gived none if key not exist
# print(dict["name2"]) #it give error


newdict={
    "city":"Aurangabad",
    "name":"rehan"}

dict.update(newdict)

print(dict)





