# Lili FAST TTS (MP3 backend)

A small Render-compatible FastAPI service using Edge TTS to synthesize MP3 audio. It offers two fixed Vietnamese voices:

- `namminh` -> `vi-VN-NamMinhNeural`
- `hoaimy` -> `vi-VN-HoaiMyNeural`

## Deploy to Render
1. Create a new GitHub repository and upload these three files: `main.py`, `requirements.txt`, and `render.yaml`.
2. In Render, create a Web Service from that repository.
3. The included `render.yaml` specifies the Python build/start commands and health route. If Render asks, choose the Free plan.
4. After deployment, check `/` and `/health`.

## API
- `GET /` returns service status and voice aliases.
- `GET /health` health check.
- `POST /tts` returns MP3 bytes (`audio/mpeg`).

Request example:
```json
{
  "text": "Xin chào, mình là Lili.",
  "voice": "namminh"
}
```
Use `hoaimy` for the female voice. Voice values are restricted to the two listed options.

## Notes
- This backend generates MP3, not PCM/WAV. The ESP32 firmware needs a compatible MP3 decoder and playback pipeline.
- Edge TTS is an online service and can have availability, rate-limit, or service-policy changes. It is not offline TTS.
- This package is the Render backend only; the existing ESP32 firmware must be integrated and tested separately before it is considered a complete robot firmware bundle.
