from audio_capture import record_audio

def listen_command():
    try:
        return record_audio()
    except:
        return None