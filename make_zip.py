"""Pack the practice clips into clips.zip, in the layout the Colab notebook expects."""
import io
import random
import wave
import zipfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly

random.seed(9)

with zipfile.ZipFile("clips.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for kind in ("positive", "negative"):
        good = []
        for path in sorted(Path("clips", kind).glob("*.wav")):
            rate, raw = wavfile.read(path)
            audio = resample_poly(raw.astype(np.float32) / 32768, 16000, rate)  # to 16 kHz
            seconds = len(audio) / 16000
            if 0.5 <= seconds <= 3.5 and np.sqrt(np.mean(audio ** 2)) >= 0.01:
                good.append((path.name, audio))
        random.shuffle(good)
        test_count = max(1, len(good) // 10)  # keep 10% for testing
        for i, (name, audio) in enumerate(good):
            data = io.BytesIO()
            with wave.open(data, "wb") as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(16000)
                f.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
            folder = f"{kind}_{'test' if i < test_count else 'train'}"
            archive.writestr(f"{folder}/{name}", data.getvalue())
        print(f"{kind}: {len(good)} clips packed")
print("Created clips.zip")
