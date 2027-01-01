"""Make practice audio for training the "hey Orion" wake word."""
import random
import wave
from pathlib import Path

from piper_tts import PiperVoice, SynthesisConfig

# spelled the way it sounds: OR-ee-on
POSITIVE = ["hey Oreeon", "hey Oreeon.", "Hey, Oreeon!", "hey Oreeon?"]
NEGATIVE = [
    "Oreeon", "hey", "hey Ryan", "hey Brian", "hey Oriana", "hey Jarvis", "hello",
    "onion", "iron", "a lion", "hey Ian", "oh right", "horizon", "hey are you on",
    "open YouTube", "what time is it", "search for the timetable",
    "can you hear me", "I will do it later", "hey how are you",
]

voice = PiperVoice.load("en_US-libritts_r-medium.onnx")  # many different speakers
speakers = voice.config.num_speakers

def make(folder, phrases, count):
    out = Path("clips") / folder
    out.mkdir(parents=True, exist_ok=True)
    for i in range(count):
        settings = SynthesisConfig(
            speaker_id=random.randrange(speakers),
            length_scale=random.uniform(0.8, 1.25),  # speaking speed
            noise_scale=random.uniform(0.5, 0.9),
            noise_w_scale=random.uniform(0.6, 1.0),
        )
        with wave.open(str(out / f"{i:05}.wav"), "wb") as f:
            voice.synthesize_wav(random.choice(phrases), f, syn_config=settings)
        if (i + 1) % 100 == 0:
            print(f"{folder}: {i + 1}/{count}")

make("positive", POSITIVE, 2500)
make("negative", NEGATIVE, 1200)
print("Done.")