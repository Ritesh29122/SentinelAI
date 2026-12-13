
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, JSON
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class SecurityEvent(Base):
    __tablename__ = "security_events"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        index=True
    )

    source: Mapped[str] = mapped_column(String(100))
    event_type: Mapped[str] = mapped_column(String(100))

    username: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )

    source_ip: Mapped[str | None] = mapped_column(
        String(45), nullable=True
    )

    destination_ip: Mapped[str | None] = mapped_column(
        String(45), nullable=True
    )

    action: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    status: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    severity: Mapped[str] = mapped_column(
        String(30), default="unknown"
    )

    raw_data: Mapped[dict] = mapped_column(
        JSON, default=dict
    )
