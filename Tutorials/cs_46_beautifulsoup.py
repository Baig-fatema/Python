# print("Beautifull soup")
# print("Used for the web scrapbing")
from bs4 import BeautifulSoup
import requests

with open('bshtmldemo.html') as html_file:
    soup=BeautifulSoup(html_file,'lxml')

# print(soup)    
# print(soup.prettify())    

match=soup.title.text
print(match)

h1=soup.h1.text
print(h1)
f=soup.find('div',class_='article1')
print(f)

pra=f.p.text
print(pra)

print(soup.head.title.text)
