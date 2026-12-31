import tempfile
from pathlib import Path
import streamlit as st
from readers import Book, TextCleaner, Speaker

VOICES = ["en-US-AvaMultilingualNeural",
          "en-US-AndrewMultilingualNeural",
          "en-IN-NeerjaExpressiveNeural"]

st.title("📚 PDF to Audiobook")
pdf = st.file_uploader("Upload a PDF", type="pdf")
voice = st.selectbox("Voice", VOICES)
speed = st.slider("Speed (%)", -30, 30, -5)

if pdf:
    cleaner = TextCleaner()
    parts = cleaner.chunks(cleaner.clean(Book(pdf).all_text()))
    if not parts:
        st.warning("No text found. This PDF may be scanned.")
    else:
        number = st.number_input(f"Part (1 to {len(parts)})", 1, len(parts))
        if st.button("Read this part"):
            with st.spinner("Creating audio..."):
                with tempfile.TemporaryDirectory() as folder:
                    path = Path(folder) / "part.mp3"
                    speaker = Speaker(voice, f"{speed:+d}%")
                    speaker.save(parts[number - 1], str(path))
                    audio = path.read_bytes()
            st.audio(audio, format="audio/mp3")
            st.download_button("Download MP3", audio, f"part{number}.mp3")
            