from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.generate_tts import synthesize

app = FastAPI()

class TTSRequest(BaseModel):
    text: str

@app.post("/speak")
def text_to_speech(data: TTSRequest):
    output_file = synthesize(data.text)
    return FileResponse(output_file, media_type="audio/wav", filename="output.wav")