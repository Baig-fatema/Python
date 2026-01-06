import threading
import time
import random


conobj=threading.Condition()
container=[]

counter=1
more_to_come=True

def Produce():
    global container
    global counter
    global more_to_come

    for i in range(5):
        time.sleep(random.randrange(2,5))
        conobj.acquire()

        item="Save item: "+str(counter)
        container.append(item)

        counter+=1
        print("Waiting")  
        conobj.notify_all()

        conobj.release()
        more_to_come=False

def consume():
    global more_to_come

    while(more_to_come):
        conobj.acquire()
        conobj.wait()

        time.sleep(random.random())
        print(threading.current_thread().name," Acquire: ",container[-1])

        conobj.release()


t1=threading.Thread(target=Produce)
t2=threading.Thread(target=consume)
t3=threading.Thread(target=consume)
t4=threading.Thread(target=consume)
threads=[t1,t2,t3,t4]
for t in threads:
    t.start()
    t.join()