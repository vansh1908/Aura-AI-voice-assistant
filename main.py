from wake_word import listen_for_wake_word
from speech_listener import listen_command
from stt_whisper import transcribe_audio
from llm_gemini import generate_response
from tts_engine import speak

def main():
    print("Aura is running... Say 'Hey Aura'")

    while True:
        if listen_for_wake_word():
            speak("Yes, how can I help you?")
            audio_path = listen_command()

            if not audio_path:
                speak("Sorry, I didn't catch that.")
                continue

            query = transcribe_audio(audio_path)
            if not query:
                speak("I could not understand the audio.")
                continue

            print("User:", query)

            response = generate_response(query)
            print("Aura:", response)

            speak(response)

if __name__ == "__main__":
    main()