"""
Voice assistant demo: record or upload audio → Faster-Whisper STT → optional Groq reply → Edge TTS playback.
Good portfolio piece for accessibility + conversational AI (pair with your RAG Spaces).
"""
from __future__ import annotations

import asyncio
import tempfile
from pathlib import Path

import streamlit as st
from faster_whisper import WhisperModel

try:
    import edge_tts
except ImportError:
    edge_tts = None


def _secrets_get(key: str, default: str = "") -> str:
    try:
        return st.secrets.get(key, default)  # type: ignore[attr-defined]
    except Exception:
        return default


@st.cache_resource
def load_whisper():
    return WhisperModel("tiny", device="cpu", compute_type="int8")


async def _tts_to_file(text: str, out_path: Path, voice: str) -> None:
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(str(out_path))


def synthesize_speech(text: str, voice: str) -> Path | None:
    if edge_tts is None:
        return None
    out = Path(tempfile.mkstemp(suffix=".mp3")[1])
    asyncio.run(_tts_to_file(text, out, voice))
    return out


def transcribe(model: WhisperModel, audio_path: str) -> str:
    segments, _info = model.transcribe(audio_path, beam_size=1)
    return "".join(s.text for s in segments).strip()


def groq_reply(api_key: str, user_text: str) -> str:
    from groq import Groq

    client = Groq(api_key= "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")
    r = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a concise voice assistant. Keep answers short for text-to-speech.",
            },
            {"role": "user", "content": user_text},
        ],
        temperature=0.4,
        max_tokens=256,
    )
    return r.choices[0].message.content or ""


def main():
    st.set_page_config(page_title="Voice STT + TTS", layout="centered")
    st.title("Speech-to-text → LLM → Text-to-speech")
    st.caption(
        "**Real user audio** via mic or file upload → Faster-Whisper (tiny, CPU) + optional Groq + Edge TTS "
        "(no TTS API key)."
    )

    groq_key = st.sidebar.text_input("Groq API key (optional)", type="password", value=_secrets_get("GROQ_API_KEY"))
    voice = st.sidebar.selectbox(
        "Edge TTS voice",
        [
            "en-US-GuyNeural",
            "en-US-JennyNeural",
            "en-GB-RyanNeural",
            "en-AU-NatashaNeural",
        ],
    )

    model = load_whisper()

    audio = st.audio_input("Record a question", label_visibility="visible")
    up = st.file_uploader("Or upload WAV / MP3 / WEBM", type=["wav", "mp3", "webm", "ogg", "flac"])

    blob = None
    name = "recording"
    if audio:
        blob = audio.getvalue()
        name = audio.name or "mic.wav"
    elif up:
        blob = up.getvalue()
        name = up.name

    if blob:
        suffix = Path(name).suffix or ".wav"
        tmp = Path(tempfile.mkstemp(suffix=suffix)[1])
        tmp.write_bytes(blob)
        with st.spinner("Transcribing…"):
            text = transcribe(model, str(tmp))
        st.success("Heard:")
        st.write(text)

        answer = text
        if groq_key:
            with st.spinner("Generating reply…"):
                answer = groq_reply(groq_key, text)
            st.info("Assistant:")
            st.write(answer)

        if edge_tts is None:
            st.warning("edge-tts not installed; skipping speech output.")
        else:
            if st.button("Speak reply with Edge TTS"):
                mp3 = synthesize_speech(answer, voice)
                if mp3 and mp3.exists():
                    st.audio(str(mp3), format="audio/mp3")


if __name__ == "__main__":
    main()
