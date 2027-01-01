import wave
from piper_tts import PiperVoice

voice = PiperVoice.load("en_US-libritts_r-medium.onnx")
for name, text in [("A", "hey Oreeon."), ("B", "hey Oh Reeon.")]:
    with wave.open(name + ".wav", "wb") as f:
        voice.synthesize_wav(text, f)