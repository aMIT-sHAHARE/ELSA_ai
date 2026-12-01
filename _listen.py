import speech_recognition as sr

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        # This helps Jarvis ignore background hums
        r.adjust_for_ambient_noise(source, duration=0.8)
        r.pause_threshold = 1.0
        
        try:
            # timeout: waits for you to start speaking
            # phrase_time_limit: stops listening after 5 seconds of speaking
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except Exception:
            return ""

    try:
        print("Understanding...")
        # Google is generally faster and more reliable than Amazon for hobbyist projects
        query = r.recognize_google(audio, language='en-in')
        print(f"User: {query}")
        return query.lower()
    except Exception:
        return ""