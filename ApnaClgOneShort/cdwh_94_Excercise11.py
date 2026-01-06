# import datetime
# import playsound from playsound
# now = datetime.datetime.now().time()
# formatted = f'{now.hour}:{now.minute}'

# print(now.strftime('%I:%M %p'))
# print(format(now, '%I:%M %p'))
# print(f'The time is {now:%I:%M %p}')
# if '03:53 PM' in f'{now.hour}:{now.minute}':
# playsound('C:\\Users\User1\Desktop\Hello World.wav')
# from playsound import playsound
# import time
# print("   DRINK WATER REMINDER IN PYTHON")
# i=5
# while i<=8:
#     time.sleep(3)
#     playSound("E:\\pythonprog\\ApnaClgOneShort\\name_ringtone.mp3",winsound.SND_FILENAME)
#     i=i+1

from Tkinter import *
import tkSnack
 
wind = Tk()
tkSnack.initializeSnack(wind)
 
snd = tkSnack.Sound()
snd.read('Music1.wav')
snd.play(blocking=1)    
