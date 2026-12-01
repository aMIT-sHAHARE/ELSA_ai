import pyttsx3

engine = pyttsx3.init("sapi5")

voices = engine.getProperty('voices')

for i, voice in enumerate(voices):
    print(i, voice.name)

engine.say("Hello I am Elsa")
engine.runAndWait()