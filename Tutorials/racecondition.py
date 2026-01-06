import threading
import time

# resource synchronization
amount=0
def deposit(dep_amt):
    global amount
    for i in range(dep_amt):
        amount+=1
def two_dep_thread(depamt):
    t1=threading.Thread(target=deposit,args=(depamt,))        
    t2=threading.Thread(target=deposit,args=(depamt,))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

two_dep_thread(10)
print("Balance amount",amount)