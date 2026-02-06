from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
# Lade Environment Variables
load_dotenv()
# Database URL aus .env
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://todouser:todopassword@localhost:5432/tododb")
# SQLAlchemy Engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Überprüft Verbindung vor Nutzung
    echo=False  # Setze auf True für SQL-Logging während Development
)
# SessionLocal für DB-Sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base Class für Models
Base = declarative_base()
# Dependency für FastAPI
def get_db():
    """
    Dependency Injection für Database Sessions.
    Wird in FastAPI Endpoints verwendet.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
