import os
from typing import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from models import Base


DB_URL = os.environ.get("DATABASE_URL", "sqlite:///./analyses.db")

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db(drop_all: bool = False) -> None:
    """Initialize database schema.
    
    Args:
        drop_all: If True, drop all tables before creating.
    """
    if drop_all:
        Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def get_db() -> Iterator[Session]:
    """Get a database session.
    
    For FastAPI dependency injection - yields the session directly.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


init_db()