from fastapi import FastAPI, HTTPException
from app.config import settings
from app.schemas import OpportunityInput, ScriptRequest, QualityReport
from app.scoring import score_opportunity

app = FastAPI(title="Multi-Niche YouTube Factory", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.app_env}

@app.get("/config")
def get_config():
    return {
        "channel_id": settings.channel_id,
        "languages": settings.languages,
        "shorts_per_day": settings.shorts_per_day,
        "long_videos_per_week": settings.long_videos_per_week,
        "auto_publish": settings.auto_publish,
        "publishing_ready": False,
    }

@app.post("/opportunities/score")
def score(item: OpportunityInput):
    return score_opportunity(item)

@app.post("/scripts/brief")
def script_brief(req: ScriptRequest):
    # Provider-agnostic prompt brief; connect an LLM provider in the next step.
    duration = "30-55 seconds" if req.format == "short" else "6-10 minutes"
    return {
        "status": "brief_created",
        "topic": req.topic,
        "niche": req.niche,
        "language": req.language,
        "format": req.format,
        "duration_target": duration,
        "prompt": (
            f"Write an original {req.format} YouTube script in {req.language} for "
            f"{req.target_audience}. Topic: {req.topic}. Niche: {req.niche}. "
            f"Key points: {', '.join(req.key_points)}. Include a strong hook, "
            "clear narrative, accurate claims, natural spoken language, and a "
            "non-misleading CTA. Do not imitate or reproduce another creator."
        )
    }

@app.post("/quality/check")
def quality_check(report: QualityReport):
    checks = report.model_dump()
    passed = all(checks[k] for k in [
        "original", "factual_reviewed", "rights_cleared",
        "audio_checked", "subtitles_checked", "metadata_checked"
    ])
    return {
        "passed": passed,
        "publish_allowed": passed and settings.auto_publish,
        "status": "passed" if passed else "blocked",
        "notes": report.notes,
    }

@app.post("/publish")
def publish():
    if not settings.auto_publish:
        raise HTTPException(403, "Publishing is disabled. Complete OAuth and quality validation first.")
    raise HTTPException(501, "YouTube OAuth upload adapter is not configured yet.")
