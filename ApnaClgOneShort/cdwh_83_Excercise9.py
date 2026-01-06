# import the required module from text to speech conversion 
import win32com.client 
print("WAP in python to prononunce the list of names using the win32 API")
# Python program to convert 
# text to speech 
  
# Calling the Dispatch method of the module which  
# interact with Microsoft Speech SDK to speak 
# the given input from the keyboard 
  
speaker = win32com.client.Dispatch("SAPI.SpVoice") 
l=["fatema","harry" ,"Amena","Armisha"] 
for i in l: 
    speaker.Speak("Shout out to",i) 
    
  
# To stop the program press 
# CTRL + Z 