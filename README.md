# Multi-Niche YouTube Factory

Local-first MVP for idea scoring, multilingual original scripts, voiceover/video rendering, quality checks and **private-only YouTube test uploads**.

## Defaults
- Channel: `UCQE4TOUDYwx2ZeRevDti8kA`
- Languages: English, Hindi, Marathi, Hinglish
- Cadence target: 2 Shorts/day + 1 long video/week
- Public auto-publishing: disabled

## Windows setup
1. Install Python 3.11+ and FFmpeg; ensure `ffmpeg` and `ffprobe` are on PATH.
2. Extract ZIP and open the project folder.
3. `py -m venv .venv`
4. ` .\.venv\Scripts\Activate.ps1` (remove the leading space when copying).
5. `Copy-Item .env.example .env` and add your OpenAI API key.
6. `pip install -r requirements.txt`
7. `uvicorn app.main:app --reload`
8. Open `http://127.0.0.1:8000/docs`.

## Workflow
1. Score an opportunity: `POST /opportunities/score`.
2. Save/list ideas: `POST /ideas`, `GET /ideas`.
3. Generate a script: `POST /scripts/generate`; review/edit before production.
4. Put original or licensed JPG/PNG/WebP files in `media/assets`.
5. Render: `POST /production/render`; output MP4 goes to `media/outputs`.
6. Watch the full video and verify facts, captions, audio, rights, title and thumbnail. Captions are approximate and need manual correction.
7. After all checks pass, `POST /youtube/upload-private` uploads a **private** test.

## YouTube OAuth
Create a Google Cloud project, enable YouTube Data API v3, configure an OAuth Desktop app and save its JSON as `client_secrets.json` in the project root. The first private upload opens Google's consent flow and saves `token.json`. Never commit or share either file.

## Limitations
Trend discovery, competitor metrics, analytics sync, scheduling, speech-aligned captions, thumbnail generation and production job queues are not connected yet. SQLite/local media are for testing. Render free web services are not suitable for reliable continuous video rendering. Public publishing remains blocked.
