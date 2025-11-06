from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class Analysis(BaseModel):
    id: int
    summary: str
    title: str
    topics: List[str]
    sentiment: str
    keywords: List[str]


class AnalyzeRequest(BaseModel):
    text: str


class AnalyzeResponse(BaseModel):
    status: str
    analysis: Analysis


class SearchResponse(BaseModel):
    results: List[Analysis]
