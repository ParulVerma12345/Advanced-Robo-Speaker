import pyttsx3
import speech_recognition as sr
import sounddevice as sd
import numpy as np
import datetime
import subprocess
import platform

engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    print("Robot:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    try:
        print("\nListening... Speak now!")

        audio_data = sd.rec(
            int(5 * 16000),
            samplerate=16000,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_data = audio_data.flatten()

        audio = sr.AudioData(
            audio_data.tobytes(),
            16000,
            2
        )

        command = recognizer.recognize_google(audio)
        print("You:", command)

        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Please check your internet connection.")
        return ""

    except Exception as e:
        print("Error:", e)
        speak("Microphone problem.")
        return ""

def open_calculator():
    try:
        if platform.system() == "Windows":
            subprocess.Popen("calc.exe")
            speak("Opening calculator.")
        else:
            speak("Calculator feature is configured for Windows.")
    except Exception:
        speak("Calculator could not be opened.")

def robo_speaker():

    speak("Hello! I am your Robo Speaker.")
    speak("How can I help you?")

    while True:
        command = listen()

        if not command:
            continue

        elif "hello" in command or "hi" in command:
            speak("Hello! Nice to meet you.")

        elif "your name" in command:
            speak("My name is Robo Speaker.")

        elif "how are you" in command:
            speak("I am fine. Thank you.")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The time is " + current_time)

        elif "date" in command:
            today = datetime.date.today().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "calculator" in command:
            open_calculator()

        elif "help" in command:
            speak("Say hello, time, date, calculator or bye.")

        elif "bye" in command or "exit" in command or "stop" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("Sorry, I don't understand.")

if __name__ == "__main__":
    robo_speaker()