#Dictionary in python
# pair  of key value pairs

dict={"name":"Fatema",
      "id":123,
      "Add":"Khuldabad",
      "age":45,
      "Slary":445.6,
      "list":["dict","sets"]}
# tuples are immutable
#ditionaries are mutable like list
#we cant create the duplicate values

print(dict)
print(type(dict))

print("Name: ",dict["name"],"List: ",dict["list"]," AGe: ",dict["age"])
dict["name"]="Big amena"

# //null dictionary
null_dict={}
print("Null dICtionary: ",null_dict)

# //assiging value to dictionary
null_dict["name"]="Added Values"
print("dictionary: ",null_dict)

# 
Student1={
    "name":"FAtema",
    "Subjects ":
    {
     "phy":90,
     "chem ":98,
     "math":95
    }
}
print("Nested Calculations: ")
# print(Student1["Subjects"]["phy"],"    ")
# dictionary methods
# 1.dictkeys();
print(list(Student1.keys()))  #type cast dict to list

#length
print(len(Student1))
print(len(list(Student1.keys())))

# values:return collection of all the values in the dict
print(Student1.values())

#.items()
print(Student1.items())  #rety=urn the pairs

pairs=list(Student1.items())
print("Pairs: ",pairs)
# get()
print(Student1.get("name"))
gets=list(Student1.get("name"))
print("get: ",gets)

# update()

Student1.update={"city":"Delhi"}
print(Student1)




