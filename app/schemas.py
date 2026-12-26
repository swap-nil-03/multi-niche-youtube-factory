from pydantic import BaseModel, Field
from typing import Literal

class OpportunityInput(BaseModel):
    topic: str
    niche: str
    audience: str = "India"
    demand: int = Field(ge=0, le=100)
    growth: int = Field(ge=0, le=100)
    competition_gap: int = Field(ge=0, le=100)
    monetization: int = Field(ge=0, le=100)
    feasibility: int = Field(ge=0, le=100)
    language_fit: int = Field(ge=0, le=100)

class IdeaCreate(BaseModel):
    topic: str
    niche: str
    language: Literal["en", "hi", "mr", "hinglish"] = "en"
    format: Literal["short", "long"] = "short"
    audience: str = "Indian viewers"

class ScriptRequest(BaseModel):
    topic: str
    niche: str
    language: Literal["en", "hi", "mr", "hinglish"]
    format: Literal["short", "long"] = "short"
    target_audience: str = "Indian viewers"
    key_points: list[str] = Field(default_factory=list)
    idea_id: int | None = None

class QualityReport(BaseModel):
    original: bool
    factual_reviewed: bool
    rights_cleared: bool
    audio_checked: bool
    subtitles_checked: bool
    metadata_checked: bool
    notes: list[str] = Field(default_factory=list)

class RenderRequest(BaseModel):
    script: str
    language: Literal["en", "hi", "mr", "hinglish"]
    format: Literal["short", "long"] = "short"
    asset_names: list[str]
    output_name: str

class PrivateUploadRequest(BaseModel):
    video_path: str
    title: str = Field(max_length=100)
    description: str = Field(default="", max_length=5000)
    tags: list[str] = Field(default_factory=list)
    quality: QualityReport
