# PDF to Audiobook
Upload a PDF and listen to it in a natural AI voice.

**Features:** voice choice, speed control, MP3 download
**Built with:** Python, OOP, Streamlit, pypdf, edge-tts

## Run locally
pip install -r requirements.txt
python -m streamlit run app.py

**Note:** Scanned PDFs aren't supported yet. Text is sent to
Microsoft's speech service to create the audio.
