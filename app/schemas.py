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

class ScriptRequest(BaseModel):
    topic: str
    niche: str
    language: Literal["en", "hi", "mr", "hinglish"]
    format: Literal["short", "long"] = "short"
    target_audience: str = "Indian viewers"
    key_points: list[str] = []

class QualityReport(BaseModel):
    original: bool
    factual_reviewed: bool
    rights_cleared: bool
    audio_checked: bool
    subtitles_checked: bool
    metadata_checked: bool
    notes: list[str] = []
