
from fastapi import FastAPI

from app.core.config import settings
from app.database.connection import Base, engine

# Import model so SQLAlchemy knows about the table
from app.models.security_event import SecurityEvent

# Import API router
from app.api.events import router as events_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Autonomous Security Investigation Platform"
)


# Register event APIs
app.include_router(events_router)


@app.get("/")
def root():
    return {
        "application": settings.APP_NAME,
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
