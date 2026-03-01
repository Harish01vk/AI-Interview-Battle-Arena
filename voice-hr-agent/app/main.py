from __future__ import annotations

import os
import uuid
from typing import Dict, List

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables before importing modules that instantiate clients
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

from app.hr_agent import hr_agent_reply
from app.stt import transcribe_audio
from app.tts import text_to_speech_mp3

app = FastAPI(title="Voice HR Agent (Gemini + Whisper + TTS)")

# Allow frontend to call backend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # for MVP; restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TMP_DIR = "tmp_audio"
os.makedirs(TMP_DIR, exist_ok=True)

# In-memory sessions (MVP). Later replace with DB.
SESSIONS: Dict[str, List[Dict[str, str]]] = {}
AUDIO_MAP: Dict[str, str] = {}  # audio_id -> mp3 path


@app.get("/")
def home():
    return {"status": "ok", "message": "Voice HR Agent running"}


@app.get("/hr/history")
def hr_history(session_id: str):
    return {"session_id": session_id, "history": SESSIONS.get(session_id, [])}


@app.get("/audio/{audio_id}")
def get_audio(audio_id: str):
    path = AUDIO_MAP.get(audio_id)
    if not path or not os.path.exists(path):
        return JSONResponse({"error": "audio not found"}, status_code=404)
    return FileResponse(path, media_type="audio/mpeg", filename="reply.mp3")


@app.post("/hr/voice")
async def hr_voice(
    session_id: str = Form(...),
    audio: UploadFile = File(...)
):
    """
    Receives user audio (webm/ogg/wav/mp3),
    transcribes -> HR agent -> generates mp3 reply.
    Returns JSON with transcript + reply + audio_id.
    """

    # 1) Save uploaded audio
    req_id = str(uuid.uuid4())
    in_path = os.path.join(TMP_DIR, f"{req_id}_{audio.filename}")
    content = await audio.read()
    with open(in_path, "wb") as f:
        f.write(content)

    # 2) STT: audio -> text
    user_text = transcribe_audio(in_path)
    if not user_text:
        user_text = "I could not hear clearly. Please repeat."

    # 3) HR agent reply using session history
    history = SESSIONS.get(session_id, [])
    reply_text = hr_agent_reply(user_text, history=history)

    # Save conversation to session
    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": reply_text})
    SESSIONS[session_id] = history

    # 4) TTS: reply -> mp3
    audio_id = str(uuid.uuid4())
    out_path = os.path.join(TMP_DIR, f"{audio_id}_reply.mp3")
    await text_to_speech_mp3(reply_text, out_path)
    AUDIO_MAP[audio_id] = out_path

    return {
        "session_id": session_id,
        "user_text": user_text,
        "reply_text": reply_text,
        "audio_id": audio_id,
    }
