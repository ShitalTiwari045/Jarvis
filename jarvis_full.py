import sounddevice as sd
import scipy.io.wavfile as wav
import pyttsx3
import whisper
from TTS.api import TTS
import ollama   # if using llama via ollama
import os

# ========== LOAD MODELS ONCE ==========
print("Loading Whisper...")
whisper_model = whisper.load_model("tiny")   # use tiny if RAM issue

print("Loading XTTS...")
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

SAMPLE_RATE = 16000
DURATION = 5   # seconds recording

def record_audio(filename="mine.wav"):
    print("Listening...")
    audio = sd.rec(int(DURATION * SAMPLE_RATE),
                   samplerate=SAMPLE_RATE,
                   channels=1)
    sd.wait()
    wav.write(filename, SAMPLE_RATE, audio)

def speech_to_text():
    result = whisper_model.transcribe("mine.wav")
    return result["text"]
    
def speech_to_text():
    result = whisper_model.transcribe("mine.wav", language="en")
    return result["text"]

def ask_llama(prompt):
    response = ollama.chat(
        model="phi:latest",   # use small model
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
    os.system("shush.wav")

# ========== MAIN LOOP ==========
while True:
    record_audio()
    user_text = speech_to_text()
    print("You:", user_text)

    if "exit" in user_text.lower():
        break

    reply = ask_llama(user_text)
    print("JARVIS:", reply)

    speak(reply)
