import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import pywhatkit
import winshell
import pyjokes
import subprocess
import ctypes
import time
from ecapture import ecapture as ec
import tkinter as tk
from tkinter import StringVar, Entry, Button, Text

# Initialize TTS Engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    """Speak the given text."""
    engine.say(audio)
    engine.runAndWait()


def take_command():
    """Capture and recognize voice input from the user."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        recognizer.pause_threshold = 1
        try:
            audio = recognizer.listen(source, timeout=5)
            query = recognizer.recognize_google(audio, language='en-in')
            return query.lower()
        except:
            return "None"


def display_and_speak(message):
    """Display the message in the GUI and speak it."""
    chat_display.insert(tk.END, f"Riva: {message}\n")
    chat_display.see(tk.END)
    speak(message)


def wish_me():
    """Greet the user based on the time."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    
    display_and_speak(f"{greeting} I am Riva, your assistant. How can I help you today?")



def process_query(query):
    """Process the user's command."""
    if 'wikipedia' in query:
        display_and_speak("Searching Wikipedia...")
        try:
            results = wikipedia.summary(query.replace("wikipedia", ""), sentences=2)
            display_and_speak("According to Wikipedia")
            display_and_speak(results)
        except:
            display_and_speak("Could not retrieve information from Wikipedia.")
    
    elif 'open youtube' in query:
        display_and_speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
    
    elif 'open google' in query:
        display_and_speak("Opening Google.")
        webbrowser.open("https://www.google.com")
    
    elif 'play' in query:
        song = query.replace('play', '').strip()
        display_and_speak(f"Playing {song} on YouTube.")
        pywhatkit.playonyt(song)
    
    elif 'time' in query:
        strTime = datetime.datetime.now().strftime("%I:%M %p")
        display_and_speak(f"The time is {strTime}")
    
    elif 'date' in query:
        date = datetime.datetime.now().strftime("%d/%m/%y")
        display_and_speak(f"Today's date is {date}")
    
    elif 'how are you' in query:
        display_and_speak("I am fine, how about you?")
    
    elif 'fine' in query or 'good' in query:
        display_and_speak("It's good to know that you're fine.")
    
    elif "who are you" in query:
        display_and_speak("I am your virtual assistant created by Vivek's team.")
    
    elif 'what is your name' in query or "what's your name" in query:
        display_and_speak("My friends call me Riva.")
    
    elif 'will you be my gf' in query or 'will you be my bf' in query:
        display_and_speak("I'm not sure about that, maybe you should give me some time.")
    
    elif 'change my name to' in query:
        assname = query.replace("change my name to", "").strip()
        display_and_speak(f"Okay, I will call you {assname} from now on.")
    
    elif 'change name' in query:
        display_and_speak("What would you like to call me?")
        assname = take_command()
        if assname != "None":
            display_and_speak(f"Thanks for naming me {assname}!")
    
    elif 'open music' in query:
        music_dir = "E:\\music"  # Update this path as needed
        try:
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))
            else:
                display_and_speak("There are no songs in the directory.")
        except:
            display_and_speak("I couldn't find the music directory.")
    
    elif 'write a note' in query:
        display_and_speak("What should I write?")
        note = take_command()
        with open('riva.txt', 'w') as file:
            file.write(note)
        display_and_speak("Note written successfully.")
    
    elif 'open note' in query:
        try:
            with open('riva.txt', 'r') as file:
                display_and_speak("Here are your notes:")
                display_and_speak(file.read())
        except:
            display_and_speak("No notes found.")
    
    elif 'camera' in query or 'take a photo' in query:
        ec.capture(0, "Riva Camera", "img.jpg")
        display_and_speak("Photo taken successfully.")
    
    elif 'who is' in query:
        person = query.replace('who is', '').strip()
        try:
            info = wikipedia.summary(person, 1)
            display_and_speak(info)
        except:
            display_and_speak("Couldn't find information.")
    
    elif 'lock window' in query:
        display_and_speak("Locking the device.")
        ctypes.windll.user32.LockWorkStation()
    
    elif 'shutdown system' in query:
        display_and_speak("Shutting down the system.")
        subprocess.call('shutdown /p /f')
    
    elif 'restart' in query:
        display_and_speak("Restarting the system.")
        subprocess.call(["shutdown", "/r"])
    
    elif 'hibernate' in query or 'sleep' in query:
        display_and_speak("Hibernating the system.")
        subprocess.call("shutdown /h")
    
    elif 'empty recycle bin' in query:
        winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True)
        display_and_speak("Recycle bin emptied.")
    
    elif 'where is' in query:
        location = query.replace('where is', '').strip()
        display_and_speak(f"Locating {location} on map.")
        webbrowser.open(f"https://www.google.com/maps/place/{location}")
    
    elif 'news' in query:
        display_and_speak("Opening news website.")
        webbrowser.open("https://timesofindia.indiatimes.com/")
    
    elif 'powerpoint presentation' in query:
        display_and_speak("Opening PowerPoint presentation.")
        power_path = "E:\\virtual assistanat presantation"
        os.startfile(power_path)
    
    elif "don't listen" in query or "stop listening" in query:
        display_and_speak("For how long should I stop listening?")
        duration_str = take_command()
        try:
            duration = int(''.join(filter(str.isdigit, duration_str)))
            display_and_speak(f"Okay, I will stop listening for {duration} seconds.")
            time.sleep(duration)
        except:
            display_and_speak("Sorry, I didn't understand the duration.")
    
    elif 'exit' in query:
        display_and_speak("Goodbye! Have a great day!")
        root.quit()
    
    else:
        display_and_speak("Sorry, I didn't understand. Please try again.")


