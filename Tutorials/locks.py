import threading
import time
amount=0
def deposit(depamt,dep_loc):
    global amount
    for i in range(depamt):
        dep_loc.acquire()
        amount+=1
        dep_loc.release()

def two_dep_thread(depamt):
    lock=threading.Lock()
    t1=threading.Thread(target=deposit,args=(depamt,lock))        
    t2=threading.Thread(target=deposit,args=(depamt,lock))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

two_dep_thread(1000000)
print("Balance amount",amount)
lock=threading.RLock()  #acquire multiple thred without release
print("print try:",lock.acquire())
print("print try:",lock.acquire())
print("print try:",lock.acquire())

# # error with lock  go to deadlock()
# lock=threading.Lock()  #acquire multiple thred without release
# print("print try:",lock.acquire())
# print("print try:",lock.acquire())
# print("print try:",lock.acquire())