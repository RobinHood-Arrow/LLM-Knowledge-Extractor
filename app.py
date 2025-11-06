from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query, Depends
from sqlalchemy import or_
from sqlalchemy.orm import Session

from schemas import AnalyzeRequest, AnalyzeResponse, SearchResponse, Analysis as AnalysisSchema
from models import Analysis
from database import get_db
from llm import analyze_text


load_dotenv()
app = FastAPI(title="LLM Knowledge Extractor")


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(req: AnalyzeRequest, db: Session = Depends(get_db)):
    """Analyze provided text and return extracted insights."""

    text = (req.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="`text` must be a non-empty string")

    # get analysis from LLM
    try:
        result = analyze_text(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # create and save analysis
    analysis = Analysis(
        text=text,
        summary=result.get("summary", ""),
        title=result.get("title", ""),
        topics=result.get("topics", []),
        sentiment=result.get("sentiment", ""),
        confidence_score=result.get("confidence_score", 0.0),
        keywords=result.get("keywords", []),
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    # convert to response schema
    response = AnalysisSchema(
        id=analysis.id,
        summary=analysis.summary,
        title=analysis.title,
        topics=analysis.topics,
        sentiment=analysis.sentiment,
        confidence_score=analysis.confidence_score,
        keywords=analysis.keywords,
        created_at=analysis.created_at
    )
    return AnalyzeResponse(status="success", analysis=response)


@app.get("/search", response_model=SearchResponse)
def search(topic: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    """Search analyses by topic."""

    q = topic.lower().strip()
    if not q:
        raise HTTPException(status_code=400, detail="`topic` must be a non-empty string")

    print(q)
    analyses = (
        db.query(Analysis)
        .filter(
            or_(
                Analysis.topics.contains(q),
                Analysis.keywords.contains(q),
            )
        )
        .order_by(Analysis.created_at.desc())
        .all()
    )

    results = [
        AnalysisSchema(
            id=a.id,
            summary=a.summary,
            title=a.title,
            topics=a.topics,
            sentiment=a.sentiment,
            confidence_score=a.confidence_score,
            keywords=a.keywords,
            created_at=a.created_at
        )
        for a in analyses
    ]
    return SearchResponse(results=results)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
