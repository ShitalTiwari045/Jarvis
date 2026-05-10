import whisper
import subprocess
import pyttsx3
import sounddevice as sd
import numpy as np
import wave
import time

# Load Whisper model
model = whisper.load_model("small")

# Initialize TTS
engine = pyttsx3.init()

conversation_history = []

PERSONALITY = """
You are JARVIS.
You are intelligent, calm, slightly futuristic.
You assist Shital, a robotics engineer.
You explain things clearly and confidently.
Keep answers concise but smart.
"""

def speak(text):
    print("\nJARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def record_audio(duration=4, fs=16000):
    print("\nListening...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    audio_file = "input.wav"
    with wave.open(audio_file, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(fs)
        wf.writeframes((recording * 32767).astype(np.int16))
    return audio_file

def transcribe(audio_path):
    result = model.transcribe(audio_path, language="en")
    return result["text"]

def ask_llama(prompt):
    full_prompt = PERSONALITY + "\n\n"
    
    for chat in conversation_history:
        full_prompt += f"{chat}\n"
    
    full_prompt += f"User: {prompt}\nJARVIS:"

    result = subprocess.run(
        ["ollama", "run", "llama3", full_prompt],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

while True:
    audio = record_audio()
    user_input = transcribe(audio)

    if user_input.strip() == "":
        continue

    print("You:", user_input)

    wake_words = ["jarvis", "hii", "hello", "charvis", "charmus", "jarvish", "service"]

    if any(word in user_input.lower() for word in wake_words):
        response = ask_llama(user_input)

        conversation_history.append(f"User: {user_input}")
        conversation_history.append(f"JARVIS: {response}")

        conversation_history[:] = conversation_history[-6:]

        speak(response)

    time.sleep(1)

