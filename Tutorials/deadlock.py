import threading
import time
# dead lock i >mutual exclusion (same resource required and only one can access it at a time)
# ii> (hold and wait)
# iii> (no pmtion all wait for each other)
# iv> circular wait

data_one=1

data_two=2
def my_progress(lock_one,lock_two):
    global data_one
    global data_two
    lock_one.acquire()
    print(threading.current_thread().name," increamenting data one")
    data_one+=1
    time.sleep(1)

    lock_two.acquire()
    print(threading.current_thread().name," increamenting data two")
    data_two+=1
    time.sleep(1)

    lock_one.release()
    lock_two.release()

lock_one=threading.Lock()

lock_two=threading.Lock()
t1=threading.Thread(target=my_progress,args=(lock_one,lock_two))
t2=threading.Thread(target=my_progress,args=(lock_one,lock_two))

t1.start()
t2.start()
t1.join()
t2.join()


