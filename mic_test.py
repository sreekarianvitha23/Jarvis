
import speech_recognition as sr

recognizer = sr.Recognizer()
with sr.Microphone(device_index=1) as source:
    print("Adjusting microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=2)

    print("Speak clearly now...")
    audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)

    print("Recognizing...")

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
    except sr.UnknownValueError:
        print("Could not understand your voice.")
    except sr.RequestError as e:
        print("Recognition service error:", e)
