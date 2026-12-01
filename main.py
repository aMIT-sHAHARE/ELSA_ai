from _speak import speak, greetMe
from _listen import listen
from commands import weather,google,youtube,whatsapp,group_whatsapp,notepad,all_need
from list_for_communication import greetings
import datetime
import webbrowser
import pywhatkit 
import os
import random



def main():
    # introduces himself once at startup
    while True:   # keep listening always
        query = listen().lower().strip()

        if not query:
            continue

        if "hey elsa" in query:
            greetMe()
            speak(random.choice(greetings))

            while True:
                query = listen().lower().strip()

                if not query:
                    continue

                # --- LOGIC COMMANDS ---
                
                if "hey elsa" in query or "elsa" in query:
                    speak("Hello sir,How can I assist you today?")

                elif "time" in query:
                    speak("Sure, let me check the time for you")
                    current_time=datetime.datetime.now().strftime("%I:%M %p")
                    speak(f"Right now it's {current_time}")

                elif "date" in query:
                    speak("Let me check today's date")
                    today = datetime.datetime.now().strftime("%A, %B %d, %Y")
                    speak(f"Today is {today}")
                    
                elif "weather" in query:
                    weather()
                    continue

                elif "google" in query:
                    google()
                    continue

                elif "youtube" in query:
                    youtube()
                    continue

                elif "whatsapp" in query:
                    whatsapp() 
                    continue
                elif "group" in query or "group message" in query:
                    group_whatsapp()
                    continue

                elif "notepad" in query:
                    notepad()
                    continue


                elif "app"in query:
                    all_need(query)
                    continue

                
        
        
if __name__ == "__main__":
    main()