def on_text_input():
    """Handle text input from GUI."""
    query = user_input.get()
    if query:
        chat_display.insert(tk.END, f"You: {query}\n")
        process_query(query)
        user_input.set("")

def on_voice_input():
    """Handle voice input from GUI."""
    # Show listening emoji
    listening_label.config(text="🎙️ Listening...")
    listening_label.pack(pady=5)
    
    root.update()  # Force update to immediately show the emoji

    query = take_command()

    # Remove or change emoji after listening
    listening_label.config(text="")  # Clear the label
    
    if query and query != "None":
        chat_display.insert(tk.END, f"You: {query}\n")
        process_query(query)

def clear_chat():
    """Clear the chat display."""
    chat_display.delete(1.0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Virtual Assistant Riva")
root.geometry("850x700")
root.configure(bg="#f0f0f0")

header_label = tk.Label(root, text="Virtual Assistant Riva", font=("Helvetica", 20, "bold"), bg="#f0f0f0", fg="#333")
header_label.pack(pady=10)

chat_frame = tk.Frame(root)
chat_frame.pack(padx=10, pady=10)

scrollbar = tk.Scrollbar(chat_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

chat_display = Text(chat_frame, wrap=tk.WORD, width=80, height=20, font=("Arial", 12), yscrollcommand=scrollbar.set, bg="white", fg="black")
chat_display.pack(side=tk.LEFT, fill=tk.BOTH)
scrollbar.config(command=chat_display.yview)

input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

user_input = StringVar()
entry_box = Entry(input_frame, textvariable=user_input, width=41, font=("Arial", 12))
entry_box.grid(row=0, column=0, padx=10)

text_button = Button(input_frame, text="Send", command=on_text_input, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=10)
text_button.grid(row=0, column=1, padx=5)

voice_button = Button(input_frame, text="Speak", command=on_voice_input, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), width=10)
voice_button.grid(row=0, column=2, padx=5)

clear_button = Button(input_frame, text="Clear", command=clear_chat, bg="#f44336", fg="white", font=("Arial", 10, "bold"), width=10)
clear_button.grid(row=0, column=3, padx=5)

# Listening emoji label
listening_label = tk.Label(root, text="", font=("Arial", 14), bg="#f0f0f0", fg="blue")

# Greeting the user
wish_me()

root.mainloop()
