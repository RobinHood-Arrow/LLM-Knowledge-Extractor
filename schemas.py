from typing import List
from datetime import datetime
from pydantic import BaseModel


class Analysis(BaseModel):
    id: int
    summary: str
    title: str
    topics: List[str]
    sentiment: str
    confidence_score: float
    keywords: List[str]
    created_at: datetime


class AnalyzeRequest(BaseModel):
    text: str


class AnalyzeResponse(BaseModel):
    status: str
    analysis: Analysis


class SearchResponse(BaseModel):
    results: List[Analysis]
