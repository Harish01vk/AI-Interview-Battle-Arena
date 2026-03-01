import edge_tts

# Indian English voices (change if you want)
VOICE = "en-IN-PrabhatNeural"   # male
# VOICE = "en-IN-NeerjaNeural"  # female

async def text_to_speech_mp3(text: str, out_path: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=VOICE)
    await communicate.save(out_path)
