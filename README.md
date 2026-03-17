# 🤖 Jarvis Voice Assistant

A simple Python-based voice assistant that can open websites and play songs using voice commands.

---

## 🚀 Features

* 🎙️ Voice activation using **"Jarvis"**
* 🌐 Open websites like:

  * Google
  * YouTube
  * Facebook
  * LinkedIn
* 🎵 Play songs using voice command:

  * Example: **"play believer"**
* 🔊 Text-to-speech using Google TTS (female voice)

---

## 🛠️ Tech Stack

* Python
* SpeechRecognition
* gTTS (Google Text-to-Speech)
* Pygame
* Webbrowser module

---

## 📁 Project Structure

```
jarvis-voice-assistant/
│── main.py
│── musicLibrary.py
│── README.md
```

---

## 🎵 musicLibrary.py Example

```python
music = {
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "tum hi ho": "https://www.youtube.com/watch?v=Umqb9KENgmk"
}
```

---

## ⚙️ Installation

Install required libraries:

```bash
pip install speechrecognition pygame gtts pyaudio
```

---

## ▶️ How to Run

```bash
python main.py
```

---

## 🎙️ How to Use

1. Say **"Jarvis"** to activate
2. Then give commands like:

   * "open youtube"
   * "open google"
   * "play believer"

---

## ⚠️ Notes

* Make sure your microphone is working
* Internet connection is required (for speech recognition & gTTS)
* Song names must match keys in `musicLibrary.py`

---

## 📌 Future Improvements

* Add AI responses (ChatGPT integration)
* Add GUI interface
* Add Hindi voice support
* Add offline mode

---

## 👨‍💻 Author

**Aryan Singh**

---

## ⭐ If you like this project

Give it a star on GitHub ⭐
