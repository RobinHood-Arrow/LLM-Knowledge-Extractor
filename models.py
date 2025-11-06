from datetime import datetime
from typing import List, Dict, Any

from sqlalchemy import Integer, String, Text, JSON, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""
    pass


class Analysis(Base):
    """Analysis results from text processing"""
    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    summary: Mapped[str] = mapped_column(Text)
    title: Mapped[str] = mapped_column(Text)
    topics: Mapped[List[str]] = mapped_column(JSON, default=list)
    sentiment: Mapped[str] = mapped_column(Text)
    confidence_score: Mapped[float] = mapped_column()
    keywords: Mapped[List[str]] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a dictionary suitable for API responses."""
        return {
            "id": self.id,
            "summary": self.summary,
            "title": self.title,
            "topics": self.topics,
            "sentiment": self.sentiment,
            "confidence_score": self.confidence_score,
            "keywords": self.keywords,
            "created_at": self.created_at.isoformat(),
        }