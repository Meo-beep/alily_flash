import logging
from io import BytesIO
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import edge_tts

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("lili-fast")
app = FastAPI(title="Lili FAST TTS", version="1.0.0")

VOICES = {
    "namminh": "vi-VN-NamMinhNeural",
    "hoaimy": "vi-VN-HoaiMyNeural",
}


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=3000)
    voice: str = Field(default="namminh")



@app.get("/")
def root():
    return {"service": "Lili FAST TTS", "status": "ok", "format": "mp3", "voices": VOICES}

@app.get("/health")
def health():
    return {"status": "ok", "tts": "edge-tts", "voices": list(VOICES.keys())}


@app.post("/tts")
async def tts(req: TTSRequest):
    voice_key = req.voice.strip().lower()
    voice_id = VOICES.get(voice_key)
    if not voice_id:
        # Accept exact voice names too, but restrict to the two configured choices.
        voice_id = VOICES.get(req.voice.strip().lower().replace("-", ""))
    if not voice_id:
        raise HTTPException(status_code=400, detail="voice must be namminh or hoaimy")
    try:
        communicator = edge_tts.Communicate(req.text, voice_id)
        audio = BytesIO()
        async for chunk in communicator.stream():
            if chunk["type"] == "audio":
                audio.write(chunk["data"])
        if audio.tell() == 0:
            raise RuntimeError("TTS returned no audio")
        return ResponseAudio(audio.getvalue())
    except HTTPException:
        raise
    except Exception as exc:
        log.exception("TTS generation failed")
        raise HTTPException(status_code=502, detail="TTS generation failed") from exc


def ResponseAudio(data: bytes):
    from fastapi.responses import Response
    return Response(content=data, media_type="audio/mpeg", headers={"Content-Disposition": "inline; filename=lili.mp3"})
