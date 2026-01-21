import speech_recognition as sr

def listen_for_wake_word():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio).lower()
            return "hey aura" in text
        except:
            return False