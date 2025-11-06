
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query

from schemas import (
    Analysis,
    AnalyzeRequest,
    AnalyzeResponse,
    SearchResponse,
)
from llm import analyze_text


load_dotenv()
app = FastAPI(title="LLM Knowledge Extractor")


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest):
    """Analyze provided text and return extracted summary, title, topics, sentiment and keywords."""
    
    text = (req.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="`text` must be a non-empty string")

    result = analyze_text(text)
        
    analysis = Analysis(
        id=0,
        summary=result.get("summary", ""),
        title=result.get("title", ""),
        topics=result.get("topics", []),
        sentiment=result.get("sentiment", ""),
        keywords=result.get("keywords", [])
    )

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
