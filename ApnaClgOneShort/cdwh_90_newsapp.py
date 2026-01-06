import requests
print("Excersice 10: NEWS APP IN PYTHON.")
query=input("what type of news are you interested in?")
url=f'https://newsapi.org/v2/everything?q={query}&from=2024-04-22&sortBy=publishedAt&apiKey=0750174ea5854cdf97bdd0fc17fd284b'
response=requests.get(url)
print("status:",response.status_code)  #if 200 means successfully connected to the aPI
#print(response.json())  #printing the Json()
#print(response.json()['articles'])
print("   ---------- CURRENT ------------------")
l=response.json()['articles']
for i in l:
    print("_________________________________________________________________________________________________________")
    print("TITLE:",end="")
    print(i['title'])
    print(" -- AUTHOR: ",i['author'])
    print(" DESCRIPTION: ")
    print(i['description'])
    print("PUBLISHED AT: ",i['publishedAt'])
    print("_________________________________________________________________________________________________________")
