from pydantic import BaseModel


class AnalyzeRequest(BaseModel):
	text: str


class AnalyzeResponse(BaseModel):
	status: str
	analysis: str


class SearchResponse(BaseModel):
	results: str