import multiprocessing
import multiprocessing.process
import requests
def downloadFile(url,name):
    print("started downloading file",name)
    response=requests.get(url)
    open(f"files/file{name}.jpg","wb").write(response.content)
    print("finish downloading file",name)

url="https://picsum.photos/2000/3000"
pros=[]
# without multi processing 
# for i in range(5):
#     downloadFile(url,i)

if __name__=="__main__":
#using multiprocessing
    for i in range(10):
        p=multiprocessing.Process(target=downloadFile,args=[url,i])
        p.start()
        pros.append(p)

for i in pros:
    print(i)