# import requests
# print("Request module in python: ")
# req=requests.get("https://www.google.com")  #get request return the html 
# print(req.text)
import requests
print("get Request: ")
# res=requests.get("https://www.google.com")
# print(res.text)
# print("post request")
url="https://jsonplaceholder.typtcode.com/posts"

data={
    "title":"Fatema",
    "body":"bar",
    "userId":1
}
headers={
    'Content-type':'application/json;charset_UTF_8'
}
response=requests.post(url,headers=headers,json=data)
print(response)