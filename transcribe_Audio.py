import soundfile as sf
import soundcard as sc
import whisper
import numpy as np
import time
import os
import threading


def record_system_audio( sr=48000, ch=2, block_seconds = 1):
    OUTPUT_FILE = '.../system_audio_record.wav'
    default_speaker = sc.default_speaker()
    print(f"Recording from: {default_speaker.name}")

    input("Press Enter to START recording...")
    stop_event = threading.Event()

    def wait_for_stop():
        input("Press Enter to STOP recording...")
        stop_event.set()

    threading.Thread(target=wait_for_stop, daemon=True).start()

    frames = []
    block_frames = int(sr * block_seconds)
    print("Recording started...")
    print("Recording... (press Enter to stop)")
    with sc.get_microphone(id=str(sc.default_speaker().name),include_loopback=True).recorder(samplerate=sr) as mic:
        while not stop_event.is_set():
            data = mic.record(block_frames)
            frames.append(data.copy())

    print("Recording finished.")
    audio = np.concatenate(frames, axis=0)
    audio_int16 = (np.clip(audio, -1.0, 1.0) * 32767).astype(np.int16)





    sf.write(OUTPUT_FILE, audio_int16, sr)
    print(f"Saved to {OUTPUT_FILE}")
    return OUTPUT_FILE

def transcribe_with_whisper(wav_path, model_name="small"):
    model = whisper.load_model(model_name)  # select model size appropriate for local compute
    print("Transcribing...")
    print(wav_path)
    result = model.transcribe(wav_path)
    return result["text"]

wav = record_system_audio()
#wav = '.../system_audio_record.wav'
print(os.path.isfile(wav))
text = transcribe_with_whisper(wav, model_name="small")
print("Transcript:")
print(text)
print(type(text))
with open('S:/SAT_Fighter_Programs/F-15/Industrial Engineering/21. Projects/Python/Capture Meeting Transcripts/Transcript.txt','w', encoding='utf-8') as f: f.write(text)
