
import os
import webbrowser
from pathlib import Path

import speech_recognition as sr
import requests
import pygame
import musicLibrary

from dotenv import load_dotenv
from openai import OpenAI
from gtts import gTTS




# ---------------- ENVIRONMENT SETUP ----------------

# ---------------- ENVIRONMENT SETUP ----------------

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

print("Loading ENV from:", ENV_PATH)

from dotenv import dotenv_values

env_data = dotenv_values(ENV_PATH)

OPENAI_API_KEY = env_data.get("OPENAI_API_KEY")
NEWS_API_KEY = env_data.get("NEWS_API_KEY")

print("ENV file exists:", ENV_PATH.exists())
print("Variables found:", list(env_data.keys()))
print("OpenAI key loaded:", bool(OPENAI_API_KEY))
print("News key loaded:", bool(NEWS_API_KEY))
print("OpenAI key loaded:", bool(OPENAI_API_KEY))
print("News key loaded:", bool(NEWS_API_KEY))

# ---------------- INITIALIZATION ----------------

recognizer = sr.Recognizer()

MIC_INDEX = 1

# Change this if you want to use another supported model.
AI_MODEL = "gpt-4o-mini"


# ---------------- SPEECH FUNCTION ----------------

def speak(text):
    try:
        print("Jarvis:", text)

        tts = gTTS(text=text, lang="en")
        temp_file = BASE_DIR / "temp.mp3"

        tts.save(str(temp_file))

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load(str(temp_file))
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()
        temp_file.unlink(missing_ok=True)

    except Exception as e:
        print("Speech error:", e)


# ---------------- AI FUNCTION ----------------

def aiProcess(command):

    if not OPENAI_API_KEY:
        return "OpenAI API key is not configured."

    try:
        client = OpenAI(api_key=OPENAI_API_KEY)

        completion = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Jarvis, a helpful virtual assistant. "
                        "Give short, clear responses."
                    )
                },
                {
                    "role": "user",
                    "content": command
                }
            ]
        )

        return completion.choices[0].message.content

    except Exception as e:
        print("AI error:", e)
        return "Sorry, I couldn't process that request."


# ---------------- COMMAND PROCESSING ----------------

def processCommand(c):

    command = c.lower().strip()

    if "open google" in command:
        webbrowser.open("https://google.com")

    elif "open facebook" in command:
        webbrowser.open("https://facebook.com")

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in command:
        webbrowser.open("https://linkedin.com")

    elif command.startswith("play "):

        song = command[5:].strip()

        music = {
            name.lower(): url
            for name, url in musicLibrary.music.items()
        }

        if song in music:
            webbrowser.open(music[song])
        else:
            speak("Sorry, I couldn't find that song.")

    elif "news" in command:

        if not NEWS_API_KEY:
            speak("News API key is not configured.")
            return

        try:
            response = requests.get(
                "https://newsapi.org/v2/top-headlines",
                params={
                    "country": "in",
                    "apiKey": NEWS_API_KEY
                },
                timeout=10
            )

            response.raise_for_status()

            articles = response.json().get("articles", [])

            if not articles:
                speak("No news articles found.")
                return

            for article in articles[:5]:
                title = article.get("title")

                if title:
                    speak(title)

        except requests.RequestException as e:
            print("News error:", e)
            speak("Sorry, I couldn't fetch the news.")

    else:
        answer = aiProcess(command)
        speak(answer)


# ---------------- MAIN JARVIS LOOP ----------------

if __name__ == "__main__":

    speak("Initializing Jarvis.")

    while True:

        try:
            print("\nListening for Jarvis...")

            with sr.Microphone(device_index=MIC_INDEX) as source:

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

                audio = recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=4
                )

            word = recognizer.recognize_google(audio)

            print("Heard:", word)

            if "jarvis" in word.lower():

                speak("Yes, how can I help you?")

                with sr.Microphone(device_index=MIC_INDEX) as source:

                 print("Jarvis active...")
                
                 recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    
                 audio = recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=10
             )

                command = recognizer.recognize_google(audio)

                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            continue

        except sr.UnknownValueError:
            print("Could not understand audio.")

        except sr.RequestError as e:
            print("Speech recognition service error:", e)

        except KeyboardInterrupt:
            print("\nJarvis shutting down.")
            break

        except Exception as e:
            print("Error:", e)
