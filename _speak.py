from gtts import gTTS
import pygame
import os
import time
import datetime

def speak(text):
    print(f"Elsa: {text}")
    # CHANGE THE TLD HERE:
    # 'co.in' -> Indian English (Current)
    # 'co.uk' -> British English (Very Sophisticated)
    # 'com'   -> American English
    # 'ca'    -> Canadian English
    
    # 1. Create the audio file using Google Voice (High Quality)
    tts = gTTS(text=text, lang='en', tld='ca',slow=False)
    filename = "temp_voice.mp3"
    tts.save(filename)

    # 2. Initialize Pygame mixer to play the sound
    pygame.mixer.init()
    pygame.mixer.init(frequency=25000)
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    # 3. Wait for the audio to finish playing
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    # 4. Clean up to prevent file errors
    pygame.mixer.music.unload()
    pygame.mixer.quit()
    
    # Optional: Delete file after speaking
    try:
        os.remove(filename)
    except:
        pass

def greetMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        msg = "good morning,sir."
    elif 12 <= hour < 18:
        msg = "good afternoon,sir."
    else:
        msg = "good evening,sir."
    
    speak(msg)
    speak("I am elsa")
    
    