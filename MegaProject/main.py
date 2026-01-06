import speech_recognition as sr
import webbrowser
import pyttsx3
import music
recognizer=sr.Recognizer()
engine=pyttsx3.init()

def Speak(text):
    engine.say(text)
    engine.runAndWait()
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower(): 
        webbrowser.open("https://facebook.com")   
    elif "open amazon" in c.lower(): 
        webbrowser.open("https://amazon.com")  
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif c.lowe().startswith("play"):
        song=c.lower().split(" ")[1]
        link= music.music[song]
        webbrowser.open(link)
if __name__=="__main__":
    Speak("Initializing Jarvis...")
    # listen for the word arvis
    while True:
             
        #recoginizing speech using sphinex
        print("Recognizing...")
        try:
            r=sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening....")
                audio=r.listen(source,timeout=2,phrase_time_limit=1)

            word=r.recognize_google(audio)
            if(word.lower() =="jarvis"):
                Speak("Ya")
                #listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...") 
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    processCommand(command)
        except Exception as e:
            print("Error{0}.".format(e))       