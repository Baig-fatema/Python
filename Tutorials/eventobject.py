import threading
import time

event=threading.Event()
# print(dir(event))

event.set()
print(event.is_set())
event.wait()
print(event.is_set())

event.clear()
print(event.is_set())

meating=threading.Event()
def hold_meeting():
    meating.set()
    print("event is set the meeting began")
    time.sleep(6)

    print("the meeting is completef")
    meating.clear()
   
def enter_conference_room():
    time.sleep(1)
    meating.wait()
    while meating.is_set():
        print("Waiting for the meeting")
        time.sleep(0.5)
    print(" the  meeting is done")

t1=threading.Thread(target=hold_meeting)
t2=threading.Thread(target=enter_conference_room)

t1.start()
t2.start()
t1.join()
t2.join()
