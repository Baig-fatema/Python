import multiprocessing
import requests
#process are havy weight 
#process share multiple cpu among multiple process
print("Multiprocessing in python")
def downloadfile(url,name):
    response=requests.get(url)
    open(f"images/img{name}.jpg","wb").write(response.content)    
    print("finish downloading ",name)
#random image generator
pros=[]
url="https://source.unsplash.com/random/300x200"
for i in range(1,5):
    # downloadfile(url,i)
    #multiprocessin
    p=multiprocessing.Process(target=downloadfile,args=[url,i])
    p.start()
    pros.append(p)