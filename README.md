# 🎙️ Voice STT + TTS Assistant

A lightweight voice assistant app built with **Streamlit**:

- 🎤 Record/upload audio
- 📝 Transcribe speech using **Faster-Whisper**
- 🤖 Optionally generate a smarter reply with **Groq**
- 🔊 Convert reply to speech using **Edge TTS**

Great for showcasing practical speech AI workflows in a portfolio.

---

## ✨ Features

- ✅ Mic recording support via `st.audio_input`
- ✅ File upload support (`wav`, `mp3`, `webm`, `ogg`, `flac`)
- ✅ CPU-friendly STT model (`Whisper tiny`)
- ✅ Optional LLM response generation (Groq)
- ✅ Multiple natural Edge voices for spoken output
- ✅ One-click playback of synthesized reply

---

## 🧱 Tech Stack

- `streamlit`
- `faster-whisper`
- `edge-tts`
- `groq`
- `numpy`

---

## 📁 Project Structure

```text
04_voice_stt_tts_assistant/
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
cd 04_voice_stt_tts_assistant
python -m venv .venv
```

### Windows (PowerShell)

```bash
.venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Secrets / API Key Setup

Groq is optional. Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

You can also enter the key in the app sidebar at runtime.

---

## ▶️ Run the App

```bash
streamlit run app.py
```

Open the local Streamlit URL shown in terminal (usually `http://localhost:8501`).

---

## 🧭 Usage

1. Record audio from the microphone **or** upload an audio file.
2. App transcribes speech with Faster-Whisper.
3. If Groq key is provided, it generates a concise assistant response.
4. Click **Speak reply with Edge TTS** to synthesize/play voice output.

---

## 🔊 Available Voices (default list)

- `en-US-GuyNeural`
- `en-US-JennyNeural`
- `en-GB-RyanNeural`
- `en-AU-NatashaNeural`

---

## 🛠 Troubleshooting

- **No microphone input?**  
  Use file upload mode and ensure browser mic permissions are enabled.

- **`st.audio_input` unavailable?**  
  Upgrade Streamlit and use uploader fallback:
  ```bash
  pip install -U streamlit
  ```

- **TTS not working?**  
  Ensure `edge-tts` is installed:
  ```bash
  pip install edge-tts
  ```

- **Slow inference on weak CPU?**  
  This app uses Whisper `tiny` for speed, but first load can still take time.

---

## 🚀 Future Improvements

- Conversation memory/history
- Voice activity detection for cleaner transcription
- Multi-language STT/TTS support
- Export transcript + audio session logs

---

## 📜 License

MIT (or update based on your preferred license setup).
