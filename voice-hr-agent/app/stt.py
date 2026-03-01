from faster_whisper import WhisperModel

# good balance for CPU:
# "small" is decent accuracy and speed
# if your PC is slow, change to "base"
model = WhisperModel("small", device="cpu", compute_type="int8")

def transcribe_audio(file_path: str) -> str:
    segments, _info = model.transcribe(file_path, vad_filter=True)
    text = " ".join(getattr(seg, "text", "").strip() for seg in segments).strip()
    return text
