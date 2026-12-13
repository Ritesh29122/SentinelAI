
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.security_event import (
    EventBatch,
    SecurityEventResponse
)
from app.services.event_service import (
    ingest_events,
    get_all_events
)

router = APIRouter(
    prefix="/api/v1/events",
    tags=["Security Events"]
)


@router.post("/ingest", response_model=list[SecurityEventResponse])
def ingest_security_events(
    batch: EventBatch,
    db: Session = Depends(get_db)
):
    return ingest_events(db, batch.events)


@router.get("/", response_model=list[SecurityEventResponse])
def fetch_security_events(
    db: Session = Depends(get_db)
):
    return get_all_events(db)
