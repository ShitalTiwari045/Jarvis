from TTS.api import TTS

tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2")

tts.tts_to_file(
    text="Hello Shital, i'm your jarvis. Dont worry about anything. i'm always here for you. Jarvis is a saviour",
    speaker_wav="mine.wav",
    language="en",   # 👈 ADD THIS LINE
    file_path="mine.wav"
)
