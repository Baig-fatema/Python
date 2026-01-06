import threading
from pprint import pprint
def new_func():
    pprint(threading.active_count())
    print()
    pprint(threading.enumerate()) #list of objects
    print()
    pprint(threading.current_thread())

new_func()

def func():
    print("Helllo from func")

# x=threading.Thread()  #new thred
# x.start()
x=threading.Thread(target=func)  #new thred
x.start()

import time
def functhred():
    time.sleep(2)
    print("this is message with time sleep")

y=threading.Thread(target=functhred,name="Rrand_name_threa")
y.start()

# z=threading.Thread(target=functhred)
# z.start()
# print("After thread sleep")

# join () synchronization
z=threading.Thread(target=functhred)
z.start()
z.join()
print("Synchronized thread")

