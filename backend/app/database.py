from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings


# Create a connection to the hosted PostgreSQL database.
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True
)


# Create database sessions.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# Base class used by SQLAlchemy models.
class Base(DeclarativeBase):
    pass


# Dependency that provides a database session to API endpoints.
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
