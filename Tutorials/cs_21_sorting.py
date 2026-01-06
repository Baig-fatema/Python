print("sorting list ,tuple,dictionaries: ")
lst=[23,5,4,1,23,2,9,4,6,7]
lst.sort()
print(lst)
print("sorting the tuple")
tup=(11,3,1,2,7,5,12)
print(tup)
tup=sorted(tup)
print(tup)  
dic={1:"fatema",3:"Amena",2:"Roman",0:"Rehan"}
print(dic)
dic=dict(sorted(dic))
print(dic)
print(dic.values())