import uuid
from TTS.api import TTS

# Load multilingual XTTS model once at startup
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

def synthesize(text: str, language="hi", speaker="Claribel Dervla"):
    file_path = f"/tmp/{uuid.uuid4()}.wav"
    tts.tts_to_file(
        text=text,
        file_path=file_path,
        speaker=speaker,
        language=language
    )
    return file_path