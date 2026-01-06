#practice set 1
# problem 1
print("Twinkle Twinkle Little Star")
# install external module
import pyttsx3 as pyt
pyt.speak("Hello Fatema")
engine=pyt.init()
engine.say("Hello world")
engine.runAndWait()
import os

directory_path="/"
# list all 
list_dir=os.listdir(directory_path)
for l in list_dir:
    print(l)


# problem 5
