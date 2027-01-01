import wave
import numpy as np
from faster_whisper import WhisperModel
import assistant as a

print("Say a long sentence after 'Listening...'")
audio = a.listen()
if audio is None:
    raise SystemExit("No speech detected.")

with wave.open("mic_test.wav", "wb") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(a.RATE)
    f.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())

print(f"Recorded {len(audio) / a.RATE:.1f} seconds")
for name in ("base.en", "small.en"):
    model = WhisperModel(name, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(audio, language="en")
    print(name, "heard:", " ".join(s.text.strip() for s in segments))