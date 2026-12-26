# Multi-Niche YouTube Factory

A starter implementation for researching opportunities, drafting multilingual content,
rendering videos, applying quality gates, and publishing to an owner-authorized YouTube channel.

## Configured defaults
- Channel ID: `UCQE4TOUDYwx2ZeRevDti8kA`
- Languages: English, Hindi, Marathi, Hinglish
- Cadence target: 2 Shorts/day + 1 long video/week
- Publishing mode: gated; set `AUTO_PUBLISH=true` only after testing

## Quick start
1. Install Python 3.11+ and FFmpeg.
2. Copy `.env.example` to `.env` and fill in API credentials.
3. `python -m venv .venv`
4. Activate the environment.
5. `pip install -r requirements.txt`
6. `uvicorn app.main:app --reload`
7. Open `http://127.0.0.1:8000/docs`

## Important
This is an initial runnable backend scaffold, not a deployed or connected service.
You must create a Google Cloud project, enable YouTube Data API v3, configure OAuth,
and authorize the channel owner before uploads can work. Never commit `.env`,
OAuth client secrets, refresh tokens, or generated private data.

The first implementation deliberately does not auto-publish by default. It records
candidate ideas and content plans; add provider credentials and test the pipeline
before enabling public publishing.
