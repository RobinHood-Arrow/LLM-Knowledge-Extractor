from fastapi import FastAPI, HTTPException, Query

from schemas import AnalyzeRequest, AnalyzeResponse, SearchResponse


app = FastAPI(title="LLM Knowledge Extractor")


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
	"""Analyze provided text and return status and analysis."""
	
	text = (req.text or "").strip()
	if not text:
		raise HTTPException(status_code=400, detail="`text` must be a non-empty string")

	analysis = text

	return AnalyzeResponse(status="success", analysis=analysis)


@app.get("/search", response_model=SearchResponse)
def search(topic: str = Query(..., min_length=1)):
	"""Search analyses a topic/keyword"""
	
	q = topic.strip()
	if not q:
		raise HTTPException(status_code=400, detail="`topic` must be a non-empty string")

	results = q

	return SearchResponse(results=results)


if __name__ == "__main__":
	# Run via: python app.py  OR: uvicorn app:app --reload
	import uvicorn

	uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
