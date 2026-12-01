# 🎙️ Elsa – Python Voice Assistant

Elsa is a Jarvis-style voice assistant built in Python. Say **"Hey Elsa"** and she wakes up, greets you, and listens for your commands.

## ✨ Features

- 🗣️ Wake-word activation ("Hey Elsa")
- 👋 Random greeting replies
- 👂 Continuous voice listening
- 🔊 Spoken responses
- 🕒 Time, 🌦️ weather and 🔍 Google search commands
- 💬 WhatsApp messaging

## 📁 Project Structure

```
ELSA_ai/
├── main.py                    # Entry point and main assistant loop
├── _listen.py                 # Voice input
├── _speak.py                  # Voice output
├── commands.py                # Assistant commands
├── list_for_communication.py  # Greeting and response phrases
├── pushup.py                  # Push-up script
├── squat.py                   # Squat script
└── xyz.py                     # Experimental file
```

## 🛠️ Tech Stack

Python • SpeechRecognition • pyttsx3 • PyWhatKit

## 🚀 Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/aMIT-sHAHARE/ELSA_ai.git
cd ELSA_ai

# 2. Create a virtual environment
python -m venv .venv

# 3. Activate it
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# 4. Install dependencies
pip install SpeechRecognition pyttsx3 pywhatkit pyaudio

# 5. Run the assistant
python main.py
```

## 🎯 Usage

1. Run `main.py`.
2. Say **"Hey Elsa"**.
3. Speak your command, for example *"what's the time"*.

## 🔮 Future Improvements

- AI-powered conversation
- Graphical user interface
- More automation commands (music, email, reminders)

## 👨‍💻 Author

**Amit Shahare**
[GitHub](https://github.com/aMIT-sHAHARE) • [LinkedIn](https://linkedin.com/in/amit-shahare-9b1450301)
