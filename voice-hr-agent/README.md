# Voice HR Agent (Gemini + Whisper + TTS)

Minimal MVP that listens to your voice and replies using:

- Gemini (via langchain-google-genai)
- STT: faster-whisper
- TTS: edge-tts
- FastAPI backend + simple frontend

Setup (Windows):

1. Install Python 3.10+ and FFmpeg (add to PATH)
2. Create project folder and virtualenv:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install requirements:

```bash
pip install -r requirements.txt
```

4. Add your Gemini API key to `.env`:

```
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY_HERE
```

5. Run backend:

```bash
uvicorn app.main:app --reload
```

6. Open `web/index.html` in your browser and use the recorder.
