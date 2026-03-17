import speech_recognition as sr
import webbrowser
import musicLibrary
from gtts import gTTS
import pygame
import os

# INIT
recognizer = sr.Recognizer()
pygame.mixer.init()

# ---------------- SPEAK ----------------
def speak(text):
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("temp.mp3")

        pygame.mixer.music.load("temp.mp3")
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.stop()
        pygame.mixer.music.unload()   # ✅ important
        os.remove("temp.mp3")

    except Exception as e:
        print("Speak Error:", e)

# ---------------- COMMAND PROCESS ----------------
def processCommand(command):
    command = command.lower().strip()

    # -------- OPEN WEBSITES --------
    if "open google" in command:
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "open facebook" in command:
        webbrowser.open("https://facebook.com")

    elif "open linkedin" in command:
        webbrowser.open("https://linkedin.com")

    # -------- PLAY MUSIC --------
    elif command.startswith("play"):
        song = command.replace("play", "").strip()

        # flexible matching 🔥
        for key in musicLibrary.music:
            if song in key:
                speak(f"Playing {key}")
                webbrowser.open(musicLibrary.music[key])
                return

        speak("Song not found")

    else:
        speak("Command not recognized")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    speak("Jarvis started")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for Jarvis...")
                
                recognizer.adjust_for_ambient_noise(source, duration=0.5)  # ✅ fix noise
                
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("Yes")

                with sr.Microphone() as source:
                    print("Listening command...")
                    
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")

        except sr.RequestError:
            print("Network error")

        except Exception as e:
            print("Error:", e)