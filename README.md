# Jarvis: a local voice assistant for Windows

Say **"hey Jarvis"**, speak a command, and Jarvis answers out loud. It opens apps and websites, plays music, controls laptop settings, describes your screen and chats with you.

Wake word detection, speech recognition, the language model and speech output all run on your own machine. There are no API keys or subscriptions. Internet is needed for installation and for online actions such as search and YouTube.

## Features

| Area | What you can say |
|---|---|
| Apps | "Open VS Code", "Open WhatsApp", "Open Notepad" |
| Websites | "Open YouTube", "Open GitHub", "Open Gmail" |
| Search | "Search for quantum computing", "Search YouTube for Python tutorials" |
| YouTube | "Play Believer", "Play a song on YouTube" |
| Spotify | "Play Spotify", "Play music" (resumes playback) |
| Playback | "Pause", "Stop the song", "Resume", "Next song", "Previous song" |
| Volume | "Volume up", "Set volume to 40", "Lower the volume by 30", "Mute", "Unmute" |
| Brightness | "Brightness down", "Increase brightness to 70 percent" |
| Wireless | "Turn Wi-Fi off", "Turn Bluetooth on" |
| Desktop | "Take a screenshot", "Show desktop" |
| Power | "Lock my laptop", "Shut down", "Restart", "Go to sleep", "Cancel shutdown" |
| Screen | "What's on my screen?" |
| Chat | Ask a question or just talk |

- **Audio ducking:** other apps drop to 15% volume while Jarvis listens and replies, then return to their previous level.
- **Safety:** Jarvis can only run actions written in the code. Shut down, restart and sleep ask for a spoken "yes" first.

## How it works

```
Microphone
   |
   v
openWakeWord      waits for "hey Jarvis"
   |
   v
Silero VAD        records until you stop speaking
   |
   v
faster-whisper    speech to text
   |
   +--> command matcher ------> laptop, media, app and web actions
   |
   +--> Qwen 3.5 4B (Ollama) --> chat, and tool calls for loose requests
                   |
                   v
               Piper          text to speech
```

Common commands are matched directly in Python, which is faster and more predictable than asking the model.

## Project structure

```
.
├── wake.py        Entry point: wake word and main loop
├── assistant.py   Speech, app launching, web search, screen reading, LLM
├── media.py       YouTube playback, Spotify resume, pause and skip
├── system.py      Volume, brightness, Wi-Fi, Bluetooth, power, screenshot
├── ducking.py     Lowers other apps while you talk
└── README.md
```

`assistant.py` can also be run on its own as a push-to-talk version: press Enter, then speak.

## Requirements

- Windows 10 or 11
- Python 3.12
- [Ollama](https://ollama.com/download)
- A microphone and speakers (headphones work better when music is playing)
- Developed on an Intel Core Ultra 7 laptop with 32 GB RAM and Intel Arc graphics. The assistant is expected to use well under 16 GB.

## Installation

Run these in PowerShell.

**1. Install Python and Ollama**

```powershell
winget install Python.Python.3.12
```

Install Ollama from [ollama.com/download](https://ollama.com/download), then open a new PowerShell window and download the model:

```powershell
ollama pull qwen3.5:4b
```

**2. Optional: use an Intel Arc GPU**

Quit Ollama from the system tray, run the commands below, then start Ollama again.

```powershell
setx OLLAMA_VULKAN 1
setx OLLAMA_IGPU_ENABLE 1
```

Check with `ollama ps` while the model is loaded. The `PROCESSOR` column shows whether the GPU is in use.

**3. Get the code**

```powershell
git clone https://github.com/dev-praj/Jarvis.git
cd Jarvis
```

**4. Create a virtual environment and install packages**

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python -m pip install ollama faster-whisper piper-tts sounddevice numpy pillow openwakeword yt-dlp pycaw screen-brightness-control winrt-runtime winrt-Windows.Foundation winrt-Windows.Foundation.Collections winrt-Windows.Media.Control winrt-Windows.Devices.Radios
```

**5. Download the voice and wake word models**

```powershell
.\venv\Scripts\python -m piper.download_voices en_US-lessac-medium
.\venv\Scripts\python -c "import openwakeword; openwakeword.utils.download_models(['hey_jarvis_v0.1'])"
```

The speech recognition model downloads automatically on the first run.

**6. Run**

```powershell
.\venv\Scripts\python wake.py
```

Stay quiet for a second while it starts. After it says it is ready, say **"hey Jarvis"**. Press `Ctrl+C` to quit.

## Configuration

| Setting | File | Default | Effect |
|---|---|---|---|
| `MODEL` | `assistant.py` | `qwen3.5:4b` | Language model |
| `STT_MODEL` | `assistant.py` | `small.en` | `base.en` is faster but less accurate |
| `END_PAUSE` | `assistant.py` | `2.0` | Seconds of silence that end a command |
| `SITES`, `NICKNAMES` | `assistant.py` | | Add websites and spoken app names |
| `SENSITIVITY` | `wake.py` | `0.5` | Lower to wake more easily, raise to reduce false triggers |
| `DUCK_TO` | `ducking.py` | `0.15` | Volume of other apps while you talk |

To change the voice, download another Piper voice and update its file name in `wake.py` and `assistant.py`.

## Limitations

- Speech can be misheard, especially when it is very quiet or music is loud.
- Choosing a specific song or playlist on Spotify is not supported. Jarvis opens the search results instead.
- Only apps listed in the Start menu are found. The list is read at startup.
- Brightness control depends on the display and usually works on built-in laptop screens.
- Screen reading can be slow and may misread small text.
- Shut down and restart may force open apps to close. Save your work first.
- Playback commands depend on the player supporting Windows media controls.

## Privacy

Voice and screenshots are processed locally and are not saved to disk by the assistant's listening or screen reading features. The "take a screenshot" command saves an image to your Pictures folder. Searches and YouTube requests go to those services.

## Credits

- [Ollama](https://ollama.com) and Qwen
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [openWakeWord](https://github.com/dscripka/openWakeWord). Its pretrained wake word models are licensed for non-commercial use.
- [Piper](https://github.com/OHF-Voice/piper1-gpl), which is GPL-3.0 licensed
- [yt-dlp](https://github.com/yt-dlp/yt-dlp), [pycaw](https://github.com/AndreMiras/pycaw), [screen-brightness-control](https://github.com/Crozzers/screen_brightness_control)
