from fastapi import FastAPI
from database import engine, Base
from routers import todo_router

# Erstelle alle Tabellen (falls sie noch nicht existieren)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TODO API",
    version="2.0.0",
    description="A clean FastAPI TODO application with PostgreSQL, following Repository and Service Layer patterns",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include Routers
app.include_router(todo_router.router)


@app.get("/", tags=["health"])
async def root():
    """Health check endpoint"""
    return {
        "message": "TODO API is running with PostgreSQL! 🚀",
        "version": "2.0.0",
        "docs": "/docs",
        "architecture": "Repository + Service Layer Pattern"
    }


@app.get("/health", tags=["health"])
async def health_check():
    """Health check for monitoring"""
    return {
        "status": "healthy",
        "database": "PostgreSQL",
        "orm": "SQLAlchemy"
    }
