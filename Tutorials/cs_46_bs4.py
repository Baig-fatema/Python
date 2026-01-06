from bs4 import BeautifulSoup
import requests

source=requests.get('https://www.google.com/').text

# print(source)
soup=BeautifulSoup(source,'lxml')
print(soup.prettify())
print(soup.title.text)
print(soup.a.find(class_="gb4"))
for i in soup.find_all(class_="gb1"):
    print(i.text)
imgsrc=soup.find('img',id="hplogo")    
print(imgsrc)

bs=soup.find_all('a',class_="gb4")
for i in bs:
    print(i)
    print()