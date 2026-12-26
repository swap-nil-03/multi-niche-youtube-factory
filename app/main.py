from fastapi import FastAPI, HTTPException
from app.config import settings
from app.schemas import OpportunityInput, ScriptRequest, QualityReport, IdeaCreate, RenderRequest, PrivateUploadRequest
from app.scoring import score_opportunity
from app import db
from app.script_writer import generate_script

app=FastAPI(title="Multi-Niche YouTube Factory",version="0.2.0")
@app.on_event("startup")
def startup(): db.init_db()
@app.get("/health")
def health(): return {"status":"ok","environment":settings.app_env}
@app.get("/config")
def get_config():
    return {"channel_id":settings.channel_id,"languages":settings.languages,"shorts_per_day":settings.shorts_per_day,
        "long_videos_per_week":settings.long_videos_per_week,"auto_publish":False,"publishing_mode":"private-test-only"}
@app.post("/opportunities/score")
def score(item:OpportunityInput): return score_opportunity(item)
@app.post("/ideas")
def create_idea(item:IdeaCreate): return {"id":db.save_idea(item.model_dump()),"status":"saved",**item.model_dump()}
@app.get("/ideas")
def get_ideas(limit:int=50): return db.list_ideas(max(1,min(limit,200)))
@app.post("/scripts/generate")
def create_script(req:ScriptRequest):
    try:
        body=generate_script(topic=req.topic,niche=req.niche,language=req.language,format=req.format,target_audience=req.target_audience,key_points=req.key_points)
        script_id=db.save_script({**req.model_dump(),"body":body})
        return {"id":script_id,"status":"draft","script":body,"review_required":True,"warning":"Verify [VERIFY] claims and review originality before production."}
    except RuntimeError as exc: raise HTTPException(503,str(exc))
@app.get("/scripts")
def get_scripts(limit:int=50): return db.list_scripts(max(1,min(limit,200)))
@app.post("/quality/check")
def quality_check(report:QualityReport):
    checks=report.model_dump(); keys=["original","factual_reviewed","rights_cleared","audio_checked","subtitles_checked","metadata_checked"]
    passed=all(checks[k] for k in keys)
    return {"passed":passed,"publish_allowed":False,"status":"passed" if passed else "blocked","notes":report.notes,"next_step":"Private upload only; human approval is still required." if passed else "Resolve failed checks."}
@app.post("/production/render")
def production_render(req:RenderRequest):
    try:
        from app.video_renderer import render_video
        return {"status":"rendered","video_path":render_video(req.script,req.language,req.format,req.asset_names,req.output_name),"human_review_required":True}
    except (RuntimeError,ValueError) as exc: raise HTTPException(400,str(exc))
    except Exception as exc: raise HTTPException(500,f"Render failed: {exc}")
@app.post("/youtube/upload-private")
def upload_private(req:PrivateUploadRequest):
    checks=req.quality.model_dump(); keys=["original","factual_reviewed","rights_cleared","audio_checked","subtitles_checked","metadata_checked"]
    if not all(checks[k] for k in keys): raise HTTPException(422,"Quality gate failed. All checks must pass before private test upload.")
    try:
        from app.youtube_oauth import upload_private_video
        return {"status":"uploaded",**upload_private_video(req.video_path,req.title,req.description,req.tags)}
    except (RuntimeError,ValueError) as exc: raise HTTPException(400,str(exc))
    except Exception as exc: raise HTTPException(502,f"YouTube upload failed: {exc}")
@app.post("/publish")
def publish(): raise HTTPException(403,"Public publishing is intentionally disabled. Use /youtube/upload-private for private tests.")
