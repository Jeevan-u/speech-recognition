import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import requests
import platform
import threading
import tkinter as tk

# ---------------- TTS Setup ----------------
system = platform.system()
if system == "Windows":
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
elif system == "Darwin":
    engine = pyttsx3.init('nsss')
    engine.setProperty('voice', 'com.apple.speech.synthesis.voice.Alex')
else:
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)

engine.setProperty("rate", 170)

def talk(text):
    print("💬 Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("Smart AI Assistant")
root.geometry("250x100")
root.resizable(False, False)

label = tk.Label(root, text="Waiting...", font=("Helvetica", 14))
label.pack(expand=True)

def update_label(text):
    label.config(text=text)
    root.update()

# ---------------- Voice Command ----------------
def take_command():
    listener = sr.Recognizer()
    while True:
        try:
            with sr.Microphone() as source:
                update_label("🎤 Listening...")
                listener.adjust_for_ambient_noise(source)
                voice = listener.listen(source, timeout=5, phrase_time_limit=7)
                command = listener.recognize_google(voice)
                print("🗣 You said:", command)
                update_label("Processing...")
                return command.lower()
        except sr.WaitTimeoutError:
            talk("I didn't hear anything. Please speak again.")
        except sr.UnknownValueError:
            talk("Sorry, I could not understand your speech. Please repeat.")
        except sr.RequestError:
            talk("Speech service is not available right now.")
        except OSError as e:
            talk(f"Microphone error: {e}")
            talk("Please check your microphone and try again.")

# ---------------- Weather ----------------
def get_weather(city="New York"):
    api_key = "your_api_key_here"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url).json()
        if response.get("cod") == 200:
            temp = response["main"]["temp"]
            desc = response["weather"][0]["description"]
            talk(f"The temperature in {city} is {temp}°C with {desc}")
        else:
            talk("Sorry, I could not fetch the weather.")
    except:
        talk("Weather service is not available.")

# ---------------- Assistant Logic ----------------
def run_assistant():
    while True:
        command = take_command()

        if "hello" in command or "hi" in command:
            talk("Hi, I am your Smart AI Assistant made by Jeevan and Team. How can I help you?")
        elif "time" in command:
            talk(f"The time is {datetime.datetime.now().strftime('%I:%M %p')}")
        elif "date" in command:
            talk(f"Today's date is {datetime.datetime.now().strftime('%d %B %Y')}")
        elif "wikipedia" in command or "who is" in command or "what is" in command:
            topic = command.replace("wikipedia", "").replace("who is", "").replace("what is", "")
            if topic.strip() == "":
                talk("Please tell me the topic to search on Wikipedia.")
                topic = take_command()
            try:
                info = wikipedia.summary(topic, 1)
                talk(info)
            except:
                talk("I couldn't find anything on Wikipedia.")
        elif "search" in command:
            query = command.replace("search", "")
            if query.strip() == "":
                talk("What should I search for?")
                query = take_command()
            pywhatkit.search(query)
            talk(f"Searching {query} on Google")
        elif "play" in command or "youtube" in command:
            song = command.replace("play", "").replace("youtube", "")
            if song.strip() == "":
                talk("What should I play on YouTube?")
                song = take_command()
            pywhatkit.playonyt(song)
            talk(f"Playing {song} on YouTube")
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            talk("Opening Google")
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            talk("Opening YouTube")
        elif "weather" in command:
            talk("Which city?")
            city = take_command()
            if city:
                get_weather(city)
        elif "stop" in command or "exit" in command or "bye" in command:
            talk("Goodbye! From Jeevan and Team.")
            root.destroy()
            exit()
        else:
            talk("Sorry, I did not understand. Please say your command again.")

# ---------------- Run Assistant in Thread ----------------
threading.Thread(target=run_assistant, daemon=True).start()
root.mainloop()