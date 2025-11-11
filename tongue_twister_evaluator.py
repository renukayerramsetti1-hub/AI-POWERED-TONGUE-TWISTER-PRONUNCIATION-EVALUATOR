import streamlit as st
import soundfile as sf
import numpy as np
import tempfile
from difflib import SequenceMatcher

# Try importing Whisper
try:
    import whisper
    WHISPER_AVAILABLE = True
except Exception:
    WHISPER_AVAILABLE = False

st.set_page_config(page_title="AI Tongue Twister Evaluator", layout="centered")

st.title("🗣️ AI-Powered Tongue Twister Pronunciation Evaluator")
st.caption("Record or upload your voice and get pronunciation feedback!")

# Default tongue twisters
tongue_twisters = [
    "She sells seashells by the seashore",
    "Peter Piper picked a peck of pickled peppers",
    "Red lorry, yellow lorry",
    "Unique New York",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood"
]

# Select or enter custom
chosen = st.selectbox("🎯 Choose a tongue twister", tongue_twisters)
custom_text = st.text_input("Or type your own:", "")
target_text = custom_text.strip() if custom_text.strip() else chosen

st.markdown("---")
st.subheader("🎙️ Upload your voice saying the tongue twister")

# Upload audio
audio_file = st.file_uploader("Upload your recording (WAV/MP3)", type=["wav", "mp3", "m4a"])

if audio_file is not None:
    # Save temp audio
    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(audio_file.read())
    audio_path = tfile.name

    st.audio(audio_path)

    # Transcribe
    with st.spinner("Analyzing your pronunciation..."):
        if WHISPER_AVAILABLE:
            model = whisper.load_model("small")
            result = model.transcribe(audio_path, language='en')
            recognized = result["text"].strip()
        else:
            recognized = "[Whisper not installed. Run: pip install openai-whisper]"

    st.subheader("📝 Transcription")
    st.write(recognized)

    # Compare pronunciation
    def compare_text(expected, actual):
        import re
        def clean(txt):
            txt = txt.lower()
            txt = re.sub(r"[^a-z\s]", "", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            return txt.split()
        e, a = clean(expected), clean(actual)
        sm = SequenceMatcher(None, e, a)
        matches = sum(block.size for block in sm.get_matching_blocks())
        total = len(e)
        wer = 1 - (matches / total if total > 0 else 0)
        return wer, e, a, matches

    wer, e, a, matches = compare_text(target_text, recognized)
    st.metric("Word Error Rate (WER)", f"{wer*100:.1f}%")

    clarity = max(0, 1 - wer)
    score = int(clarity * 100)

    st.subheader("💯 Pronunciation Score")
    st.progress(score / 100)
    st.markdown(f"### {score} / 100")

    # Word-level feedback
    feedback = ""
    for word in e:
        if word in a:
            feedback += f"<span style='background:#b9f6ca;padding:4px;border-radius:4px;margin:2px'>{word}</span> "
        else:
            feedback += f"<span style='background:#ff8a80;padding:4px;border-radius:4px;margin:2px'>{word}</span> "
    st.markdown(feedback, unsafe_allow_html=True)

    st.info("🟩 Green = pronounced correctly | 🟥 Red = mispronounced or missing")

else:
    st.warning("Please upload an audio file first (WAV or MP3).")

st.markdown("---")
st.caption("Tip: Try saying each tongue twister slowly and clearly, then faster each time!")
