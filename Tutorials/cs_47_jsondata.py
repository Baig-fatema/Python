import json

people_String='''{
"people":[
{
"name":"fatema baig",
"phone":"9421790932",
"emails":["mirzafatmabaig1012@gamil.com","irzaafzal67@gmail.com"],
"has_licence":false
}
,
{
"name":"A mena baig",
"phone":"942189932",
"emails":["mirzaAmenabaig1012@gamil.com","irzsofiyal67@gmail.com"],
"has_licence":true
}
]
}
'''
# data=json.loads(people_String)
# print(data)
# print(type(data))

# print(type(data["people"]))

# print()
# for i in data["people"]:
#     print(i['name'])
#     print(i["phone"])

# for p in data["people"]:
#     del p["phone"]  #deleting the phone number key

# newstr=json.dumps(data,indent=2,sort_keys=True)
# print(newstr)

with open("sample.json") as f:
    data=json.load(f)

for state in data['states']:
    print(state["code"])
    print(state["name"])

with open('newstates.json','w') as f:
    json.dump(fp=f,obj=data,indent=2)