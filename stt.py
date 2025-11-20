from tkinter import *
import speech_recognition as sr
r = sr.Recognizer()# initialized recogniser or created 
with sr.Microphone() as source:
    print("Start speaking:")
    audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
    except:
        text = "Sorry,could not understand you. Try again!"
    print(text)