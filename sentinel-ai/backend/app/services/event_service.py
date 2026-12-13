
from sqlalchemy.orm import Session

from app.models.security_event import SecurityEvent
from app.schemas.security_event import SecurityEventCreate


def ingest_events(
    db: Session,
    events: list[SecurityEventCreate]
):
    records = [
        SecurityEvent(**event.model_dump())
        for event in events
    ]

    db.add_all(records)
    db.commit()

    for record in records:
        db.refresh(record)

    return records


def get_all_events(db: Session):
    return (
        db.query(SecurityEvent)
        .order_by(SecurityEvent.timestamp.desc())
        .all()
    )
