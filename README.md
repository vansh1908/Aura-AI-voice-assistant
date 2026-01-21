# Aura – AI Voice Assistant

Aura is a Python-based AI voice assistant that uses wake-word detection,
speech-to-text, Gemini LLM, and text-to-speech to interact naturally
with users.

## Features
- Wake word detection ("Hey Aura")
- Whisper-based speech recognition
- Gemini LLM integration
- Voice responses using TTS
- Modular & extensible architecture

## Tech Stack
Python, Whisper, Gemini API, SpeechRecognition, TTS

## Run
```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key
python main.py