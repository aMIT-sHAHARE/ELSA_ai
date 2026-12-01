from _speak import speak
from _listen import listen
from list_for_communication import contacts ,groups
from urllib.parse import urlencode
import requests
import webbrowser
import pywhatkit
import random
import time
import os
import pyautogui


def weather():
    speak("Let me check the weather for you")

    city="Delhi"
    api_key="5e6f2384ae070433cea76402d9b7194a"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    data=requests.get(url).json()


    temp=data["main"]["temp"]
    desc=data["weather"][0]["description"]
    
    speak(f"It's currently {temp} degrees Celsius with {desc} in {city}")



def google():
    speak("sir should i open chrome instead of google!")

    task = listen().lower().strip()

    if not task:
        time.sleep(1)
        task = listen().lower().strip()

    time.sleep(1)   # give user time to speak

    if "yes" in task or "open" in task or "open chrome" in task:
        # url="https://www.google.com"
        # webbrowser.open(url)
        speak("Opening chrome")
        os.system("start chrome")

        speak("Here you go sir")

    else:
        speak("what should I search for you?")
        search_query = listen().lower().strip()

        if search_query:
            params={"q":search_query}
            url="https://www.google.com/search?"+urlencode(params)

            speak(f"searching for {search_query}")
            webbrowser.open(url)
            speak("Here is what I found")


def youtube():
    # print("DEBUG 1 - before asking")

    speak("Do you wanna just open YouTube?")
    task = listen().lower().strip()

    if not task:
        time.sleep(1)
        task = listen().lower().strip()

    time.sleep(1)   # give user time to speak

    # print("DEBUG 2 - after listen")
    # print("TASK:", task)

    if "yes" in task or "open" in task or "open youtube" in task:
        url = "https://www.youtube.com"
        webbrowser.open(url)
        speak("YouTube is now open")

    else:
        speak("What should I play on YouTube?")
        video_query= listen().lower().strip()
        time.sleep(1)   # give user time to speak

        if video_query:
            # params = {"search_query": video_query}
            # url = "https://www.youtube.com/results?" + urlencode(params)

            speak(f"Playing {video_query} on YouTube")
            # webbrowser.open(url)
            pywhatkit.playonyt(video_query)
            speak("Enjoy the video sir")

def whatsapp():
    speak("should I open whatsapp or send to someone message")

    task = listen().lower().strip()
    url="https://web.whatsapp.com"

    if "yes" in task or"open" in task or"open whatsapp" in task :
        webbrowser.open(url)
    else:
        speak("Whom should I send the message to sir?")
        
        name = listen().lower().strip()
        time.sleep(1)
        print(f"SEND MSG TO : {name}")

        if not name:
            name = listen().lower().strip()
            print(f"SEND MSG TO : {name}")

        if name in contacts:
            number = contacts[name]

            speak("What is the message?")

            message = listen().capitalize().strip()+ "\n\n— Sent via Elsa AI"
            time.sleep(1)
            print(f"MESSAGE : {message}")

            if message:
                speak(f"Sending message to {name}")
                pywhatkit.sendwhatmsg_instantly(f"+91{number}", message)

                time.sleep(2)
                speak("Message sent successfully")

        else:
            speak("Contact not found")

def group_whatsapp():
    speak("Which group should I send the message to?")
    time.sleep(1)
    group = listen().lower().strip()
    time.sleep(1)

    print(f"SEND MSG TO : {group}")

    if group in groups:
        speak(f"What would you like me to say in the {group} group?")

        time.sleep(0.5)
        message = listen().capitalize().strip()+"\n\n— Sent via Elsa AI"
        time.sleep(1)

        if message:
            speak(f"Sending your message to the {group} group")
            pywhatkit.sendwhatmsg_to_group_instantly(groups[group], message, wait_time=10, tab_close=True)
            speak("Your message has been delivered")


def notepad():
    speak("Do u wanna open natepad or write thire sir ?")
    task=listen().lower().strip()

    if "yes" in task or "open" in task or "open notepad" in task:
        speak("Opening Notepad")
        os.system("start notepad")
    else:
        speak("What should I write sir ?")
        time.sleep(1)

        text = listen().capitalize().strip()
        if text:
            speak("sir can u sujjest me to save file it can help me ")
            file_name = listen()
            if ".txt" not in file_name:
                file_name = listen()+".txt"

            with open(file_name,"w") as file :
                file.write(text+"\n")
                speak("Opening your note")
                os.system(f"start {file_name}")


    
def all_need(query) :
    app = query.replace("open", "").replace("app", "").strip()

    speak(f"Alright, let me look for {app}.")
    time.sleep(0.5)

    pyautogui.press("win")
    time.sleep(1)

    speak("Searching now.")
    pyautogui.write(app)
    time.sleep(1)

    pyautogui.press("enter")

    speak(f"{app} is now open.")