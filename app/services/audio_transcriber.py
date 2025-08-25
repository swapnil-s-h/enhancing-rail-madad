import whisper

# Load the model once at module level
model = whisper.load_model("base")  # Options: tiny, base, small, medium, large

def transcribe_audio(audio_path: str) -> str:
    try:
        result = model.transcribe(audio_path)
        return result.get("text", "").strip()
    except Exception as e:
        return f"[error] Failed to transcribe audio: {str(e)}"
