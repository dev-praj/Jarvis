import time
import sounddevice as sd
from faster_whisper import WhisperModel
from piper import PiperVoice

voice = PiperVoice.load("en_US-lessac-medium.onnx")

def speak(text):
    for chunk in voice.synthesize(text):
        sd.play(chunk.audio_int16_array, chunk.sample_rate)
        sd.wait()

print("Loading speech recognition...")
stt = WhisperModel("base.en", device="cpu", compute_type="int8")

speak("Say something after the beep.")
print("\a*** SPEAK NOW (5 seconds) ***")
audio = sd.rec(5 * 16000, samplerate=16000, channels=1, dtype="float32")
sd.wait()

start = time.time()
segments, _ = stt.transcribe(audio.flatten(), language="en")
text = " ".join(s.text.strip() for s in segments)
print("I heard:", text)
print(f"Transcription took {time.time() - start:.1f} seconds")
speak("You said: " + text)