from fastapi import FastAPI, Response, HTTPException
from pydantic import BaseModel
import edge_tts
import tempfile
import os

app = FastAPI(title="TTS Microservice")
VOICE = "el-GR-NestorasNeural" 

class TTSRequest(BaseModel):
    text: str

@app.post("/generate-audio/")
async def generate_audio(request: TTSRequest):
    try:
        # Δημιουργία προσωρινού αρχείου
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            temp_path = temp_file.name
        
        # Κλήση στο Edge TTS
        communicate = edge_tts.Communicate(request.text, VOICE)
        await communicate.save(temp_path)
        
        # Ανάγνωση του παραγόμενου ήχου
        with open(temp_path, "rb") as f:
            audio_data = f.read()
        
        # Καθαρισμός του δίσκου
        os.remove(temp_path)
        
        # Επιστροφή του ήχου
        return Response(content=audio_data, media_type="audio/mpeg")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
